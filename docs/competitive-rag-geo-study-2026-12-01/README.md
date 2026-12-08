# Competitive RAG and GEO study

Private research package for getmanov.com pet sitting. Prepared 1–2 December 2026. Nothing here is production content, and no service rule, price, or customer-facing page was changed.

## Scope

This study separates two questions:

1. What Google Search and Google AI Mode surface from the live web.
2. How a model uses a fixed, supplied set of local provider documents after retrieval has already happened.

Only the second question is used for controlled RAG comparisons. The live search snapshot is discovery evidence and is not counted as a supplied-context trial.

## Package contents

- [sources-and-evidence.md](./sources-and-evidence.md): primary-paper methods, live-search snapshot, collection limits, and verified provider-page notes.
- [provider-documents.jsonl](./provider-documents.jsonl): concise, attributed, paraphrased source cards for controlled prompts.
- [scenarios.json](./scenarios.json): customer scenarios, decision facts, and acceptable answer rules.
- [localized-trial-cards.jsonl](./localized-trial-cards.jsonl): short Serbian and Russian paraphrase cards for a cross-language conflict trial.
- [candidate-matrix.md](./candidate-matrix.md): A–S research candidates and additional variables, with test status.
- [prompt-templates.md](./prompt-templates.md): exact reusable UI prompt template and card insertion rule.
- [protocol.md](./protocol.md): hypotheses, variables, randomization, scoring, and interpretation rules.
- [results-and-recommendations.md](./results-and-recommendations.md): sample sizes, results, evidence limits, and private content proposals.
- [trial-results.jsonl](./trial-results.jsonl): initial exploratory model run.
- [s02-replication-results.jsonl](./s02-replication-results.jsonl): 10 counterbalanced S02 repetitions with raw outputs.
- [s10-replication-results.jsonl](./s10-replication-results.jsonl): 10 bilingual price-conflict repetitions with freshness cues and 10 matched runs with those cues omitted.
- [s02-gpt6-replication-results.jsonl](./s02-gpt6-replication-results.jsonl): 10 S02 replications with the second available model at Medium effort.
- [s02-identity-results.jsonl](./s02-identity-results.jsonl): matched named/no-URL and anonymized provider-label trials, 10 per condition.
- [scenario-screen-coded-results.jsonl](./scenario-screen-coded-results.jsonl): eight S01/S03–S09 one-shot screen results, coded and explicitly not verbatim.

The package contains 62 verbatim supplied-context model outputs and eight coded screening summaries. The live Google Search and AI Mode snapshot is reported separately and is not part of the controlled-trial totals.

## Handling

Competitor notes are private internal research. They are short factual summaries with source links, not republished competitor copy. Search-result claims and dynamic marketplace counts are not treated as verified provider facts. Prices and conditions are dated snapshots; customers should confirm current terms with the provider.
