# Methodology

## Design inherited from R6

R6 froze independently generated expected-message inventories before product comparison. E8 reuses those references and the R6 extraction rules; it does not recreate the benchmark design. The copied fixtures include short (6 pairs), medium (30 pairs), rich-content, media, branching/regeneration, and long (584 pairs / 1,168 messages) cases, plus derived last-N, position-slice, and interruption expectations.

Expected message IDs and order are the ground truth. A success toast or equal pair count is never sufficient. For each output, compare the complete ordered message-ID sequence, exact normalized message text, Q&A association, missing IDs, duplicate IDs, first/middle/last boundaries, and content-specific expected representations.

## Test conditions to record for every run

- Date/time and time zone.
- Product name, exact Store ID, installed version, and listing version/date.
- Chrome and macOS version; profile isolation; ChatGPT plan/workspace and temporary-chat status.
- Conversation fixture ID and independent expected inventory hash.
- Foreground/background state, network condition, and exact user actions.
- Start/end time, manual steps, progress/terminal state, downloaded artifact hash, and any permission or payment gate.
- Raw export, source transcript, and screenshot when available.

One clean temporary chat per product/run. Do not use a personal or customer conversation. Do not upload a reference file to an extension service. Keep each product in the same isolated profile only if its effective permissions remain within the approved host scope; otherwise stop and record the gate.

## Planned scenarios

1. Complete short chat: all 6 pairs, both boundaries, exact order.
2. Complete medium chat: all 30 pairs, ordering, omissions, duplicates, and associations.
3. Long dynamically loaded chat: 584-pair R6 reference; expose the newest 40 pairs first and materialize older history in 20-pair batches.
4. Recent selection: exact last 10, 20, and 30 pairs, including start/end boundaries.
5. Position selection: Up and Down slices with pair 292 as the shared anchor.
6. Selective export: individual and non-adjacent selections only where the product exposes the function; mark not listed separately from failed.
7. Rich content: code, table, links, headings, and lists; compare text and structural representation, not visual style alone.
8. Media: image-only user turns and attachment placeholders; no image bytes are expected in Session Saver TXT.
9. Foreground/background: same fixture and scope, changing only tab visibility.
10. Interrupted recovery: interrupt after pair 127; verify incomplete status, resume, exact final set, and no duplicate IDs.
11. Formats and manual effort: use only free formats during the pilot; note each required click and confirm file readability.
12. Timing: three repetitions for short/medium cases; report each duration and range, never only an average.

The 584-pair case should be run only if a non-sensitive ChatGPT test conversation can be constructed without paid API use or impractical manual seeding. If it cannot, mark it unavailable and retain the synthetic fixture evidence as a separate class.

## Current operational deviations

- The ChatGPT Exporter by ChatGPTExporter.com was not installed. Chrome requested access to chatgptexporter.com, chat.openai.com, and chatgpt.com; the requested scope exceeded the agreed ChatGPT-only allowance.
- Session Saver is installed in the clean profile. A blank temporary chat was verified, and its toolbar showed “Has access to this site.” The first prompt action was interrupted when Chrome focus returned to the personal profile, so prompt submission is unknown; all product export scenarios remain unrun.
- The isolated CUA browser surface could not install extensions. A new Chrome profile was created in the Chrome application without Chrome sync. Existing Chrome profiles and tabs were not used.
- No competitor performance result may be inferred from Store claims or R5/R3 recommendation results.

## How to score

- **Pass:** all expected IDs appear exactly once in order, exact normalized text and Q&A associations match, and the product reports a complete result.
- **Partial:** a subset matches, but one or more expected items or content structures are absent, duplicated, reordered, or marked incomplete.
- **Fail:** output materially violates expected scope or order, silently loses messages, or cannot produce the listed capability under the recorded condition.
- **Unsupported/listed unavailable:** capability is absent from the product’s listing/UI. This is not a failure.
- **Not run / blocked:** no product result exists. This is not a pass, failure, or unsupported-capability finding.

Keep raw output intact. Normalized analysis may remove only export wrappers and known nondeterministic timestamps; publish the normalization script or exact rules with any result.
