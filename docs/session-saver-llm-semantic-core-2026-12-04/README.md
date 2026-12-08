# R4 — Session Saver LLM Semantic Core

Research package date: 2026-12-04. Scope: observed retrieval behavior and the evidence available for improving discovery of Session Saver, a Chrome tool for saving the active ChatGPT conversation to a local text file.

## Files

- report.md — findings, method, primary-source review, evidence limits, and the proposed semantic core.
- observed-query-corpus.jsonl — five verbatim researcher-authored prompts and their observable ChatGPT Search outcomes. Hidden generated queries and unexposed retrieval candidates are explicitly null.
- query-source-scenario-map.csv — scenario-to-prompt, visible search signal, source citations, and recommendations.
- platform-observability.csv — platform-by-platform view of query, action, source, citation, grounding, model, and billing observability.
- traditional-seo-query-evidence.csv — Search Console query strings, kept separate from LLM prompts and generated queries.
- session-saver-content-coverage.csv — existing product and editorial routes mapped to scenario coverage.
- hypothetical-query-gaps.csv — candidate language to test later, explicitly not observed generated queries.
- literature-review.csv — primary research and methods with applicability limits.
- costed-next-wave.md — proposed API experiment, assumptions, current official pricing references, variance, and estimated budget. No paid calls were made.

## Provenance and interpretation

The five R4 observations came from researcher-authored prompts submitted to ChatGPT Search in dedicated, signed-out in-app browser tabs. The browser UI showed a web-search indicator and answer-visible source links. It did not expose generated search queries, a complete retrieved candidate set, a stable model identifier, or usage and billing. Therefore, each corpus row records generated_queries as unavailable and retrieved_candidates as unavailable. Citation/source links are not being represented as the full set of sources consulted.

The prompts are exploratory stimuli, not user-submitted questions or a representative sample. Keep them distinct from (a) prior Session Saver baseline prompt registrations, (b) prior Pet Sitting platform observations, (c) traditional SEO/Search Console queries, and (d) the hypothetical query gaps in this package.

Independent same-day research is cited with its own provenance in report.md. It was not merged into the R4 five-prompt corpus, and its observations retain its own sample sizes and method.

## Safety and change scope

No paid API usage, production changes, shared account setting changes, analytics changes, or browser changes were made. Artifacts are confined to this directory.
