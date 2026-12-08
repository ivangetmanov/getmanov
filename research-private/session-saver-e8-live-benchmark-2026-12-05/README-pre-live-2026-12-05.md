# E8 — Session Saver live export benchmark

**Field date:** 5 December 2026  
**Status:** Session Saver’s page access was observed in the isolated profile. A first synthetic prompt attempt was interrupted by Chrome switching back to the personal profile; whether the prompt reached the isolated chat is unknown. No export run is counted or verified.
**Researcher:** Session Saver developer. This is maker-run research, not independent third-party validation.

## What happened

- Created a new Chrome profile named “Session Saver E8 Benchmark” and left Chrome sync signed out.
- Recorded Chrome 158.0.8127.89 (Official Build, arm64) on macOS 26.3, build 25D125.
- Installed ChatGPT Session Saver from the Chrome Web Store. The listing and installed details page show version 2.67. In the isolated profile, its toolbar showed “Has access to this site” on the temporary chatgpt.com page.
- Attempted to add the high-visibility ChatGPT Exporter, Store ID ilmdofdhpnhffldihboadndccenlnfll. Chrome requested read/change access on chatgptexporter.com, chat.openai.com, and chatgpt.com. The install was canceled because the agreed scope was ChatGPT only.
- Opened a temporary ChatGPT URL in the clean profile. The user signed in directly; no credentials were entered by the researcher. The blank temporary chat is open and the sidebar is hidden.
- After the user authorized the pending site-specific access, a synthetic prompt attempt was made. Chrome focus changed to the personal profile before the isolated chat could be checked, leaving submission status unknown. No export action or result was observed.
- No completed export, purchase, production change, or publication has occurred in this wave.

## Evidence classes

This package keeps four classes separate:

1. **New E8 setup observations:** isolated profile, installed version, competitor permission gate, user sign-in, site-specific ChatGPT access, and an interrupted prompt attempt with unknown submission state.
2. **Historical live QA:** developer-maintained reports summarized in R6. The original exports and message inventories are not present for all runs.
3. **Synthetic fixture evidence:** Session Saver 2.67 source suite and the R6 generated reference inventories. The source suite passed 215/215 tests, but did not run the copied R6 references or the current ChatGPT interface.
4. **Listing statements:** current Chrome Web Store descriptions, prices, versions, and privacy disclosures. These are not measured export outcomes.

No new product-performance result is claimed. See methodology.md, results.jsonl, setup-observations.jsonl, and article.md.

## Files

- methodology.md — repeatable test steps and evidence rules.
- results.jsonl — the scenario-by-product outcome ledger; every not-run row is explicitly labeled.
- scenario-matrix.csv — tabular view of the full not-run matrix.
- manifest.json — package counts and publication state.
- run-log.csv — access probe only; no product export was run.
- candidate-inventory.csv — identities, versions, pricing boundaries, permission observations, and selection rationale.
- setup-observations.jsonl — raw-text notes from the new browser setup.
- build_results.py — rebuilds the 72-row scenario ledger.
- references/ — copied R6 reference inventories and derived expectations, unchanged.
- evidence-additions.jsonl — structured evidence suitable for later E3 ingestion.
- content-comparison.csv — current Session Saver content mapped to the available evidence.
- article.md — publication-ready article draft with the required maker disclosure and limits.
- budget-and-next-wave.md — no-purchase pilot budget and the next feasible wave.
- approval-and-access.md — exact remaining access requirements.
- raw/README.md — why no export files or screenshots are included.
- sources.md — source URLs, dates, and provenance.

Nothing in this private research package changes the extension or publishes a page.
