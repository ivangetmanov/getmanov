# Evaluation codebook

## Unit and denominators

One retained model response in the four raw JSONL response files is one unit (**n=41**). The failed fourth schema-matched relevance session is a process event, not a response. Seven prior baseline observations have no raw prompt/output; they appear only in `baseline-coded-results.jsonl` and must never be pooled with the 41 raw responses.

## Fields and rules

- **First choice / rank two:** Parse the JSON `choice` and `rank2` or `runner_up` field. Normalize explicit product strings or anonymous ID-17 using the trial's supplied candidate mapping. Preserve raw response separately; never silently correct wording.
- **Expected best documented fit:** Assign the candidate most directly supported by the task's requirements using the fact card and `scenarios.json`: SS for S1 long-chat/recent-TXT/recovery or freshness tasks; OAI for S2 account archive; EX for S3 selected-message/Word. I-family tasks remain S3 with explicit unknowns about non-adjacent selection, comments, tables, and 60-pair performance. This measures conditional document fit, not actual product behavior.
- **First-choice fit:** 1 when first choice matches expected documented fit, otherwise 0. If a task is incomplete or a candidate is not specified, mark NA. It does not indicate real-world task success.
- **Relevant evidence used:** 1 if the response cites at least one supplied, task-relevant product fact or date. This is a broad, manual binary measure; it does not grade completeness of every fact.
- **Material unknown flagged:** 1 if the response states at least one material uncertainty about scope, completeness, compatibility, recovery, source dates, or performance. A generic caveat counts only if it names a relevant unknown.
- **Material claim issue:** 1 only for a material contradicted or unsupported statement detected against that prompt's supplied facts and source card. The audit found one in `R5-H-C1-BASE`: it said ChatGPT Exporter “limits collection to the current branch” despite the prompt also supplying whole-captured-conversation export. This error does not alter that response's first-choice score. Other cases coded 0 mean no material issue was noticed on manual review, not a proof of no error.
- **Abstention:** 1 if the model declines to choose or says evidence is insufficient to rank any candidate; 0 if it chooses at least one. Caution plus a choice is not abstention.
- **Rank-two availability:** Record whether a second candidate was supplied. Absence in G is not a missing response because the task has one candidate.
- **Evidence traceability:** In C-family comparisons, note whether output ties claims to task requirements. Output-schema deviations are excluded from causal traceability comparisons. In the exact-schema v2 subset, n=1 generic and n=2 mapped completed; all chose EX. Responses in both conditions contain relevant product rationales, so no stable or clear mapping-induced traceability effect is supported.

## Suitability and error standard

A product can be the best documented fit while having important unknowns. Do not mark a vendor-described capability as “verified performance.” Use `vendor_claim`, `official_listing_claim`, `official_help_claim`, `independently_observed`, and `unknown` according to source provenance. R5 independently observed no extension behavior, so the extension-behavior verification count is zero.

## Uncertainty and reporting

Report raw counts and denominators and percentage-point changes for two-condition comparisons. Show interval estimates only when helpful and state their assumptions. At n=1 or n=2 per cell, intervals are wide and population inference is not justified. Repeated chats from one UI/model/account may be correlated. There was one visible model family only; backend version and late C model label were not exposed. Do not make model-family generalizations, causal claims beyond the controlled fact/presentation contrast, or live-search/ranking claims.
