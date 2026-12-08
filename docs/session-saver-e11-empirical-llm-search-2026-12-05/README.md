# E11 — Empirical LLM Semantic Core & Search Behavior

Research date: 5 December 2026 (Europe/Belgrade)

## Package scope

This package contains ten new consumer-interface answer observations: eight Google AI Mode and two Brave Search AI/Ask responses. It includes exact submitted prompts, run conditions, normalized answer notes, visible source cards, platform observability, inferred concepts, language analysis, competitor evidence, content coverage, and a prioritized follow-up roadmap.

It also contains source snapshots from R2, R3, R4, E1, E3, E4, E7, and the E8 plan so the evidence can be interpreted without changing those source packages. The E2 archive was inspected, and its inventory is recorded here. No existing package or benchmark corpus was modified.

## Critical evidence boundary

No consumer interface in this E11 sample exposed raw generated query strings, query rewrites, search fan-out, or a query-to-source graph. Google showed the original prompt, answer and source groups. Brave showed source cards and process summaries, not generated searches.

Accordingly:

- directly-observed-query-corpus.csv has headers and zero query records.
- self-reported-query-corpus.csv has headers and zero records.
- inferred-query-corpus.csv contains researcher-derived concepts only. It does not claim that a model generated those searches.
- raw-observations.jsonl contains normalized UI notes, not verbatim answer exports.
- source URLs are blank when the UI showed opaque redirects or the destination was not retained. No paths were guessed.
- an answer recommendation or source card is not treated as a verified feature or privacy result.

Three source pages were opened and read directly for this E11 package: the OpenAI export Help Center page, a ChatGPT to Markdown Chrome Web Store listing, and pionxzh’s GitHub README/release view. Other result cards are labelled as seen but unread. The earlier research packages contain additional source reviews.

## File guide

- report.md — findings, what changed from R1–R7, coverage gaps, and roadmap.
- raw-observations.jsonl — one normalized observation per response.
- prompts.csv and run-log.csv — exact prompts and conditions.
- platform-observability-matrix.csv — E11 plus R3/R4 consumer-surface evidence.
- directly-observed-query-corpus.csv, self-reported-query-corpus.csv, inferred-query-corpus.csv — separate evidence classes.
- scenario-query-source-map.csv — scenario to prompt, sources, and answer concepts.
- source-register.csv — source identity, URLs where visible, and read status.
- competitor-discovery.csv — exact identity, claims, and verification boundary.
- multilingual-retrieval.csv — ten locales split into website, Store, UI and conversation-text tracks.
- information-requirements.csv — needs, prompt-sample counts, current coverage, and gaps.
- content-coverage-matrix.csv — E11 needs mapped to the current R2/E1/E2/E3 corpus.
- opportunity-roadmap.csv — evidence-backed next steps.
- access-and-execution-log.csv — browser access and service gates.
- metrics.json — sample denominators and interpretation.
- evidence-notes.md — provenance and limitations.
- SHA256SUMS.txt — hashes for package files.
- r2-, r3-, r4-, e1-, e3-, e4-, e7- and e8-prefixed snapshots — unchanged source evidence copies.

## Metrics interpretation

Counts describe this purposive experiment only. They are not market-wide query volumes, stable platform rankings, or conversion estimates. The exact prompt repeated across Google AI Mode and Brave Ask is one prompt family across two interfaces, not two unique needs.

