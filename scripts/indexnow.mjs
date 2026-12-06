import { createHash } from "node:crypto";
import { readFile, readdir } from "node:fs/promises";
import { extname, join, resolve, sep } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

export const INDEXNOW_ENDPOINT = "https://api.indexnow.org/indexnow";
export const PRODUCTION_ORIGIN = "https://getmanov.com";
export const PRODUCTION_SITEMAP = `${PRODUCTION_ORIGIN}/sitemap-index.xml`;
export const MAX_URLS_PER_POST = 10_000;
const URL_TIMEOUT_MS = 20_000;
const SUBMISSION_ATTEMPTS = 3;
const RETRYABLE_STATUSES = new Set([408, 425, 429]);

function decodeXml(value) {
  return value
    .replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">")
    .replace(/&quot;/g, '"')
    .replace(/&apos;/g, "'")
    .replace(/&amp;/g, "&");
}

export function parseSitemap(xml) {
  const type = /<sitemapindex(?:\s|>)/i.test(xml) ? "index" : "urlset";
  const locs = [...xml.matchAll(/<loc>([\s\S]*?)<\/loc>/gi)]
    .map((match) => decodeXml(match[1].trim()))
    .filter(Boolean);
  return { type, locs };
}

export function validatePublicUrl(value, origin = PRODUCTION_ORIGIN) {
  let url;
  try {
    url = new URL(value);
  } catch {
    throw new Error(`Invalid absolute URL: ${value}`);
  }
  if (url.protocol !== "https:" || url.origin !== origin || url.username || url.password || url.hash) {
    throw new Error(`URL is outside the public production host: ${value}`);
  }
  return url.href;
}

function canonicalSitemapLocs(locs) {
  const valid = [];
  for (const raw of locs) {
    try {
      valid.push(validatePublicUrl(raw));
    } catch {
      // Ignore foreign or malformed locations; they are never submitted.
    }
  }
  return [...new Set(valid)].sort();
}

function withTimeoutSignal(timeoutMs = URL_TIMEOUT_MS) {
  return AbortSignal.timeout(timeoutMs);
}

async function readTextResponse(url, fetchImpl = fetch) {
  const response = await fetchImpl(url, {
    redirect: "follow",
    signal: withTimeoutSignal(),
    headers: { "user-agent": "Getmanov-IndexNow/1.0" },
  });
  const text = await response.text();
  return { response, text };
}

export async function collectRemoteSitemapUrls({
  sitemapUrl = PRODUCTION_SITEMAP,
  fetchImpl = fetch,
} = {}) {
  const queue = [validatePublicUrl(sitemapUrl)];
  const visited = new Set();
  const pageUrls = new Set();

  while (queue.length) {
    const current = queue.shift();
    if (visited.has(current)) continue;
    visited.add(current);
    const { response, text } = await readTextResponse(current, fetchImpl);
    if (!response.ok) throw new Error(`Sitemap request returned HTTP ${response.status}: ${current}`);
    const parsed = parseSitemap(text);
    const locs = canonicalSitemapLocs(parsed.locs);
    if (parsed.type === "index") queue.push(...locs.filter((url) => !visited.has(url)));
    else for (const url of locs) pageUrls.add(url);
  }
  return [...pageUrls].sort();
}

function safeLocalPath(rootDir, publicUrl) {
  const pathname = decodeURIComponent(new URL(validatePublicUrl(publicUrl)).pathname);
  const pieces = pathname.split("/").filter(Boolean);
  if (pieces.some((piece) => piece === "." || piece === "..")) {
    throw new Error(`Unsafe URL path: ${publicUrl}`);
  }
  const root = resolve(rootDir);
  const base = resolve(root, ...pieces);
  if (base !== root && !base.startsWith(`${root}${sep}`)) {
    throw new Error(`URL path escapes the publish directory: ${publicUrl}`);
  }
  return { root, base, trailingSlash: pathname.endsWith("/") || pathname === "/" };
}

export async function resolvePublishedFile(rootDir, publicUrl) {
  const { root, base, trailingSlash } = safeLocalPath(rootDir, publicUrl);
  const candidates = [];
  if (trailingSlash) candidates.push(join(base, "index.html"));
  else {
    if (extname(base)) candidates.push(base);
    candidates.push(join(base, "index.html"), `${base}.html`, base);
  }
  for (const candidate of candidates) {
    if (!candidate.startsWith(`${root}${sep}`)) continue;
    try {
      await readFile(candidate);
      return candidate;
    } catch (error) {
      if (error?.code !== "ENOENT" && error?.code !== "EISDIR") throw error;
    }
  }
  throw new Error(`No generated file was found for ${publicUrl}`);
}

export function fingerprintHtml(html) {
  const normalized = String(html)
    .replace(/<!--([\s\S]*?)-->/g, "")
    .replace(/<script\b(?![^>]*\btype\s*=\s*["']application\/ld\+json["'])[^>]*>[\s\S]*?<\/script\s*>/gi, "")
    .replace(/<style\b[^>]*>[\s\S]*?<\/style\s*>/gi, "")
    .replace(/>\s+</g, "><")
    .replace(/\s+/g, " ")
    .trim();
  return createHash("sha256").update(normalized).digest("hex");
}

function containsNoindexDirective(html) {
  for (const match of String(html).matchAll(/<meta\b[^>]*>/gi)) {
    const tag = match[0];
    const name = tag.match(/\bname\s*=\s*(["'])(.*?)\1/i)?.[2]?.toLowerCase();
    const content = tag.match(/\bcontent\s*=\s*(["'])(.*?)\1/i)?.[2] || "";
    if (["robots", "googlebot", "bingbot"].includes(name) && /\bnoindex\b/i.test(content)) return true;
  }
  return false;
}

async function readKey(rootDir) {
  const files = (await readdir(rootDir)).filter((name) => /^[A-Za-z0-9-]{8,128}\.txt$/.test(name));
  const matching = [];
  for (const name of files) {
    const key = name.slice(0, -4);
    const body = (await readFile(join(rootDir, name), "utf8")).trim();
    if (body === key) matching.push(key);
  }
  if (matching.length !== 1) {
    throw new Error(`Expected exactly one matching IndexNow key file in ${rootDir}; found ${matching.length}.`);
  }
  return matching[0];
}

export async function getIndexNowKey(publishDir) {
  return readKey(publishDir);
}

export async function getPublishedKeyState({ fetchImpl = fetch, keyDirectory = null } = {}) {
  const publicDir = keyDirectory || fileURLToPath(new URL("../public/", import.meta.url));
  const key = await readKey(publicDir);
  const url = `${PRODUCTION_ORIGIN}/${key}.txt`;
  const { response, text } = await readTextResponse(url, fetchImpl);
  if (response.status === 404) return "missing";
  if (!response.ok) throw new Error(`Production key check returned HTTP ${response.status}: ${url}`);
  if (text.trim() !== key) throw new Error(`Production key file does not match ${url}`);
  return "valid";
}

export async function getSitePageHashes(rootDir, {
  urls,
  remote = false,
  fetchImpl = fetch,
  concurrency = 4,
  onPage,
  onSkip,
} = {}) {
  let pageUrls = urls;
  if (!remote) {
    const sitemapPath = join(rootDir, "sitemap-index.xml");
    const rootXml = await readFile(sitemapPath, "utf8");
    const parsedRoot = parseSitemap(rootXml);
    const sitemapUrls = parsedRoot.type === "index" ? parsedRoot.locs : [];
    pageUrls = parsedRoot.type === "urlset" ? canonicalSitemapLocs(parsedRoot.locs) : [];
    for (const rawUrl of sitemapUrls) {
      const sitemapUrl = validatePublicUrl(rawUrl);
      const filePath = await resolvePublishedFile(rootDir, sitemapUrl);
      const childXml = await readFile(filePath, "utf8");
      const parsedChild = parseSitemap(childXml);
      if (parsedChild.type === "index") throw new Error(`Nested sitemap index is not supported: ${sitemapUrl}`);
      pageUrls.push(...canonicalSitemapLocs(parsedChild.locs));
    }
    pageUrls = [...new Set(pageUrls)].sort();
  }

  const results = new Map();
  const queue = [...new Set(pageUrls || [])];
  let cursor = 0;
  const worker = async () => {
    while (cursor < queue.length) {
      const url = queue[cursor++];
      try {
        let hash;
        if (remote) {
          const { response, text } = await readTextResponse(url, fetchImpl);
          if (response.status === 404 || response.status === 410) hash = "__missing__";
          else if (!response.ok) throw new Error(`HTTP ${response.status}`);
          else hash = fingerprintHtml(text);
        } else {
          const filePath = await resolvePublishedFile(rootDir, url);
          const html = await readFile(filePath, "utf8");
          if (containsNoindexDirective(html)) throw new Error("page has a noindex directive");
          hash = fingerprintHtml(html);
        }
        results.set(url, hash);
        onPage?.({ url, hash });
      } catch (error) {
        onSkip?.({ url, error: error?.message || String(error) });
      }
    }
  };
  await Promise.all(Array.from({ length: Math.max(1, Math.min(concurrency, queue.length || 1)) }, worker));
  return results;
}

function retryAfterMs(headers) {
  const value = headers?.get?.("retry-after");
  if (!value) return 0;
  const seconds = Number(value);
  if (Number.isFinite(seconds) && seconds >= 0) return Math.min(seconds * 1000, 5_000);
  const date = Date.parse(value);
  if (Number.isNaN(date)) return 0;
  return Math.min(Math.max(0, date - Date.now()), 5_000);
}

const pause = (ms) => new Promise((resolvePromise) => setTimeout(resolvePromise, ms));

export async function submitUrlBatches(urls, keyDirectory, {
  fetchImpl = fetch,
  sleepImpl = pause,
  maxAttempts = SUBMISSION_ATTEMPTS,
  endpoint = INDEXNOW_ENDPOINT,
} = {}) {
  const key = await readKey(keyDirectory);
  const safeUrls = [...new Set(urls.map((url) => validatePublicUrl(url)))];
  const batches = [];
  for (let start = 0; start < safeUrls.length; start += MAX_URLS_PER_POST) {
    const batchUrls = safeUrls.slice(start, start + MAX_URLS_PER_POST);
    let result;
    for (let attempt = 1; attempt <= maxAttempts; attempt += 1) {
      try {
        const response = await fetchImpl(endpoint, {
          method: "POST",
          headers: { "content-type": "application/json; charset=utf-8" },
          body: JSON.stringify({ host: new URL(PRODUCTION_ORIGIN).host, key, urlList: batchUrls }),
          signal: withTimeoutSignal(),
        });
        const body = (await response.text()).slice(0, 2_000);
        const accepted = response.status === 200 || response.status === 202;
        const retryable = RETRYABLE_STATUSES.has(response.status) || response.status >= 500;
        result = {
          batch: batches.length + 1,
          count: batchUrls.length,
          status: response.status,
          accepted,
          validation_pending: response.status === 202,
          attempts: attempt,
          body,
          urls: batchUrls,
        };
        if (accepted || !retryable || attempt === maxAttempts) break;
        const delay = retryAfterMs(response.headers) || Math.min(1_000 * 2 ** (attempt - 1), 5_000);
        await sleepImpl(delay);
      } catch (error) {
        result = {
          batch: batches.length + 1,
          count: batchUrls.length,
          status: null,
          accepted: false,
          validation_pending: false,
          attempts: attempt,
          body: error?.message || String(error),
          urls: batchUrls,
        };
        if (attempt === maxAttempts) break;
        await sleepImpl(Math.min(1_000 * 2 ** (attempt - 1), 5_000));
      }
    }
    batches.push(result);
  }
  return batches;
}

export async function collectBuiltSitemapUrls(publishDir) {
  return [...(await getSitePageHashes(publishDir)).keys()];
}

export function compareUrlHashes(previous, current) {
  const added = [...current.keys()].filter((url) => !previous.has(url)).sort();
  const removed = [...previous.keys()].filter((url) => !current.has(url)).sort();
  const updated = [...current.keys()]
    .filter((url) => previous.has(url) && previous.get(url) !== current.get(url))
    .sort();
  return { added, updated, removed, unchanged: current.size - added.length - updated.length };
}

export async function retryFailedAuditFile(auditPath, {
  keyDirectory = fileURLToPath(new URL("../public/", import.meta.url)),
  fetchImpl = fetch,
  sleepImpl = pause,
} = {}) {
  const audit = JSON.parse(await readFile(auditPath, "utf8"));
  const failedUrls = [...new Set((audit.responses || [])
    .filter((response) => response.accepted !== true)
    .flatMap((response) => response.urls || []))];
  if (!failedUrls.length) throw new Error("The audit record contains no failed URL batches.");
  const keyState = await getPublishedKeyState({ keyDirectory, fetchImpl });
  if (keyState !== "valid") throw new Error("The live production key file is not verified; failed URLs were not resubmitted.");
  const responses = await submitUrlBatches(failedUrls, keyDirectory, { fetchImpl, sleepImpl });
  return {
    event: "indexnow_retry",
    submitted_at: new Date().toISOString(),
    source_submitted_at: audit.submitted_at || null,
    url_count: failedUrls.length,
    urls: failedUrls,
    responses,
  };
}

async function runCli() {
  const [command, auditPath] = process.argv.slice(2);
  if (command !== "retry-failed" || !auditPath) {
    console.error("Usage: node scripts/indexnow.mjs retry-failed <saved-audit-record.json>");
    process.exitCode = 2;
    return;
  }
  try {
    const report = await retryFailedAuditFile(auditPath);
    console.log(JSON.stringify(report));
    if (report.responses.some((response) => !response.accepted)) process.exitCode = 1;
  } catch (error) {
    console.error(`[IndexNow] ${error?.message || String(error)}`);
    process.exitCode = 1;
  }
}

if (process.argv[1] && fileURLToPath(import.meta.url) === resolve(process.argv[1])) {
  await runCli();
}
