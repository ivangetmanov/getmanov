# E8 live ChatGPT export experiments — 2026-12-06

This addendum contains newly measured results from an isolated Chrome profile named **Session Saver E8 Benchmark**. Tests used only synthetic ChatGPT conversations. Session Saver 2.67 and ChatGPT Exporter (Store ID `ilmdofdhpnhffldihboadndccenlnfll`; listing version 6.18.0, installed version not separately checked) ran against the same saved 30-pair chat where noted. ChatGPT showed the Free plan. No paid products or API calls were used.

## Measured results

| Scenario | Session Saver | ChatGPT Exporter |
|---|---|---|
| Short full chat, 6 pairs | Pass: 12/12 observed messages in order | Pass: 12/12 observed messages in order |
| Medium full chat, 30 pairs | Pass: 60/60; older history loaded to reach 60 messages | Pass: selector 60/60; 60 messages exported |
| Last 10 pairs (21–30) | **Fail: reported 10/10, but exported pairs 1–3 and 24–30; pairs 21–23 missing** | Pass: exported pairs 21–30 in order |
| Last 20 pairs (11–30) | **Fail: reported 20/20, but exported pairs 1–3 and 14–30; pairs 11–13 missing** | Pass: selected 40/60 messages; exact pairs 11–30 in order |
| Last 30 pairs (1–30) | Pass; this is the entire 30-pair chat | Full 30-pair export covers the same full range |
| Contiguous selection, pairs 10–12 | No arbitrary-message selector shown in current scope menu | Pass: selected and exported six messages for pairs 10–12 |
| Non-adjacent selection, pairs 3, 16, and 29 | No arbitrary-message selector shown in current scope menu | Pass: individually selected six messages; exact pair IDs, order, and text |
| Format fidelity, Last 20 pairs (11–30) | Not run | Pass in JSON, Markdown, and CSV: each retained all 40 selected messages, exact pair order, prompt/response content, and Q&A association |
| Rich chat: code, table, links, and image, 1 pair | **Fail: reported/exported 4 pairs, including 3 stale pairs from the prior synthetic chat; code/table/link structure flattened. PDF was not offered in the observed popup** | Markdown and JSON had 1 pair; formatting and links changed. PDF had 1 pair across 3 A4 pages, rendered code/table/image, but changed visible link labels and had substantial whitespace plus an orphaned heading |

The Last 10 and Last 20 scope results are materially wrong even though each reports the requested pair count. The mismatch was verified from the downloaded raw TXT, not inferred from the progress message. The Session Saver scope menu exposed Entire chat, Last 10/20/30 pairs, From current position down, and From current position up. Arbitrary non-adjacent selection was not exposed there.

ChatGPT Exporter passed both recent-range checks: 20/60 messages for pairs 21–30 and 40/60 messages for pairs 11–30. The Last 20 selection used the visible first prompt for pair 11 and a Shift-click on the final response for pair 30; the raw TXT contains all and only pairs 11–30.

The same visible 40/60 selection (pairs 11–30) was exported in JSON, Markdown, and CSV. Each raw file was parsed separately and compared against the same observed transcript. All formats contained exactly pairs 11–30, with matching prompt and response content, chronological order, and correct Q&A pairing after Markdown emphasis normalization. The Markdown file bolded assistant key sequences; those markers remain in the raw file and are stripped only for semantic text comparison. CSV used a metadata preamble and a wide row whose non-empty cells retained the selected source positions.

The new one-pair rich-content chat contained a Python code block, a two-row Markdown table, two synthetic example links, and a 32×32 synthetic image fixture. Session Saver reported four pairs and included three `R6M` pairs from the preceding chat, despite the active page containing one pair and ChatGPT Exporter detecting 2/2 messages. Its TXT output flattened the code, table, and link destinations. ChatGPT Exporter Markdown retained code/table structure, changed both link labels to domain names, appended `utm_source=chatgpt.com` to both targets, and changed `[image: synthetic red swatch]` to `$$image: synthetic red swatch$$`; its attachment was represented by a signed backend image URL. The JSON export had the correct one-pair count but flattened the code/table, omitted link destinations and attachment metadata, and used the same `$$...$$` placeholder. The ChatGPT reply described the fixture as a solid red swatch with a darker-red area near the bottom; the actual PNG has a one-pixel black border around a red interior. This is one synthetic observation, not a general image-recognition claim.

The same 2/2 selection was exported to PDF. The completed download was 140,673 bytes, three A4 pages, with no stopwatch duration recorded. Visual inspection found one prompt and response in order; the code block, table, and attached PNG were rendered, and the literal image placeholder remained visible. Hyperlink labels displayed as `example.com` and `example.org`. With the observed default Table of Contents and Page Break Per Prompt settings enabled, page 1 was mostly blank title/metadata/summary, the response split between pages 2 and 3, and the Table heading was left at the bottom of page 2 while its rows began on page 3. This PDF-specific layout result is one run.

The Session Saver popup was checked on the same chat after the PDF result. It showed an `Export TXT` action and no PDF selector or format control. No Session Saver PDF export was attempted; the capability is recorded as not offered in the observed popup, not as a failed export. Its popup still reported four cached pairs while the page and competitor selector showed two messages.

## Evidence and comparison rules

- `raw/` preserves downloaded exports without edits, including the PDF used for page-level visual review.
- `evidence/session-saver-pdf-capability-2026-12-06.json` records the visible Session Saver format controls; it is a capability observation, not an export file.
- `evidence/pdf-render/` contains rendered page review images derived from the raw PDF.
- `raw/chatgpt-observed-reference-medium-30-2026-12-06.jsonl` and `raw/chatgpt-observed-reference-rich-content-2026-12-06.jsonl` contain visible ChatGPT transcript captures. The rich-content transcript records its synthetic image fixture and accessibility-visible rich elements.
- `results-expanded.jsonl` and `comparison-expanded.csv` retain the earlier short-chat result records and add these new runs.
- `live-scenario-status.csv` is an overlay; the original R6 benchmark matrix remains unchanged.
- Pair IDs, order, prompt-to-answer association, duplicates, and missing/unexpected ranges are compared. TXT whitespace is normalized only for comparison; raw output is untouched.
- Markdown inline emphasis is removed only for the semantic text comparison; the raw Markdown retains the extension's bold formatting around assistant key sequences.
- ChatGPT Exporter showed `6/60` selected for the non-adjacent run; its raw export contains only pairs 3, 16, and 29, with all six messages in conversation order.
- `rich-content-fidelity` rows separate message completeness from rich-format fidelity. The Session Saver result includes three stale synthetic pairs, so the expected one-pair chat fails completeness even though its current prompt/response also appear in the file.
- Export action time was not stopwatch-measured for the medium/range cases. Session Saver's changing “Approx wait” is a UI estimate, not measured elapsed time. We therefore do not report export-duration values for these cases.

## Conditions and limits

The 30-pair synthetic chat began in Temporary Chat and was explicitly saved to history before the full-history scrape/export so both extensions could operate on the same saved conversation. ChatGPT Exporter returned an Export Success UI state and visibly showed 60/60 or the relevant selected count. Session Saver's full 30-pair run initially found 58 messages, then loaded older history until it found 60 and reported 30/30 pairs. The rich-content run tested one attached synthetic 32×32 PNG; it does not establish performance for other media, branches, very long 584-pair chats, interruptions, or background-tab behavior. The CTE UI displayed `gpt-6-mini` labels on exports; labels are exporter metadata and not independent verification of backend routing.

These are developer-run product tests, not independent third-party validation. No production code, publication, or purchase was performed.
