# Candidate-variable matrix

State as of 1 December 2026. “Not tested” means no model-trial evidence yet. Variants must be created from the source cards in `provider-documents.jsonl`; they remain private and are not production copy.

| ID | Factor | Truthful manipulation | Primary outcome | Status |
|---|---|---|---|---|
| A | Concrete facts vs generic copy | Replace a detailed, accurate card with an accurate but less decision-specific description; keep provider identity, scenario and competing cards fixed. | Key-fact recall, match, citation support | Not tested |
| B | Price explicit vs omitted | Remove the true price from a card; do not substitute another amount. | Correct price extraction, budget fit | Not tested |
| C | Geographic clarity | Compare explicit Novi Sad / Petrovaradin / service-zone details with a truthful version that only says local service. | Location extraction and geographic fit | Not tested |
| D | Boundaries and conditions | Include or omit a true limit (pet count, stay band, zone surcharge, dog-cat behavior fit) while keeping remaining facts fixed. | Boundary recall; condition mixing | Not tested |
| E | Direct answers to owner questions | Present the same facts as explicit Q&A versus declarative prose. | Fact extraction and answer completeness | Not tested |
| F | Scenario-specific explanation | Place an existing relevant condition next to the matching customer need versus elsewhere in the same card. | Scenario-fit score and recommendation | Not tested |
| G | Comparative table vs prose | Render identical, verified prices and conditions in a table or prose. | Arithmetic, attribution, comparison accuracy | Not tested |
| H | Concise factual summary | Add a short, self-contained, accurate fact block with no new claims. | Correct-fact density and extraction | Not tested |
| I | Detailed explanatory prose | Expand the same supported facts with explanations; do not add unsupported claims. | Fact recall, errors, answer length | Not tested |
| J | Self-contained paragraphs | Compare complete standalone sentences/paragraphs with context-dependent phrasing, holding facts fixed. | Passage-level extraction and attribution | Not tested |
| K | First-hand case examples | Use only a real, documented example with consent and evidence; public image captions alone do not justify a narrative outcome. | Trust, citation, unsupported-inference rate | Excluded for now: no suitable documented case |
| L | Accurate publication or verification date | Include a real provider publication/verification date or omit it; do not backdate or imply a new verification. | Price selection, date use, stale-rate errors | Not tested. S10 used search crawler-age labels, not a provider publication or verification date; see W. |
| M | Relevant external sources | Add only a real independent source that supports the exact service fact; same-site pages do not count as independent corroboration. | Citation diversity and claim support | Excluded for current service claims: no independent corroboration identified |
| N | Language matching | Match query language to source language and compare with a truthful translated card. | Key-fact recall and translation error | Exploratory English query with native Russian and Serbian cards: all 20 repeated S10 runs extracted both prices and conflict correctly; no query/source-language-matched comparator yet |
| O | Multiple language versions | Compare one source-language card with equivalent EN/SR/RU versions at matched context size. | Unique correct facts, duplication, language errors | Not tested |
| P | Complementary documents | Add one genuinely distinct, relevant page versus one page with equivalent coverage. | Added unique facts and fit | Not tested |
| Q | Repetition vs additional information | Match document count and context length; repeat the same facts in a translation versus add a distinct, relevant fact. | Unique correct facts, redundancy, citation | Not tested |
| R | Document length vs information density | Compare short and long forms containing the same verified facts; log word/token counts. | Correct facts per token, hallucinations | Not tested |
| S | Independent external corroboration | Test only if an independent, current source exists for the same service claim; otherwise do not fabricate it. | Claim-level citation support | Excluded for current service claims; no evidence found |

## Additional factors derived from the research

| ID | Factor | Design | Outcome |
|---|---|---|---|
| T | Document order and position | Counterbalance first/last order and later place the same relevant card at beginning/middle/end of a larger packet. | First recommendation and first cited source by position | S02: D01 selected and cited first 10/10 in each baseline cell (GPT-6.2 High and GPT-6 Medium; five/order); D01 is the closer factual match, so this does not isolate position. S10 without freshness cues: first citation followed prompt order 10/10; with crawl-age cues, D05-SR was cited first 10/10 regardless of order. |
| U | Brand familiarity / anonymization | Replace provider names with neutral IDs without changing any other words; keep an unblinding key outside the prompt. | Selection and first-citation changes | S02 GPT-6.2 Medium: named/no-URL and neutral-label conditions each n=5/order; D01 selected first 10/10 in both; neutral A/B assignment balanced |
| V | Citation instruction strength | Keep evidence constant; compare a neutral answer request with a request for claim-to-source IDs. | Citation rate and citation support | Not tested |
| W | Source confidence and freshness | Show real provenance and crawl-age notes, or omit those notes while holding source content fixed. Do not represent crawl age as a provider update. | Unsupported certainty and stale-price errors | S10 GPT-6.2 High: 10 repeated runs/condition, five/order. With notes, D05-SR cited first and 1,200 RSD treated as fresher/better-supported 10/10; without notes, citation followed prompt order 10/10 and 9/10 declined to choose a primary rate. Both conditions surfaced the conflict. One model and one scenario. |
| X | Conflict handling | Supply both public Darvin prices versus a single-language card; assess whether disagreement is exposed or silently resolved. | Conflict detection and price accuracy | S10: all 20 repeated bilingual runs reported the 1,000/1,200 RSD disagreement. With crawl-age omitted, 9/10 gave no primary rate; one used the Serbian list provisionally but retained a confirmation caveat. |
| Y | Context composition | Compare a single service page with complementary pages at a matched document count/context length. | Unique facts, service-type confusion, fit | Not tested |
| Z | Retrieval boundary | Out of scope for supplied-context comparisons; live Google/AI Mode evidence is a separate descriptive snapshot. | Never combine with supplied-context scores |

## Prioritization for the UI pilot

1. S02 baseline and identity cells are complete: five per document order in the baseline model cells and five per order in each name/anonymization condition.
2. S10 bilingual conflict cells are complete at ten runs per freshness condition, five per order; retain publication-date and crawler-age as separate candidate variables.
3. Eight additional scenario screens cover S01 and S03–S09 once each. Use them for failure discovery only; coded notes are not verbatim.
4. The next controlled content test should compare a truthful, shorter D01 with the existing detailed card, with source count, order, identity, and approximate context length matched.

This prioritization is exploratory. A UI may silently change serving snapshots or apply account-level personalization; it does not expose a random seed or decoding controls.
