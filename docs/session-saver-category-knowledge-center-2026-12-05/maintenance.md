# Maintenance guidance

## Update triggers

Recheck a source when any of the following changes or is likely to have changed:

- Chrome Web Store version, update date, publisher, Store ID, permissions, privacy disclosure, or plan text.
- A vendor feature, price, quota, supported AI service, output format, privacy policy, or recovery statement.
- OpenAI account-export eligibility, delivery timing, link expiry, archive contents, share-link access, or transfer limitations.
- A controlled E8 result that materially changes a documented fit or identifies a reproducible failure.

## Source review procedure

1. Open the current official product page, Store listing, policy, or repository. Do not update from a search snippet or mirror when a primary source is available.
2. Confirm the exact publisher and Store ID. Preserve separate records for reused names such as ChatGPT Exporter and AI Chat Exporter.
3. Record the observation date and current version/update date separately. Do not backdate or overwrite older research snapshots.
4. Update `src/data/session-saver-category-reference.json`, `source-register.csv`, `fact-records.jsonl`, the appropriate entity page data, and this package's README change note together.
5. Use “unknown,” “not stated,” or “not independently tested” where evidence is missing. Do not translate a documentation gap into a product limitation.
6. For privacy claims, preserve the vendor statement, Chrome Web Store disclosure, code-inspection result, and live network observation as separate evidence types.
7. For a measured result, capture exact version, test fixture, browser/OS, steps, artifact, failures, and tester relationship. Never use R5 scenario-fit scores or R6 fixtures as live comparative extension results.

## Freshness cadence

- Check OpenAI help sources before updating account eligibility, export timing, sharing access, or account-transfer guidance.
- Check Store listings at least quarterly for profiled extensions and whenever a version-sensitive claim is cited in another article.
- Recheck pricing immediately before any public statement about cost or free limits.
- Remove stale prices or mark them as historical when the primary page no longer shows them.

## E8 handoff

E8 owns live comparative product testing. Its verified results can be added in a clearly labeled “Observed in a controlled test” field beside the existing vendor facts. Keep version, test conditions, and evidence links attached. Do not replace vendor claims silently or imply an independent review when the tester is affiliated with Session Saver.

## Publication boundary

This package is prepared for coordinated review and release. It was not deployed or published in this work.
