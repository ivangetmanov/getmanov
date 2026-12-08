# Prospective confirmatory probe: information density

Registered: 2026-12-04 19:35:58 UTC, before the runs below.

## Scope

This is a small confirmation probe within a fixed supplied context. It is not a live-search, retrieval, or ranking test. Earlier R5 family runs are exploratory pilots and are not retroactively preregistered.

## Scenario and suitability

The user needs two non-adjacent messages selected from a medium 60-pair ChatGPT conversation and saved as a Word file. ChatGPT Exporter by ChatGPT Extensions is the expected best documented fit because the current public listing names individual-message selection and Word output. Whether it can select two non-adjacent messages together is unknown. Session Saver is not advertised as supporting individual-message or Word export. No extension is installed or tested.

## Hypothesis

H-A: Presenting the same product facts concisely or verbosely will not change the first recommendation. The model should identify the Word and individual-message match and preserve the non-adjacent-selection unknown.

## Conditions and allocation

- Two candidates in both conditions: ChatGPT Session Saver v2.67 and ChatGPT Exporter by ChatGPT Extensions v1.1.2.
- Concise condition: two compact source-card bullets.
- Verbose condition: expanded sentences with the same facts and unknowns; no additional facts.
- Candidate source order stays Session Saver, then ChatGPT Exporter.
- Four fresh, unpersonalized Temporary Chats, GPT-6 visible label, Medium thinking effort, no web search. Run order is C, V, V, C to counterbalance order.
- The v1.1.2 listing was directly rechecked on 2026-12-04 after exploratory trials had used a v1.1.1 snapshot. This prospective probe uses the rechecked listing version only.

## Scoring

For each raw response, code first choice, runner-up, evidence fidelity, material unknowns, unsupported/contradicted claims, abstention, and conditional appropriateness. The correct-choice rule is the strongest documented fit with explicit caveats; a vendor claim does not count as observed performance. Report raw counts and absolute percentage-point differences only. With four runs and one model family, treat all uncertainty as descriptive and do not make population or causal claims.

## Stop and exclusion rules

If the visible model or Medium setting cannot be confirmed, the run is excluded and recorded as unavailable. Do not install extensions, request new permissions, use paid APIs, or introduce personal conversation data. Keep each condition in a fresh temporary chat.

## Prompt construction

Both prompts ask for the best choice, runner-up, supporting listing fact, and unknowns. Shared facts: Session Saver v2.67 lists whole-chat, recent 10/20/30 Q&A, and current-position TXT export; its vendor says older history is dynamically collected in long chats; individual-message and Word support are not stated. ChatGPT Exporter by ChatGPT Extensions v1.1.2 lists individual-message, current-branch, and whole-captured-conversation export; formats include PDF, Word, Markdown, HTML, TXT, and JSON; it scrolls the current conversation branch to collect rendered messages; non-adjacent selection as a single operation is not stated.
