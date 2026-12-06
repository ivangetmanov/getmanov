import {
  collectRemoteSitemapUrls,
  getPublishedKeyState,
  getSitePageHashes,
  submitUrlBatches,
} from "../../../scripts/indexnow.mjs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { readFile, rm, writeFile } from "node:fs/promises";

let pendingSubmission;

function isProductionBuild(constants) {
  if (constants?.IS_LOCAL === true || process.env.NETLIFY !== "true") return false;
  if (process.env.CONTEXT !== "production") return false;
  if (process.env.BRANCH && process.env.BRANCH !== "main") return false;
  return true;
}

function stateFilePath() {
  const safeId = String(process.env.BUILD_ID || process.env.DEPLOY_ID || "current")
    .replace(/[^a-zA-Z0-9_-]/g, "_");
  return join(tmpdir(), `getmanov-indexnow-${safeId}.json`);
}

function log(message) {
  console.log(`[IndexNow] ${message}`);
}

export async function onPostBuild({ constants }) {
  if (!isProductionBuild(constants)) return;

  pendingSubmission = undefined;
  const statePath = stateFilePath();

  try {
    const publishDir = constants?.PUBLISH_DIR;
    if (!publishDir) throw new Error("Netlify did not provide PUBLISH_DIR.");

    const currentHashes = await getSitePageHashes(publishDir);
    const currentUrls = [...currentHashes.keys()].sort();
    if (!currentUrls.length) throw new Error("The generated sitemap contains no public URLs.");

    const keyState = await getPublishedKeyState();
    if (keyState === "missing") {
      pendingSubmission = {
        mode: "initial",
        urls: currentUrls,
        keyDirectory: publishDir,
        preparedAt: new Date().toISOString(),
        skipped: [],
      };
    } else {
      const previousUrls = await collectRemoteSitemapUrls();
      const previousSet = new Set(previousUrls);
      const currentSet = new Set(currentUrls);
      const added = currentUrls.filter((url) => !previousSet.has(url));
      const removed = previousUrls.filter((url) => !currentSet.has(url));
      const common = currentUrls.filter((url) => previousSet.has(url));
      const previousHashes = new Map();
      const skipped = [];

      // Fetch current production HTML with bounded concurrency so page content,
      // canonical tags, and hreflang changes are detected after retrieval.
      const remote = await getSitePageHashes(null, {
        urls: common,
        remote: true,
        onPage: ({ url, hash }) => previousHashes.set(url, hash),
        onSkip: ({ url, error }) => skipped.push({ url, error }),
      });
      for (const [url, hash] of remote) previousHashes.set(url, hash);

      const updated = common.filter((url) => {
        if (!previousHashes.has(url)) return false;
        return previousHashes.get(url) !== currentHashes.get(url);
      });
      pendingSubmission = {
        mode: "changes",
        urls: [...new Set([...added, ...updated, ...removed])].sort(),
        keyDirectory: publishDir,
        preparedAt: new Date().toISOString(),
        counts: { added: added.length, updated: updated.length, removed: removed.length },
        skipped,
      };
    }

    await writeFile(statePath, JSON.stringify(pendingSubmission), { mode: 0o600 });
    const mode = pendingSubmission.mode;
    const counts = pendingSubmission.counts || { added: currentUrls.length, updated: 0, removed: 0 };
    log(`Prepared ${pendingSubmission.urls.length} URL(s) for ${mode} notification; added=${counts.added}, updated=${counts.updated}, removed=${counts.removed}, comparison_skipped=${pendingSubmission.skipped.length}.`);
    if (pendingSubmission.skipped.length) {
      log(`Some prior production pages could not be compared; they were not resubmitted. Skipped URLs: ${pendingSubmission.skipped.map((item) => item.url).join(", ")}`);
    }
  } catch (error) {
    pendingSubmission = { mode: "error", urls: [], error: error?.message || String(error) };
    log(`Change detection failed; deployment remains unaffected and no URLs will be submitted. ${pendingSubmission.error}`);
    try {
      await writeFile(statePath, JSON.stringify(pendingSubmission), { mode: 0o600 });
    } catch {
      // A missing handoff file must not fail a successfully built site.
    }
  }
}

export async function onSuccess({ constants }) {
  if (!isProductionBuild(constants)) return;
  const statePath = stateFilePath();

  try {
    const state = pendingSubmission || JSON.parse(await readFile(statePath, "utf8"));
    if (!state || state.mode === "error") {
      log(`No submission was made. ${state?.error || "No change-detection state was available."}`);
      return;
    }
    if (!state.urls.length) {
      log("No added, updated, or removed public URLs were found; skipping the API call.");
      return;
    }

    const keyState = await getPublishedKeyState({ keyDirectory: state.keyDirectory });
    if (keyState !== "valid") {
      log("The deployed key file is not verified yet; no API call was made. The next successful production deploy will retry changed URLs.");
      return;
    }

    const responses = await submitUrlBatches(state.urls, state.keyDirectory);
    const audit = {
      event: "indexnow_submission",
      submitted_at: new Date().toISOString(),
      mode: state.mode,
      prepared_at: state.preparedAt,
      url_count: state.urls.length,
      urls: state.urls,
      counts: state.counts || { added: state.urls.length, updated: 0, removed: 0 },
      comparison_skipped: state.skipped || [],
      responses,
    };
    log(`Audit record: ${JSON.stringify(audit)}`);
  } catch (error) {
    log(`Notification failed without affecting the successful deployment. ${error?.message || String(error)}`);
  } finally {
    try {
      await rm(statePath, { force: true });
    } catch {
      // Cleanup is best effort only.
    }
  }
}
