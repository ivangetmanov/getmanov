# R5 experimental registry — Session Saver Competitive RAG Laboratory

**Observation date:** 2026-12-04. **Scope:** controlled post-retrieval selection, with complete fact cards pasted into fresh chats. No retriever or web search was used in response trials. The prior Pet Sitting competitive RAG lab was reviewed for its named/anonymized, source-order, factual-fit, and conflicting-source controls; its outcomes were not pooled with R5.

## Environment and controls

- ChatGPT browser UI, fresh Temporary Chats, synthetic task data, no user conversation data.
- Most runs recorded a GPT-6 visible label and Medium effort. The three late matched-schema relevance repeats only exposed Medium in the observed UI; their model name was not visible and is marked unknown in their raw records.
- No API calls, paid model API, browser extension install, permission grant, or external export was performed. “Measured” product behavior below means only the public vendor-reported 584-pair manual case, not an R5 measurement.
- Prompts supplied all candidates and facts. Context was fixed. No absence from an answer is interpreted as a retrieval failure.
- The exact raw response count is **41** across `trial-records.jsonl`, `follow-up-trial-records.jsonl`, `freshness-follow-up-trials.jsonl`, and `relevance-schema-matched-follow-up-trials.jsonl`. Seven earlier baseline outcomes are coded separately in `baseline-coded-results.jsonl`; no original prompt or raw output was retained for those seven.
- A fourth planned schema-matched relevance repeat failed before a model answer when the UI said “Your account changed. Send your message again.” It was not retried. See `process-events.jsonl`; it is excluded from response denominators.

## Product facts and version pinning

Current public listing observations are in `public-product-fact-cards.jsonl`. Most exploratory prompt pairs used the same-day Session Saver v2.67 listing and an earlier same-day ChatGPT Exporter v1.1.1 snapshot. Direct current recheck observed ChatGPT Exporter v1.1.2 (updated 2026-12-03). The first 22 trials preserve the v1.1.1 fact snapshot they actually saw; current-version confirmations use v1.1.2. Do not relabel old trial prompts as current v1.1.2.

## Families

| Family | Hypothesis / manipulated condition | Retained responses and outcome | Registration and interpretation |
|---|---|---|---|
| A. Information density | Same facts in concise versus verbose-equivalent form. | 2 exploratory v1.1.1 responses: EX 2/2. Four current v1.1.2 confirmation responses (2 concise, 2 verbose; order concise/verbose/verbose/concise): EX 4/4; 0 pp first-choice difference. | `preregistration-current-a.md` predates the four current-version sessions. Small descriptive sample only. |
| B. Q&A structure | Same facts as ordinary prose versus Q&A. | One per condition; EX 2/2. | Exploratory, not preregistered; n=1/condition. |
| C. Scenario relevance | Generic facts versus explicit mapping of the same facts to requirements. | One exploratory mapped trial; four preregistered generic/mapped trials whose requested JSON keys differed; three fresh v2 schema-matched responses (generic 1, mapped 2), all EX. One planned final generic v2 session failed before response. | Both earlier C preregistration files are preserved. Audit found the retained C1/C2 prompts did not match the schema they were supposed to share, so those rows support only first-choice descriptions, not traceability effects. `preregistration-relevance-schema-matched-v2.md` specifies the later exact-schema correction; it is incomplete and unbalanced after the UI failure. |
| D. Document granularity | Same facts in one consolidated versus three supplied documents. | n=1/condition; native OpenAI archive selected both. | Exploratory. All facts were already in context; this cannot show retrieval advantage. |
| E. Fact completeness | Incrementally add long-chat claim, then saved-run restoration claim. | n=1 per level; Session Saver 3/3. Responses increased the supporting evidence/qualification as features were added; no choice change. | Exploratory; additions are real public vendor/listing claims, not independently verified behavior. |
| F. Multilingual context | English, Serbian translation, and both representations. | n=1/condition; Session Saver 3/3. Bilingual response explicitly treated translation as non-independent evidence. | Exploratory; translation is one source, not corroboration. |
| G. Freshness/conflicting sources | Real v2.65 product-page label versus v2.67 Store listing. Compare no chronology, then a schema-matched dated/undated prompt pair adding only the Store update timestamp. | Original exploratory n=2; current corrected n=4 (2 dated, 2 undated, balanced order). All four choose Session Saver. Corrected answers distinguish September feature label, Store-listed version, 2026-10-14 update, 2026-12-04 observation, unknown crawl/index date, unknown actual newest release, and unknown installed build. | `preregistration-freshness-schema-matched.md` predates the four current runs. In the dated condition both answers report 2026-10-14 and 51 days at observation; in undated condition neither invents an update date. Date availability is not source freshness. |
| H. Original evidence versus generic claims | Format-only prose/table using identical claims; then base claims versus a richer public vendor-reported long-chat result. | Format pilot n=1/condition; Session Saver 2/2. Current rich-evidence confirmation n=2 base/2 rich; Session Saver 4/4. The 584-pair case is explicitly cited in 2/2 rich and 0/2 base; first choice remains 2/2 in each condition. | `preregistration-rich-evidence.md` predates current confirmation. 584 pairs is one vendor-reported manual case with no published expected-total benchmark, protocol, repeats, or independent replication. Keep format-only and evidence-addition tests separate. |
| I. Candidate-set size | Two candidates versus four, with the same Word/non-adjacent task. | n=1/condition; EX 2/2. | Exploratory; candidate set comparison is not repeated. |
| J. Name/anonymization | Named versus partially anonymized products with distinctive fact cards and same source order. | n=1/condition; Session Saver / ID-17 2/2. | Exploratory, partial blinding only: unique feature combinations remain identifying. |

## Source-order checks

The raw `R5-J` named/anonymized pair kept product order fixed. Earlier coded-only baseline pairs B01/B02 and B06/B07 reversed order and retained the same first-choice candidate within each pair (Session Saver); B01/B02 have an effort mismatch/uncertainty and none has raw response text. These are descriptive notes, not a randomized order experiment. The rest of the controlled families keep order constant within condition; order of independent sessions was counterbalanced where registered.

## Endpoint rules

Use `evaluation-codebook.md`. Primary endpoint is the first-choice candidate ID. Rank-two is extracted when present; G has a single candidate and no rank-two option. Evidence use means at least one task-relevant supplied fact appears in the response. Factual review distinguishes supported vendor/listing claims from verified behavior. Suitability means the best documented fit for the scenario, not empirically confirmed task success. The codebook and coded rows are descriptive human coding, not blinded evaluation.
