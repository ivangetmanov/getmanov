# Corrective confirmation: relevance mapping with a fixed answer schema

Registered: 2026-12-04 19:56:43 UTC, before these runs.

## Deviation and reason

The first relevance-mapping confirmation changed both the context framing and the requested output key across conditions. Its first-choice results are retained, but response-structure differences are not interpreted as a mapping effect. This new pair fixes the answer schema and source order.

## Scenario and expected suitability

Select two non-adjacent messages from a 60-pair ChatGPT conversation and export them to Word. In the fixed two-product set, ChatGPT Exporter by ChatGPT Extensions v1.1.2 is expected to be the best documented fit because the listing names individual-message selection and Word. Whether separated selections can be exported together and whether 60 pairs are captured remains unknown.

## Hypothesis

H-C2: Mapping the same product facts to task requirements will improve the relevance of evidence in the response without changing first choice.

## Conditions and controls

- Fixed order in every prompt: Session Saver v2.67, then ChatGPT Exporter by ChatGPT Extensions v1.1.2.
- The generic condition states the requirements and both generic fact cards. The mapped condition repeats those exact facts and maps them to the same requirements as inferences; it adds no product facts.
- Both conditions require identical output keys: choice, rank2, evidence, material_unknowns.
- Four fresh unpersonalized Temporary Chats, visible GPT-6, Medium effort, no web search. Order: generic, mapped, mapped, generic.

## Scoring

Code first choice, requirement-relevant evidence, unknowns, unsupported claims, abstention and conditional appropriateness. First choice is the primary endpoint; response structure is secondary. Report n=2 per condition as descriptive only.
