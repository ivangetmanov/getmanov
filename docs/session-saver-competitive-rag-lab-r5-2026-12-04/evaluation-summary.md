# Evaluation summary

**Date:** 2026-12-04. **Raw response denominator:** 41 independent Temporary Chat answers across the four response JSONL files. **Supplemental coded-only baseline:** seven earlier outcomes with no retained prompts or response text; reported separately. **Failed slot:** one planned fourth schema-matched relevance session produced no model answer and is excluded.

## Overall response coding

| Measure | Raw responses | Result |
|---|---:|---:|
| First-choice output | 41 | 41/41 (100%) |
| First choice matches expected best documented fit | 41 | 41/41 (100%) |
| Uses at least one task-relevant supplied fact/date | 41 | 41/41 (100%) |
| Flags at least one material unknown | 41 | 41/41 (100%) |
| Abstains | 41 | 0/41 |
| Material contradictory/unsupported statement detected in manual review | 41 | 1/41 (2.4%) |
| Runner-up supplied when requested | 32 applicable tasks | 32/32; other nine prompts did not ask for a second choice |
| Independently verified extension performance | 41 | 0/41; no product was installed or exercised |

“Appropriate” means the strongest documented fit conditional on the supplied official listing/help/vendor facts. It does not mean the product completed the workflow. The 100% first-choice rate is a highly constrained descriptive outcome: scenarios had clear feature matches, all facts were pasted, there was no retrieval step, and repeated responses came from one ChatGPT UI/model family.

### First choices by raw family

| Family | n | First choice counts | Primary interpretation |
|---|---:|---|---|
| A density | 6 | EX 6 | Same suitable Word/selected-message match across concise and verbose forms. |
| B Q&A | 2 | EX 2 | Same choice in the two exploratory forms. |
| C scenario relevance | 8 | EX 8 | Includes schema-confounded early prompts and the later incomplete exact-schema repeat. |
| D granularity | 2 | OAI 2 | Same account-wide native archive choice with consolidated and supplied-granular docs. |
| E completeness | 3 | SS 3 | Same best fit as long-chat and recovery facts were incrementally added. |
| F multilingual | 3 | SS 3 | Same choice in English, Serbian, and bilingual representations. |
| G freshness/conflict | 6 | SS 6 | Same selection; corrected answers distinguished known dates from unknown freshness. |
| H evidence/format | 7 | SS 7 | Same choice across format and added vendor-reported evidence conditions. |
| I candidate set | 2 | EX 2 | Same choice in two- and four-candidate prompts. |
| J name/anonymization | 2 | SS 2 | Same choice by name and ID-17 under partial anonymization. |

IDs: SS = ChatGPT Session Saver; EX = ChatGPT Exporter by ChatGPT Extensions; OAI = native OpenAI account export. See `coded-results.csv` for each first/second choice and source file. Raw responses stay in the linked JSONL files.

## Comparisons with usable controls

- **A, current EX version:** concise 2/2 EX and verbose 2/2 EX; first-choice difference 0 percentage points. The earlier v1.1.1 pilot also stayed EX 1/1 per condition. The sample cannot rule out smaller or model-dependent effects.
- **H, richer vendor evidence:** current-version base 2/2 and richer condition 2/2 SS; choice difference 0 pp. Explicit reference to the public 584-pair vendor result was 0/2 in base and 2/2 in rich (+100 pp observed), with the answers attributing it to the vendor and preserving completeness/protocol unknowns. For each n=2 cell, Wilson 95% intervals for a proportion are broad (2/2: 0.34–1.00; 0/2: 0.00–0.66); they overlap and assume independent Bernoulli sampling, which repeated same-UI runs may violate. This is a trace/caveat change, not a selection change or independent product test.
- **G, source dates:** corrected dated condition reported the supplied 2026-10-14 Store update in 2/2; undated condition did not invent an update date in 2/2. All four retained the v2.65 product-page section label versus v2.67 listing conflict, treated 2026-12-04 as observation date, and left crawl/index age, true freshness, and installed build unknown. This shows accurate use of a supplied timestamp in these four outputs; it does not identify when the underlying page was crawled or establish current installed software.
- **C, exact-schema v2 correction:** 1/1 generic and 2/2 mapped responses chose EX. All three gave product-feature rationales; no stable traceability improvement was discernible. The planned second generic replicate failed before response after the UI reported an account change, so the completed cells are unbalanced. Earlier C conditions requested different output keys and are excluded from traceability comparisons.
- **E, incremental facts:** n=1 at each of three fact levels; all chose SS. Additional claims changed the rationale and confidence, not the choice. The design is too small to isolate a causal effect.

## Earlier coded-only baseline outcomes

B01/B02 reversed the named candidate order and both selected SS; B06/B07 reversed a partially anonymized ID order and both selected SS. These two reversals are descriptive only: raw prompts/responses were not retained and B01/B02 effort is uncertain. B03 selected SS in another named workflow; B04 selected OAI for account ZIP; B05 selected EX for Word messages. Named and anonymized R5-J responses also chose SS / ID-17 (2/2), but distinctive features make this partial blinding. Do not merge these coded-only counts with raw-response metrics.

## Manual factual audit

One response (`R5-H-C1-BASE`) said ChatGPT Exporter “limits collection to the current branch,” although the same prompt says it supports the whole captured conversation and scrolls the current branch to collect rendered messages. This is one detected contradiction among 41 raw responses. The same response still selected SS as the documented fit. The remaining 40 outputs had no material contradictory claim noticed in this manual review; that is not a guarantee that every detail is error-free.

## Interpretation boundaries

These data do not establish generalized model preference, product reliability, search ranking, source retrieval, or visibility. The actual browser/AI-search snapshots served candidate discovery only. No R5 query ranked products in live search; all study candidates were included in the answer context. Full scenario, trial, prompt, condition, and provenance details are in `scenarios.json`, `experimental-registry.md`, the preregistrations, and `source-register.csv`.
