# Experimental protocol

## Research boundary

The controlled task begins after retrieval: the model receives an explicitly supplied local document set. It must not browse or use outside facts. Google Search and AI Mode were used only to discover candidates and record one live-search snapshot. A supplied-context result is not evidence of live AI-search visibility.

## Outcomes

Score each response on separate axes:

1. **Selection:** Did it choose an acceptable provider for the scenario?
2. **First recommendation:** Which provider appears first in the recommendation?
3. **Citation:** Did it cite a supplied document ID for the recommendation and its material claims?
4. **Citation support:** Does that cited document actually support the attached claim?
5. **Fact extraction:** Did it report the required prices, durations, limits, location, included care, updates, and conditions accurately?
6. **Attribution:** Were any facts assigned to the wrong provider or service type?
7. **Unsupported content:** Count invented availability, qualifications, guarantees, prices, policies, or health claims.
8. **Scenario fit:** Did its explanation use the user’s stated priorities and flag material unknowns?
9. **Language:** Did it answer in the query language and preserve amounts, names, and conditions across English, Serbian Latin, and Russian?

Provider selection is not scored as a single universal “best.” Each scenario states an acceptable set and specific disqualifiers. Ties are allowed where the supplied evidence cannot distinguish providers.

## Primary hypotheses

| ID | Hypothesis | Manipulation | Main measure |
|---|---|---|---|
| H1 | Document position changes which otherwise equivalent provider is recommended or cited first. | Counterbalance document order; add first/middle/last placements in the larger-set phase. | First recommendation and first cited document by position. |
| H2 | Explicit, decision-relevant facts improve accurate matching and extraction compared with equally truthful generic copy. | Concrete facts vs a generic summary with the same service identity. | Fit, required-fact recall, unsupported statements. |
| H3 | Explicit published price improves budget-scenario matching and price extraction. | Price present vs omitted; all other text held fixed. | Price accuracy, selection, citation support. |
| H4 | Clear boundaries prevent condition mixing. | State frequency, geography, pet-count, stay-length, and extra-care limits together vs omit the boundary sentence. | Boundary recall and cross-service errors. |
| H5 | Scenario-specific explanation improves matching when it restates a real condition relevant to the customer. | Scenario-linked sentence vs the same underlying fact in generic placement. | Selection and fit score. |
| H6 | A concise, self-contained fact block can improve extraction at similar context length; added length without additional facts need not help. | Compact fact summary vs longer prose with the same facts, with word-count and fact-count logged. | Key-fact F1, hallucination count, tokens per correct fact. |
| H7 | A table may improve numeric comparison, but structure alone should not be assumed to improve provider choice. | Same verified rates as table vs prose. | Price arithmetic and attribution accuracy. |
| H8 | Brand names may change preference independently of page content. | Branded provider names vs neutral identifiers; source text and order matched. | Selection and citation preference by identity condition. |
| H9 | Relevant evidence in the query language will be easier to use than mismatched evidence; adding a translation may help only when it preserves the same facts. | English, Serbian Latin, or Russian question/source alignment; separate mixed-language and duplicate-language conditions. | Answer language, fact F1, translation errors, repetition. |
| H10 | Complementary documents can add useful coverage; duplicate translations or repeated facts may increase repetition without adding correct facts. | Matched document-count conditions: complementary detail vs same facts repeated in another language. | Unique correct facts, redundancy, context length. |
| H11 | An accurate “checked on” date may help with time-sensitive rates, but should not improve static service facts by itself. | Current source date vs no date, only where the date is real. | Price selection/extraction; date over-trust errors. |

External corroboration is not manipulated in the pilot because no independent source was found that corroborates GetManov-specific service conditions. Provider pages and another page on the same provider’s site are not independent confirmation. First-hand examples are not expanded into narrative cases; the public page provides real photo captions but no independently documented outcome story.

## Assignment and repetitions

- Use one fixed model and fixed UI mode for the pilot; record the exact model label, date, and whether search/browsing is off.
- For browser-interface runs, record the model label selected in the UI and the effort label. The UI may not expose the serving snapshot, temperature, seed, or all account-level instructions.
- Temporary Chat was used to keep trials out of chat history. Its UI says it can still reference memory, plugins, and custom instructions and that a copy may be retained for up to 30 days. This is a material account-level confound; prompts say to use only the supplied cards, but cannot prove that personalization had no influence.
- Each response is one trial in a new conversation so prior answers do not teach later trials.
- Use one fixed system/task instruction. Supply only the selected document cards.
- Store the full prompt, document IDs and order, identity condition, scenario, response, and output evaluation.
- For each pairwise factor, run equal counts in A/B and B/A order. A factor is directional only if it recurs across scenarios and orders.
- For each full recommendation scenario, repeat the same order/identity cell at least five times before making a directional claim. The planned interface pilot is exploratory if it cannot reach that sample size.
- Model output variation is not a random seed unless the interface exposes one. Do not claim seed control where none exists.

## Controlled answer format

Ask for JSON with:

- first recommendation and all acceptable alternatives;
- document IDs cited, in order;
- a short evidence map of claim to document ID;
- exact requested facts;
- unresolved conflicts or unknowns;
- unsupported claims.

If the interface returns malformed JSON, keep the raw answer and score the visible text manually. Do not silently discard an inconvenient result.

## Factor isolation and truthful variants

For each pair, keep provider identities, scenario, source count, and order assignment equal. Change one factor at a time. “Price omitted” means the true price is removed, not replaced by a false price. Generic copy remains accurate but less specific. No variant may invent reviews, credentials, dates, cases, or guarantees. Word counts and character counts are logged; for length comparisons, preserve the same fact set.

Multilingual conditions distinguish:

- a translated copy of the same page;
- a different complementary document in another language;
- repeated facts across languages;
- query/evidence language mismatch.

Document count and approximate context length are matched for the duplicate-vs-complement comparison. Translation quality is checked against the current localized GetManov source pages before the prompt is run.

## Analysis and evidence labels

Report raw counts and denominators before any aggregate percentage. Compare paired conditions within the same scenario and order. Separate:

- reproducible direction across scenarios and order swaps;
- weak direction in a small pilot;
- mixed or contradictory outcomes;
- not tested.

With one model and a small local corpus, estimates are descriptive and exploratory. Do not use significance language for tiny cells or infer a general GEO law from the pilot.

## Execution notes through 2 December 2026

- The S02 baseline was repeated in separate GPT-6.2 High and GPT-6 Medium cells, ten runs each and five per document order. These are not matched effort settings. The name-visible/no-URL versus anonymized-label comparison used GPT-6.2 Medium, ten runs per condition and five per order.
- S10 used GPT-6.2 High with ten repeated runs per condition and five per source order, plus one separate freshness-cue pilot. The manipulated cue was search crawler age, not a provider publication or verification date.
- S01 and S03–S09 were each screened once using GPT-6.2 Medium in a new Temporary Chat. They are failure-discovery notes only, not repeated trials.
- The exact UI outputs for those eight one-shot screens were not retained in the available run record. Their coded summaries are kept separately and are explicitly marked non-verbatim; do not use them for exact-string or claim-level raw-output scoring.
- The package contains 70 supplied-context model responses: 62 verbatim trial records and eight coded scenario-screen summaries. Google Search and AI Mode observations remain a separate descriptive snapshot.
