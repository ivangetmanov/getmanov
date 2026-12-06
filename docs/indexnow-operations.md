# IndexNow operations

The production site uses a local Netlify Build Plugin. `onPostBuild` compares the generated public sitemap inventory and rendered page HTML with the currently deployed production version. After Netlify reports a successful production deploy, `onSuccess` submits only added, materially changed, and removed sitemap URLs to `https://api.indexnow.org/indexnow`.

## Key and verification

The IndexNow key is a persistent 64-character hexadecimal value. The file named `<key>.txt` is published from `public/` to the domain root, as required by IndexNow. The plugin checks that the live file is present and matches before it diffs or submits. Do not rotate or rename the key without updating and deploying its matching public file.

## URL detection

- The generated and live sitemap inventories define the public, indexable URL set. Only HTTPS URLs on `getmanov.com` are eligible.
- New and removed sitemap URLs are detected by set difference.
- Existing URLs are compared by SHA-256 fingerprints of normalized rendered HTML. Fingerprints ignore executable script bodies and formatting whitespace but retain page content, title and description metadata, canonical URLs, hreflang links, structured data, and resource references.
- The comparison runs with four concurrent reads. If a prior page cannot be retrieved, that URL is logged and skipped instead of being assumed changed.
- On the first deploy, if the production key path returns HTTP 404, the successful deployment submits the entire current sitemap URL inventory once. On later deploys, only set or rendered-page differences are sent.
- Preview, branch, and local builds do not submit IndexNow notifications.

## Submission and recovery

Each successful production deploy emits a structured `[IndexNow] Audit record` in its Netlify deploy log, including submission time, exact URL list, change counts, and each HTTP response. HTTP 200 means the notification was received; HTTP 202 means it was received while key validation is pending. Neither response proves that a crawler visited, indexed, ranked, or used a URL in an AI answer.

Network errors, HTTP 408/425/429, and HTTP 5xx receive at most three attempts with bounded backoff. HTTP 400/403/422 are logged as validation or configuration errors and are not retried. All detection and submission failures are caught by the plugin and cannot fail or invalidate a successful site deploy. A skipped or failed URL can be notified again when a later deployment changes it; a full inventory resubmission should be reserved for a deliberate recovery after checking the deploy log and live key.

To retry only failed batches, save the JSON object after `Audit record:` from the Netlify deploy log as a local JSON file, resolve any validation issue, and run `node scripts/indexnow.mjs retry-failed <saved-audit-record.json>`. The command verifies the live production key, resubmits only URLs from failed batches with the same bounded retry policy, and prints a new JSON audit record. It does not resend accepted 200/202 batches.

## Local checks

Run `npm run test:indexnow` for parser, URL-safety, change-detection, and retry tests. The ordinary Astro build creates the sitemap and root key file; the plugin itself only performs production comparison and notification when running in Netlify's `production` context on `main`.
