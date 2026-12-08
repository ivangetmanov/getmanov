# R6 — Session Saver benchmark research

**Research date:** 4 December 2026  
**Status:** Private research; no results have been published.  
**Scope:** Product identification, release provenance, historical QA review, deterministic fixture-suite rerun, and preparation for a controlled cross-product benchmark.

## Evidence labels

- **Current listing:** observed on a public product or help page on 4 December 2026.
- **Source review:** inspected local extension source and manifest; this does not prove runtime network behavior.
- **Fixture result:** shipped extraction and DOM-adapter code ran against controlled synthetic DOM and scroll fixtures. This is not a current ChatGPT production-interface test.
- **Historical live QA:** a prior QA record says the extension ran on real ChatGPT tabs. The current investigation did not reproduce it, and its original raw export/reference is not present in the located files.
- **Not tested:** no export was performed. A product listing or claim is not a measured result.

## Findings

1. The public Chrome Web Store listing identifies **ChatGPT Session Saver**, extension ID **negkdfmbiophoipcalliiemalkghlidj**, as version **2.67**, updated 14 October 2026. The adjacent extension repository is at commit **28c1af61c3be24984a02ef20c857ca6f28c5800c**, dated 13 October 2026, and its manifest also says 2.67.
2. The local file *chatgpt-session-saver-2.67-qa-candidate.zip* is a 78,220-byte, 16-entry package, SHA-256 d831e62b2759f8f186306e3db6098605875f13672eec0591db2a582624e782ef. Its manifest says 2.67 and its packaged source files match the adjacent repository. It is explicitly named a QA candidate; no signed or downloaded copy of the exact Store package was found. The separate *ChatGPT_Session_Saver 2_67.zip* is a source-tree archive containing repository metadata and is not the clean Store package.
3. On 4 December, the current 2.67 source suite passed **215/215 tests** in Node 24.14.0. These are deterministic fixtures, including 584-pair synthetic extraction cases, two DOM families, virtualized history, image-only turns, boundary checks, delayed loads, and recovery cases. No browser or production ChatGPT page was involved.
4. Historical live QA reports a 2.67 fix for a three-pair image conversation: the 2.66 candidate produced two pairs and mis-associated the middle response; 2.67 produced three aligned pairs and exact TXT content in about nine seconds. Visible Last 10/20/30 checks on that short chat also passed. A hidden Last 10 retained all three pairs but reported incomplete because it could not establish the short-chat boundary.
5. Historical long-chat QA also reports a significant hidden-tab gap: one hidden Last 20 returned 20 pairs while an independent source walk found four intervening source pairs missing. The exact expected output set, duplicates, and terminal status were not preserved in the report. The source QA document says this defect was not isolated or repaired. The current Store listing is 2.67, but there is no newer live retest in the material located here.
6. Earlier 2.66 live timings were 20.7 seconds for Last 10, 41.4 seconds for Last 20, 72.8 seconds for Last 30, and 1.8 seconds for a 13-message Current Position Down slice. They belong to a historical 2.66 candidate run and are not presented as current-version benchmark timings.
7. The public product page still labels its feature section “September 2026 · v2.65”; this is stale against the Store’s current 2.67 version. The page’s 584-pair statement is explicitly one real manual test with a completeness caveat. No original raw export or independent expected-message inventory for that historical conversation was found.
8. A high-visibility current-chat competitor, exact ID **ilmdofdhpnhffldihboadndccenlnfll**, has 200,000 Store users and advertises selected-message exports, multiple formats, and three free PDF exports per day. Another newly updated current-chat listing, exact ID **ioddojinokkfofhfcmenbodonlbkagii**, advertises message selection and says it requests all-sites host access. Neither competitor was installed or run.
9. The official account export and shared-link features address different tasks. Account export is a ZIP request that can take up to seven days, is unavailable in some managed workspaces, and is not documented as a one-conversation export. A personal-account shared link is a viewable snapshot available to anyone with the link; it is not a private local file. Manual copying is a valid one-off alternative, but was not tested on a virtualized long chat here.
10. No current production-interface cross-product comparison was run. A clean isolated ChatGPT test account/profile was not available, and running extensions against the chat requires granting active-tab or site access. The task explicitly says not to grant new sensitive permissions without approval. No third-party extension was installed, no personal conversation was opened, and no permission, account, or shared-browser state was changed.

## Files

- *methodology.md* — test protocol, normalization rules, coverage, and constraints.
- *product-candidates.md* — exact product IDs, Store visibility, claims, pricing, and permission disclosures.
- *public-benchmark-outline.md* — unpublished outline for a future public benchmark.
- *generate_references.py* — deterministic generator for synthetic, non-sensitive input fixtures.
- *references/* — generated message-level reference inventories and derived expected slices.
- *results/benchmark-matrix.md* — measured historical/fixture evidence and explicit not-tested rows.
- *results/session-saver-2.67-fixture-suite.tap.txt* — complete raw TAP output from the rerun.
- *results/session-saver-2.67-fixture-suite.meta.json* — command, timestamp, environment, and exit result.
- *raw/README.md* — explains why no new product export files are present.
- *sources.md* — linked source list and local provenance.

The research folder is outside the site’s public content tree and is untracked. Nothing was added to the extension repository or published.

The new JSONL reference fixtures were generated separately and were not consumed by the current source suite. The 215 tests use their existing internal generated scenarios. No product export has yet been compared with the new reference inventory.

