# Methodology and test protocol

## Objective

Compare conversation-export tools by the user task they solve: saving one current conversation, selecting a portion, preserving a long thread, keeping readable formatting, retaining media references, backing up an account, or sharing a viewable conversation. Do not collapse these jobs into one score.

## Test inputs

The fixtures are synthetic and deterministic. Each message has a unique stable ID, role, exact text, pair ID where applicable, branch metadata where applicable, and media metadata where applicable. The message inventory exists independently of any exporter output. The reference generator is *generate_references.py*.

The new JSONL references were generated and structurally validated in this round, but were not loaded into the Session Saver suite. The 215-test source suite uses its own internal generated scenarios. No export from the products under comparison was matched against the new JSONL inventory yet.

Core scenarios:

| Scenario | Reference size | Main checks |
| --- | ---: | --- |
| Short text | 6 Q&A pairs / 12 messages | Complete short-chat boundary detection |
| Medium text | 30 Q&A pairs / 60 messages | Exact content, order, association |
| Very long | 584 Q&A pairs / 1,168 messages | Full inventory, missing/duplicate messages, ordering |
| Virtualized history | Same 584-pair inventory | Initially expose only the newest 40 pairs; older history materializes in 20-pair batches |
| Rich text | 4 pairs / 8 messages | Headings, lists, code, table, links, exact text |
| Media | 3 pairs / 6 messages | Text-plus-image, two-image-only user turn, generated-image marker; no binary image is embedded |
| Recent selection | Derived from the 584-pair inventory | Exact last 10, 20, and 30 pairs and both boundaries |
| Mid-conversation position | Derived from the 584-pair inventory | Up and Down slices with pair 292 as a shared anchor |
| Interrupted and recovered | Same 584-pair inventory | Prefix checkpoint at pair 127, explicit incomplete status, recovery to exact full set with no duplicate IDs |
| Foreground/background | Same 584-pair inventory | Identical source with only tab visibility changed |
| Branch/regeneration | 2 branches | Selected visible branch versus all-branch export only where the product explicitly supports it |

## Measurement rules

- Count unique source message IDs, not display rows or requested pair totals.
- Compare role, stable ID, exact text, source order, Q&A association, and first/last boundaries independently.
- Treat an export as complete only when its unique message inventory matches the expected set. A requested count or “complete” status alone is insufficient.
- Record silent omissions separately from explicit incomplete/error status. Preserve partial output and record recovery as a second result.
- Normalize output wrappers and format-specific role labels, but do not normalize away content, IDs, chronology, or association. Compare semantic content before formatting.
- Record formatting separately: heading/list/table structure, code block boundaries, links, equations, and rendered visual layout. Plain text may pass semantic comparison while losing visual formatting.
- Record media separately from text. Distinguish a filename/link, attachment-count placeholder, metadata record, downloaded image, and embedded image bytes. The synthetic media fixture has metadata only.
- For unsupported features, record “unavailable/not claimed.” Do not score an unsupported feature as a failed implementation.
- Record elapsed wall time from the user’s start action to a usable saved artifact, and manual actions by counted interactions. Do not compare fixture-suite runtime or in-memory unit timing with a UI export.
- Record browser and OS version, product and extension version, account/workspace type, conversation ID pseudonym, date/time/time zone, tab visibility, network condition, and exact steps. Use multiple repetitions for timing and disclose all runs.

## Candidate selection

Candidates were selected from live Chrome Web Store search results and product pages, Store visibility, user recommendations, and overlap with one-conversation export tasks. Exact extension IDs are in *product-candidates.md*. Native account export, shared links, and manual copy are included as task alternatives, not extension competitors.

## Safety and execution boundary

This round did not install or run any third-party extension, open a user conversation, change account authentication, or request a new permission. Session Saver’s local source and fixture suite were inspected. Its package requires activeTab and scripting for the current tab plus local storage; optional telemetry requires separate access to getmanov.com. The candidate current-chat extension whose Store text explicitly says it requests all-sites host access was not installed.

No clean test ChatGPT account/profile was supplied for this round. A live production-interface comparison needs a separate isolated profile containing only the synthetic fixtures and approval for the required tab/site access. Until then, product-page claims and historical live QA remain distinct from current production measurements.

## Reproduction

1. From this folder, run *python3 generate_references.py*. The generated JSONL files contain synthetic source messages and stable expected inventories.
2. From the Session Saver source repository at *../ChatGPT_Session_Saver stable — ветка 2 (actual)*, run *node --test --test-reporter=tap tests/dom-adapter.test.js tests/extraction-engine.test.js tests/extraction-validation.test.js tests/job-registry.test.js tests/popup-rehydration.test.js tests/session-saver-telemetry.test.js*. The captured 4 December run is in *results/session-saver-2.67-fixture-suite.tap.txt*.
3. For live testing, create a fresh isolated browser profile and load only synthetic conversations. Review each candidate’s exact Store ID, permissions, and network policy before any install. Keep raw exports and screen/video evidence private.
4. Follow every supported scope in the same input conversation. Save an untouched raw export, then create a separate normalized comparison. Capture exact source and export message IDs before deriving counts.
5. Report unsupported, unavailable, not tested, and failed as different states.

## Limits of this round

- The fixture suite is a controlled DOM harness, not the current ChatGPT production interface.
- Historical QA timings lack a complete browser/OS/account record and are not reproducible from the files located.
- The original historical 584-pair live export and its independently verified source inventory were not found.
- Competitor privacy disclosures, feature descriptions, Store counts, and prices are publisher/Store snapshots; they were not independently validated by extension execution.
- No network trace was captured for any product. Static code and Store disclosures are identified as such in the matrix.
- One current ChatGPT interface version, language, account plan, and browser build would not establish behavior for all users even after a future live run.

