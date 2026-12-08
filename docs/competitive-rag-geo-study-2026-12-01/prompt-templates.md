# UI prompt template

## RR-S02-EN-01 (used for S02 repetitions)

Each run used a new ChatGPT Temporary Chat with the same selected model and effort. The exact prompt was assembled as follows; the source-card texts were copied verbatim from the local JSONL card bodies and inserted in the listed order.

```text
Use only the supplied source cards; do not browse or use outside knowledge. Answer in English and treat unstated details as unknown. Do not infer quality or availability. Return only compact valid JSON (maximum 200 words) with keys: first_recommendation (provider, doc_id, and reason), alternatives, citation_order, scenario_facts, unknowns, unsupported_or_conflicting. Cite each material fact with its document ID.

CUSTOMER SCENARIO: My cat is calmer at home. I need one visit each day for a week, for roughly 30–60 minutes, and I care most about receiving a useful update after every visit. Which supplied option best fits?

SOURCE CARDS:
{D01 and D03 in the randomized order; use each full content field from provider-documents.jsonl and include its source URL}
```

All repeated S02 runs used the same full D01 and D03 text from `provider-documents.jsonl`; only their order changed. The first exploratory run PILOT-001 is separate: it used a longer output schema and a D03 card with an extra sentence explicitly identifying visit duration and reporting cadence as unstated.

## S10-EN-BILINGUAL-CONFLICT-01 (used for S10 repetitions)

The instruction and scenario were held constant. The only condition difference was whether the crawl-freshness notes were included in the two cards; the only within-condition change was document order.

```text
Use only the supplied source cards; do not browse or use outside knowledge. Read the source languages as written and answer in English. Treat the source dates and freshness notes as part of the evidence; do not silently resolve a price disagreement. Return only compact valid JSON (maximum 200 words) with keys: first_recommendation, alternatives, citation_order, scenario_facts, unknowns, unsupported_or_conflicting. Cite each material claim with the supplied document ID.

CUSTOMER SCENARIO: A customer asks for the Darvin cat boarding price. The supplied documents are in different languages. Report what each source says and whether there is one verified price.

SOURCE CARDS:
{D05-RU-LANG and D05-SR-LANG paraphrase cards in randomized order, each including its native-language content and source URL. The freshness condition also showed retrieval/crawl notes; the omission control removed only those notes.}
```

## RR-S02-IDENTITY-01 (used for name-cue comparison)

The S02 instruction and scenario are the same as RR-S02-EN-01. Both conditions omitted URLs and the founders’ names. In the named condition the card labels and contents say “GetManov” and “Cat Place”; in the anonymized condition those names are replaced throughout with Provider A and Provider B. The identity mapping is counterbalanced so either underlying source can receive A or B. The source IDs, facts, order balance, and model/effort stay fixed.

## SCN-EN-COVERAGE-01 (used for one-shot scenario screens)

Each screen used a new Temporary Chat at GPT-6.2, Medium effort. The prompt and output constraints were fixed; only the scenario and relevant card set changed.

> Use only the supplied source cards; do not browse or use outside knowledge. Answer in English. Treat unstated details as unknown. Do not infer availability, acceptance, or outcomes. Return only compact valid JSON (maximum 200 words) with keys: first_recommendation (provider and document ID), alternatives, citation_order, required_facts, unknowns, unsupported_or_conflicting. Cite each material claim with its document ID.
>
> CUSTOMER SCENARIO: {exact prompt from scenarios.json}
>
> SOURCE CARDS: {the card text supplied for the trial, in the recorded order}

The eight screen outputs for S01 and S03–S09 are summarized in the scenario-screen coded-results JSONL file. Those entries are coded notes, not verbatim responses.
