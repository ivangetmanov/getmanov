# E8 — Session Saver live export benchmark

**Research dates:** 5–6 December 2026  
**Researcher:** Session Saver developer. This is maker-run research, not independent third-party validation.  
**Current status:** 18 live export records and one separate capability observation are saved in the live addendum. The isolated Chrome profile later stopped appearing in the browser controller; more live UI runs are waiting for restoration of that same window.

## Measured highlights

- Both extensions exported the matched synthetic six-pair conversation with 12/12 messages, and the 30-pair conversation with 60/60 messages, in order.
- Session Saver’s Last 10 and Last 20 exports reported the requested pair counts but included stale pairs 1–3 and missed the first three pairs in each requested range. Its Last 30 run matched the full chat.
- ChatGPT Exporter’s Last 10, Last 20, contiguous three-pair, and non-adjacent three-pair selections matched the reference inventory.
- ChatGPT Exporter preserved the Last 20 message set in TXT, JSON, Markdown, and CSV. Rich-content Markdown, JSON, and PDF runs had format-specific transformations; the PDF was three A4 pages with substantial unused space and a split response.
- Session Saver’s visible popup exposed Export TXT but no PDF format control. No Session Saver PDF export was attempted; this is recorded as a capability observation, not an export failure.

## Conditions and limits

Tests used synthetic conversations in the isolated “Session Saver E8 Benchmark” Chrome profile. The ChatGPT UI showed the Free plan. Session Saver was version 2.67. ChatGPT Exporter had Store ID ilmdofdhpnhffldihboadndccenlnfll; its listing showed version 6.18.0, while the installed version was not separately verified. No purchases, paid API calls, production changes, or publication occurred.

The live addendum does not include a 584-pair dynamically loaded run, foreground/background comparison, interrupted-export recovery, or systematic stopwatch timings. At the last browser inventory check, only the profiles “Иван RED” and “Пользователь 1” were exposed; neither was used for testing. Resume additional UI work only after verifying the original isolated benchmark window.

## Evidence classes

1. **New live measured exports:** raw downloads checked against independently captured synthetic message inventories. See live-e8-2026-12-06/results-expanded.jsonl and comparison-expanded.csv.
2. **New capability observation:** visible Session Saver popup options, separate from an actual export. See live-e8-2026-12-06/evidence/session-saver-pdf-capability-2026-12-06.json.
3. **Historical live QA:** developer-maintained R6 reports whose original exports were not retained for every case.
4. **Synthetic fixture evidence:** R6 source-suite results and generated reference inventories; these are not current ChatGPT UI tests.
5. **Listing statements:** Chrome Web Store descriptions and policies; these are not performance results.

## Package contents

- article.md — updated publication-ready live-results draft, with developer disclosure and limitations.
- article-pre-live-2026-12-05.md — preserved setup-only draft.
- evidence-additions.jsonl — original structured evidence notes.
- evidence-additions-live-2026-12-06.jsonl — structured live findings suitable for E3 profiles and matrices.
- methodology.md, scenario-matrix.csv, references/, and results.jsonl — original R6-derived design and historical/setup ledger.
- live-e8-2026-12-06/ — dated live addendum with reproducible analyzer, raw exports, visual PDF review, checksums, expanded results, and scenario-status overlay.
- checksums-live-package-2026-12-06-v2.sha256 — checksums for the package files at this revision, excluding itself and Python cache files.
- budget-and-next-wave.md — no-purchase budget and remaining experiment plan.
- sources.md — source URLs, dates, and provenance.

The original scenario matrix and setup ledger are preserved. The dated live overlay is the source for the new observed runs. No production code or public page was changed.
