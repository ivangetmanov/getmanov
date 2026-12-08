# R5 Session Saver Competitive RAG Laboratory

Research-only package observed 2026-12-04. See [research-report.md](research-report.md) for findings and limits, [experimental-registry.md](experimental-registry.md) for conditions and deviations, and [evaluation-codebook.md](evaluation-codebook.md) for coding rules.

## Data map

- Public evidence: `public-product-fact-cards.jsonl`, `source-register.csv`, `discovery-and-provenance.md`.
- Separate internal-only facts: `verified-unpublished-facts.md`. Do not treat as public copy or evidence.
- Scenarios: `scenarios.json`.
- Preregistration: all `preregistration-*.md` files.
- Raw model prompts and answers (41 answers): `trial-records.jsonl`, `follow-up-trial-records.jsonl`, `freshness-follow-up-trials.jsonl`, `relevance-schema-matched-follow-up-trials.jsonl`.
- Failed process attempt with no answer: `process-events.jsonl`.
- Coded-only prior baseline (7 records, no prompt/response): `baseline-coded-results.jsonl`; do not pool with raw responses.
- Response-level codes: `coded-results.csv`; summary: `evaluation-summary.md`.

## Reuse cautions

All model-response studies used fixed supplied context. They do not demonstrate live search ranking, retrieval, or product success. Vendor statements are labeled as claims. No extension was installed, no export was exercised, no paid API was used, and no production page was edited. Early prompts preserve the product versions then supplied. The relevance-mapping follow-up is incomplete after an account-change UI error; its failed slot is not counted as a response.
