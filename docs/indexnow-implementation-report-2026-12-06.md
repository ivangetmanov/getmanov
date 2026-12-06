# IndexNow implementation report — 6 December 2026

## Implementation

- Added a persistent 64-character hexadecimal protocol key at the production site's static root through `public/<key>.txt`.
- Added a local Netlify Build Plugin configured through `netlify.toml`. On production `main` builds, it compares the generated sitemap and rendered page output with the currently deployed public version, then submits only added, materially changed, and removed public URLs after Netlify reports deployment success.
- The page fingerprint retains visible HTML, metadata, canonical URLs, hreflang, structured data, and asset references while ignoring executable script bodies and whitespace-only formatting differences.
- Added bounded API retries, exact response logging, validation handling, a failed-batch recovery command, and unit tests. Preview, branch, and local builds do not submit URLs.

## Verification completed

- `npm run test:indexnow`: **13 passed, 0 failed**.
- `npm run verify`: **passed** (Astro build and existing link, analytics, pet-sitting calendar, enquiry, article, SEO, and pricing checks).
- `netlify build --offline --context deploy-preview`: **passed**; Netlify loaded the local plugin and built the site without production credentials or API submissions.
- A build from the exact current production commit generated 94 sitemap URLs. The comparison checked all 94 against the live site: **0 added, 0 updated, 0 removed, 0 skipped**. No IndexNow POST was sent during this baseline check.
- The generated key's expected production URL currently returns HTTP 404, confirming the key is not yet deployed.

## Production release and initial notification

Production is currently served by Netlify site `getmanov`, branch `main`, commit `68901c443f95d4e6e90bf56452fb653c99d16751`, last observed successful deployment 2 December 2026. The shared local `main` is four committed changes ahead of `origin/main` and has 90 modified or untracked paths from concurrent work. I kept this implementation on a separate branch based on the current production commit and did not push to `main`, trigger a production deployment, or submit URLs, to avoid advancing or disrupting that active release train.

Consequently, production verification and the initial IndexNow API response are **pending**. After this branch is integrated through the safe production release, its first successful deploy will verify the live key file and submit the then-current public sitemap inventory. The exact URL list, timestamp, and API status will be recorded in the Netlify deployment log as a structured audit record. A 200 or 202 confirms notification receipt only; it does not establish crawling or indexing.
