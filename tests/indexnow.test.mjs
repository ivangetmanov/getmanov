import test from "node:test";
import assert from "node:assert/strict";
import { mkdtemp, mkdir, readFile, rm, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { onPostBuild, onSuccess } from "../netlify/plugins/indexnow/index.js";
import {
  compareUrlHashes,
  fingerprintHtml,
  getIndexNowKey,
  getPublishedKeyState,
  getSitePageHashes,
  parseSitemap,
  retryFailedAuditFile,
  resolvePublishedFile,
  submitUrlBatches,
  validatePublicUrl,
} from "../scripts/indexnow.mjs";

const origin = "https://getmanov.com";

test("parses sitemap index and decodes XML URL entities", () => {
  assert.deepEqual(parseSitemap('<sitemapindex><sitemap><loc>https://getmanov.com/sitemap-0.xml</loc></sitemap></sitemapindex>'), {
    type: "index",
    locs: ["https://getmanov.com/sitemap-0.xml"],
  });
  assert.deepEqual(parseSitemap('<urlset><url><loc>https://getmanov.com/a?x=1&amp;y=2</loc></url></urlset>'), {
    type: "urlset",
    locs: ["https://getmanov.com/a?x=1&y=2"],
  });
});

test("only accepts HTTPS public production URLs", () => {
  assert.equal(validatePublicUrl(`${origin}/notes/a/`), `${origin}/notes/a/`);
  assert.throws(() => validatePublicUrl("https://preview.getmanov.com/notes/a/"), /outside/);
  assert.throws(() => validatePublicUrl("http://getmanov.com/notes/a/"), /outside/);
  assert.throws(() => validatePublicUrl("https://getmanov.com/notes/a/#private"), /outside/);
});

test("fingerprints ignore executable script churn but include content, metadata, canonical and hreflang", () => {
  const base = '<html><head><title>Note</title><link rel="canonical" href="https://getmanov.com/a/"><link rel="alternate" hreflang="en" href="https://getmanov.com/a/"></head><body><main>Hello</main><script src="/assets/build-1.js"></script><script type="application/ld+json">{"name":"Note"}</script></body></html>';
  const changedScript = base.replace("build-1.js", "build-2.js").replace("<script src=\"/assets/build-2.js\"></script>", "<script src=\"/other.js\"></script>");
  assert.equal(fingerprintHtml(base), fingerprintHtml(changedScript));
  assert.notEqual(fingerprintHtml(base), fingerprintHtml(base.replace("Hello", "Updated")));
  assert.notEqual(fingerprintHtml(base), fingerprintHtml(base.replace("/a/\"><link", "/b/\"><link")));
  assert.notEqual(fingerprintHtml(base), fingerprintHtml(base.replace('hreflang="en"', 'hreflang="es"')));
  assert.notEqual(fingerprintHtml(base), fingerprintHtml(base.replace('"name":"Note"', '"name":"Updated"')));
});

test("diffs added, materially updated, removed and unchanged URLs", () => {
  const previous = new Map([[`${origin}/same/`, "one"], [`${origin}/changed/`, "two"], [`${origin}/removed/`, "gone"]]);
  const current = new Map([[`${origin}/same/`, "one"], [`${origin}/changed/`, "new"], [`${origin}/added/`, "three"]]);
  assert.deepEqual(compareUrlHashes(previous, current), {
    added: [`${origin}/added/`],
    updated: [`${origin}/changed/`],
    removed: [`${origin}/removed/`],
    unchanged: 1,
  });
});

test("maps public route URLs to generated static files and reads sitemap inventory", async () => {
  const root = await mkdtemp(join(tmpdir(), "indexnow-test-"));
  try {
    await mkdir(join(root, "notes", "one"), { recursive: true });
    await writeFile(join(root, "sitemap-index.xml"), '<sitemapindex><sitemap><loc>https://getmanov.com/sitemap-0.xml</loc></sitemap></sitemapindex>');
    await mkdir(join(root, "notes", "private"), { recursive: true });
    await writeFile(join(root, "sitemap-0.xml"), '<urlset><url><loc>https://getmanov.com/notes/one/</loc></url><url><loc>https://getmanov.com/notes/private/</loc></url></urlset>');
    await writeFile(join(root, "notes", "one", "index.html"), '<html><title>One</title></html>');
    await writeFile(join(root, "notes", "private", "index.html"), '<html><head><meta name="robots" content="noindex,follow"></head><body>Private</body></html>');
    assert.equal(await resolvePublishedFile(root, `${origin}/notes/one/`), join(root, "notes", "one", "index.html"));
    const skipped = [];
    const hashes = await getSitePageHashes(root, { onSkip: (item) => skipped.push(item) });
    assert.deepEqual([...hashes.keys()], [`${origin}/notes/one/`]);
    assert.equal(skipped.length, 1);
    assert.match(skipped[0].error, /noindex/);
    assert.equal(hashes.get(`${origin}/notes/one/`), fingerprintHtml(await readFile(join(root, "notes", "one", "index.html"), "utf8")));
  } finally {
    await rm(root, { recursive: true, force: true });
  }
});

test("verifies the production key file against the persistent local key", async () => {
  const root = await mkdtemp(join(tmpdir(), "indexnow-live-key-test-"));
  const key = "d".repeat(64);
  try {
    await writeFile(join(root, `${key}.txt`), `${key}\n`);
    assert.equal(await getPublishedKeyState({ keyDirectory: root, fetchImpl: async () => new Response(key, { status: 200 }) }), "valid");
    assert.equal(await getPublishedKeyState({ keyDirectory: root, fetchImpl: async () => new Response("missing", { status: 404 }) }), "missing");
    await assert.rejects(getPublishedKeyState({ keyDirectory: root, fetchImpl: async () => new Response("wrong", { status: 200 }) }), /does not match/);
  } finally {
    await rm(root, { recursive: true, force: true });
  }
});

test("submits batch with official JSON body and retries transient rate limits", async () => {
  const root = await mkdtemp(join(tmpdir(), "indexnow-key-test-"));
  const key = "a".repeat(64);
  const waits = [];
  let calls = 0;
  try {
    await writeFile(join(root, `${key}.txt`), `${key}\n`);
    const responses = await submitUrlBatches([`${origin}/a/`, `${origin}/b/`], root, {
      fetchImpl: async (_url, init) => {
        calls += 1;
        const body = JSON.parse(init.body);
        assert.equal(body.host, "getmanov.com");
        assert.equal(body.key, key);
        assert.deepEqual(body.urlList, [`${origin}/a/`, `${origin}/b/`]);
        return new Response(calls === 1 ? "rate limited" : "ok", {
          status: calls === 1 ? 429 : 200,
          headers: calls === 1 ? { "retry-after": "1" } : {},
        });
      },
      sleepImpl: async (milliseconds) => waits.push(milliseconds),
    });
    assert.equal(calls, 2);
    assert.deepEqual(waits, [1000]);
    assert.equal(responses.length, 1);
    assert.equal(responses[0].accepted, true);
    assert.equal(responses[0].status, 200);
    assert.equal(responses[0].attempts, 2);
  } finally {
    await rm(root, { recursive: true, force: true });
  }
});

test("records 202 as accepted with pending key validation", async () => {
  const root = await mkdtemp(join(tmpdir(), "indexnow-key-test-"));
  const key = "b".repeat(64);
  try {
    await writeFile(join(root, `${key}.txt`), key);
    const responses = await submitUrlBatches([`${origin}/a/`], root, {
      fetchImpl: async () => new Response("validation pending", { status: 202 }),
    });
    assert.equal(responses[0].accepted, true);
    assert.equal(responses[0].validation_pending, true);
    assert.equal(responses[0].status, 202);
  } finally {
    await rm(root, { recursive: true, force: true });
  }
});

test("does not retry protocol validation errors", async () => {
  const root = await mkdtemp(join(tmpdir(), "indexnow-key-test-"));
  const key = "c".repeat(64);
  let calls = 0;
  try {
    await writeFile(join(root, `${key}.txt`), key);
    const responses = await submitUrlBatches([`${origin}/a/`], root, {
      fetchImpl: async () => {
        calls += 1;
        return new Response("bad request", { status: 422 });
      },
      sleepImpl: async () => assert.fail("Validation response must not retry"),
    });
    assert.equal(calls, 1);
    assert.equal(responses[0].accepted, false);
    assert.equal(responses[0].status, 422);
  } finally {
    await rm(root, { recursive: true, force: true });
  }
});

test("bounds retries for persistent server failures", async () => {
  const root = await mkdtemp(join(tmpdir(), "indexnow-key-test-"));
  const key = "e".repeat(64);
  const waits = [];
  let calls = 0;
  try {
    await writeFile(join(root, `${key}.txt`), key);
    const responses = await submitUrlBatches([`${origin}/a/`], root, {
      fetchImpl: async () => {
        calls += 1;
        return new Response("service unavailable", { status: 503 });
      },
      sleepImpl: async (milliseconds) => waits.push(milliseconds),
    });
    assert.equal(calls, 3);
    assert.deepEqual(waits, [1000, 2000]);
    assert.equal(responses[0].accepted, false);
    assert.equal(responses[0].status, 503);
    assert.equal(responses[0].attempts, 3);
  } finally {
    await rm(root, { recursive: true, force: true });
  }
});

test("splits submissions at the 10,000 URL protocol limit", async () => {
  const root = await mkdtemp(join(tmpdir(), "indexnow-key-test-"));
  const key = "f".repeat(64);
  let submitted = 0;
  try {
    await writeFile(join(root, `${key}.txt`), key);
    const urls = Array.from({ length: 10_001 }, (_, index) => `${origin}/page-${index}/`);
    const responses = await submitUrlBatches(urls, root, {
      fetchImpl: async (_url, init) => {
        const count = JSON.parse(init.body).urlList.length;
        submitted += count;
        return new Response("ok", { status: 200 });
      },
    });
    assert.deepEqual(responses.map((result) => result.count), [10_000, 1]);
    assert.equal(submitted, 10_001);
    assert.equal(responses.every((result) => result.accepted), true);
  } finally {
    await rm(root, { recursive: true, force: true });
  }
});

test("production plugin verifies the deployed key, submits on success, and contains API errors", async () => {
  const publishDir = await mkdtemp(join(tmpdir(), "indexnow-plugin-test-"));
  const key = "9".repeat(64);
  const oldFetch = globalThis.fetch;
  const oldEnv = Object.fromEntries(["NETLIFY", "CONTEXT", "BRANCH", "BUILD_ID"].map((name) => [name, process.env[name]]));
  const oldLog = console.log;
  const logs = [];
  const posts = [];
  let keyChecks = 0;
  const pageUrl = `${origin}/`;
  try {
    await writeFile(join(publishDir, "sitemap-index.xml"), '<sitemapindex><sitemap><loc>https://getmanov.com/sitemap-0.xml</loc></sitemap></sitemapindex>');
    await writeFile(join(publishDir, "sitemap-0.xml"), `<urlset><url><loc>${pageUrl}</loc></url></urlset>`);
    await writeFile(join(publishDir, "index.html"), '<html><head><title>Public</title></head><body>Home</body></html>');
    await writeFile(join(publishDir, `${key}.txt`), key);
    process.env.NETLIFY = "true";
    process.env.CONTEXT = "production";
    process.env.BRANCH = "main";
    process.env.BUILD_ID = `test-${process.pid}-${Date.now()}`;
    globalThis.fetch = async (url, init = {}) => {
      if (init.method === "POST") {
        posts.push(JSON.parse(init.body));
        return new Response("invalid test key", { status: 422 });
      }
      keyChecks += 1;
      return keyChecks === 1
        ? new Response("not deployed yet", { status: 404 })
        : new Response(key, { status: 200 });
    };
    console.log = (message) => logs.push(String(message));

    await onPostBuild({ constants: { IS_LOCAL: false, PUBLISH_DIR: publishDir } });
    await onSuccess({ constants: { IS_LOCAL: false, PUBLISH_DIR: publishDir } });

    assert.equal(keyChecks, 2);
    assert.equal(posts.length, 1);
    assert.deepEqual(posts[0].urlList, [pageUrl]);
    assert.match(logs.join("\n"), /Audit record/);
    assert.match(logs.join("\n"), /"status":422/);
  } finally {
    globalThis.fetch = oldFetch;
    console.log = oldLog;
    for (const [name, value] of Object.entries(oldEnv)) {
      if (value === undefined) delete process.env[name];
      else process.env[name] = value;
    }
    await rm(publishDir, { recursive: true, force: true });
  }
});

test("production plugin submits only added, changed, and removed sitemap URLs", async () => {
  const publishDir = await mkdtemp(join(tmpdir(), "indexnow-diff-plugin-test-"));
  const key = "8".repeat(64);
  const sourceKey = await getIndexNowKey(new URL("../public/", import.meta.url).pathname);
  const oldFetch = globalThis.fetch;
  const oldEnv = Object.fromEntries(["NETLIFY", "CONTEXT", "BRANCH", "BUILD_ID"].map((name) => [name, process.env[name]]));
  const oldLog = console.log;
  const logs = [];
  const posts = [];
  const updatedUrl = `${origin}/updated/`;
  const addedUrl = `${origin}/added/`;
  const removedUrl = `${origin}/removed/`;
  try {
    await mkdir(join(publishDir, "updated"), { recursive: true });
    await mkdir(join(publishDir, "added"), { recursive: true });
    await writeFile(join(publishDir, `${key}.txt`), key);
    await writeFile(join(publishDir, "sitemap-index.xml"), '<sitemapindex><sitemap><loc>https://getmanov.com/sitemap-0.xml</loc></sitemap></sitemapindex>');
    await writeFile(join(publishDir, "sitemap-0.xml"), `<urlset><url><loc>${updatedUrl}</loc></url><url><loc>${addedUrl}</loc></url></urlset>`);
    await writeFile(join(publishDir, "updated", "index.html"), '<html><body>new content</body></html>');
    await writeFile(join(publishDir, "added", "index.html"), '<html><body>new page</body></html>');
    process.env.NETLIFY = "true";
    process.env.CONTEXT = "production";
    process.env.BRANCH = "main";
    process.env.BUILD_ID = `diff-test-${process.pid}-${Date.now()}`;
    globalThis.fetch = async (url, init = {}) => {
      const requestUrl = String(url);
      if (init.method === "POST") {
        posts.push(JSON.parse(init.body));
        return new Response("ok", { status: 200 });
      }
      if (requestUrl.endsWith(".txt")) return new Response(requestUrl.endsWith(`/${key}.txt`) ? key : sourceKey, { status: 200 });
      if (requestUrl === "https://getmanov.com/sitemap-index.xml") {
        return new Response('<sitemapindex><sitemap><loc>https://getmanov.com/sitemap-0.xml</loc></sitemap></sitemapindex>', { status: 200 });
      }
      if (requestUrl === "https://getmanov.com/sitemap-0.xml") {
        return new Response(`<urlset><url><loc>${updatedUrl}</loc></url><url><loc>${removedUrl}</loc></url></urlset>`, { status: 200 });
      }
      if (requestUrl === updatedUrl) return new Response('<html><body>old content</body></html>', { status: 200 });
      return new Response("not found", { status: 404 });
    };
    console.log = (message) => logs.push(String(message));

    await onPostBuild({ constants: { IS_LOCAL: false, PUBLISH_DIR: publishDir } });
    await onSuccess({ constants: { IS_LOCAL: false, PUBLISH_DIR: publishDir } });

    assert.equal(posts.length, 1);
    assert.deepEqual(posts[0].urlList, [addedUrl, removedUrl, updatedUrl]);
    assert.match(logs.join("\n"), /added=1, updated=1, removed=1/);
    assert.match(logs.join("\n"), /"status":200/);
  } finally {
    globalThis.fetch = oldFetch;
    console.log = oldLog;
    for (const [name, value] of Object.entries(oldEnv)) {
      if (value === undefined) delete process.env[name];
      else process.env[name] = value;
    }
    await rm(publishDir, { recursive: true, force: true });
  }
});

test("recovery command resubmits only URLs from failed audit batches", async () => {
  const root = await mkdtemp(join(tmpdir(), "indexnow-retry-audit-test-"));
  const key = "7".repeat(64);
  const auditPath = join(root, "audit.json");
  const sent = [];
  try {
    await writeFile(join(root, `${key}.txt`), key);
    await writeFile(auditPath, JSON.stringify({
      submitted_at: "2026-12-06T00:00:00.000Z",
      responses: [
        { accepted: true, urls: [`${origin}/already-accepted/`] },
        { accepted: false, urls: [`${origin}/retry-one/`, `${origin}/retry-two/`] },
      ],
    }));
    const report = await retryFailedAuditFile(auditPath, {
      keyDirectory: root,
      fetchImpl: async (url, init = {}) => {
        if (init.method === "POST") {
          sent.push(...JSON.parse(init.body).urlList);
          return new Response("ok", { status: 200 });
        }
        return new Response(key, { status: 200 });
      },
      sleepImpl: async () => {},
    });
    assert.deepEqual(sent, [`${origin}/retry-one/`, `${origin}/retry-two/`]);
    assert.deepEqual(report.urls, sent);
    assert.equal(report.source_submitted_at, "2026-12-06T00:00:00.000Z");
    assert.equal(report.responses[0].accepted, true);
  } finally {
    await rm(root, { recursive: true, force: true });
  }
});
