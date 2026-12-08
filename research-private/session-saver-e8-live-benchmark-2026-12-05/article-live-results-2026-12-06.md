# What an export success message missed: a live ChatGPT extension benchmark

**Research date:** 6 December 2026  
**Disclosure:** The study was conducted by the developer of ChatGPT Session Saver. It is maker-run research, not independent third-party validation.

A successful export message and a correct pair count do not prove that an extension exported the requested messages. In this live comparison, both extensions handled full synthetic conversations of six and 30 question-and-answer pairs. But when Session Saver was asked for the last 10 or 20 pairs, its downloaded files contained earlier pairs that were outside the requested range and omitted the first three pairs that should have been included.

The experiments used a dedicated Chrome profile, synthetic test conversations, and an independently established message inventory. We compared the downloaded files against expected message IDs, prompt and response text, chronology, and pairing. The work adds 18 live export records to the E8 benchmark package. It does not establish behavior for every account, conversation, or extension release.

## What we tested

We tested ChatGPT Session Saver 2.67 (Chrome Web Store ID negkdfmbiophoipcalliiemalkghlidj) and ChatGPT Exporter - ChatGPT to PDF, MD, and more (Store ID ilmdofdhpnhffldihboadndccenlnfll). The competing extension’s Store listing showed version 6.18.0; its installed version was not separately verified. Chrome 158.0.8127.89 ran on macOS 26.3. The isolated ChatGPT UI showed the Free plan. Tests used synthetic data only. No purchases, API calls, or production changes were made.

The baseline was a 30-pair chat with unique pair IDs. We captured a separate visible transcript and compared every exported prompt and response to that reference. We also checked a matched six-pair chat, recent-pair ranges, contiguous and non-adjacent selections, and a one-pair formatting case containing code, a table, links, and a small synthetic image. Export status messages were recorded as interface observations; they did not replace the file comparison.

## Full-conversation results

Both products exported the six-pair synthetic conversation with all 12 expected messages in order. Both also exported the 30-pair conversation with all 60 expected messages in order. These results show successful full-chat runs at those two sizes in this environment.

The 30-pair test required older history to be loaded for Session Saver. It eventually reported 30/30 pairs, and its export matched the independent 60-message inventory. ChatGPT Exporter showed 60/60 in its selector and its download contained the same full sequence.

## Recent-range results differed

Session Saver reported completion for both recent-range runs, but the contents did not match the requested ranges:

| Request | Expected range | Session Saver output | ChatGPT Exporter output |
|---|---|---|---|
| Last 10 pairs | 21–30 | 1–3 and 24–30; pairs 21–23 missing | Exact pairs 21–30 |
| Last 20 pairs | 11–30 | 1–3 and 14–30; pairs 11–13 missing | Exact pairs 11–30 |
| Last 30 pairs | 1–30 | Exact full conversation | Full-chat coverage verified |

The Session Saver files still contained the requested number of pairs, so a count-only check would have missed the incorrect substitutions. The Last 30 result matched the entire 30-pair conversation. ChatGPT Exporter’s last-10 and last-20 selections were verified against the same inventory. It also exported a contiguous three-pair selection and a non-adjacent selection of pairs 3, 16, and 29 with the expected messages in conversation order. Session Saver’s visible scope menu did not expose individual non-adjacent selection in this run.

## Format and rich-content observations

For the same 40 selected messages from pairs 11–30, ChatGPT Exporter’s TXT, JSON, Markdown, and CSV outputs contained the expected pair sequence and prompt/response associations. The raw Markdown preserved emphasis markers; they were removed only for semantic text comparison. CSV used a metadata preamble and a wide row.

A separate one-pair formatting case exposed differences among rich-content formats. Session Saver’s TXT export included three earlier synthetic pairs from a preceding test, so it contained four pairs while the active chat and the competing selector showed one pair and 2/2 messages. Its TXT representation flattened the code and table and did not retain the link destinations. The popup exposed an Export TXT action but no PDF control; we recorded PDF as not offered in that observed UI and did not attempt a Session Saver PDF export.

ChatGPT Exporter’s Markdown file contained the correct one prompt/response pair and preserved the code fence and table structure. It changed the visible link labels to domain names, appended utm_source=chatgpt.com to the two link targets, and changed the literal image placeholder from [image: synthetic red swatch] to $$image: synthetic red swatch$$. The attachment was represented by a signed ChatGPT backend image URL.

Its JSON file had the correct two messages but flattened code and table structure and omitted the tested link destinations and attachment metadata. The PDF contained one prompt and one response across three A4 pages. Visual review found the code, table, and synthetic image rendered and the literal placeholder visible. The visible link labels were domains. With the observed Table of Contents and Page Break Per Prompt defaults enabled, the first page was mostly blank title/metadata/summary; the assistant response split across pages two and three, and the Table heading appeared at the bottom of page two while its rows began on page three. This is one PDF run, not a general finding about every PDF setting.

## What these results do and do not show

The live data supports two specific product observations. First, both extensions completed the tested full-chat runs at six and 30 pairs, and ChatGPT Exporter completed the tested recent and selective ranges. Second, Session Saver’s tested Last 10 and Last 20 outputs were wrong despite showing the requested pair counts. The one-pair rich-content test also found stale prior data in its TXT output. The recorded failures are included even though Session Saver is the product being studied by its developer.

We did not complete a live 584-pair dynamically loaded conversation, background-tab comparison, interrupted-export recovery run, or a systematic timing study. R6’s 584-pair result is synthetic fixture evidence, not a current production-interface test. We did not install or test another exporter. The ChatGPT Exporter model label gpt-6-mini is exporter-provided metadata and does not independently verify backend routing.

The image case used one 32×32 synthetic PNG and is not a general image-handling evaluation. In the visible chat response, ChatGPT described the image as a solid red swatch with a darker red area near the bottom; the fixture had a one-pixel black border. That single model description is noted separately from the extensions’ export behavior.

## Reproduction materials

The package preserves raw exports, visible reference transcripts, expected message inventories, file hashes, a machine-readable result ledger, scenario comparison tables, PDF page renders, and a record of the Session Saver format controls. The live-run addendum in live-e8-2026-12-06/README.md lists conditions and scenario-level results. The original setup-only article remains in article-pre-live-2026-12-05.md.

All tests were run by the Session Saver developer. This report is not independent validation, and the results should be interpreted as measured observations from one isolated setup and the listed extension versions.
