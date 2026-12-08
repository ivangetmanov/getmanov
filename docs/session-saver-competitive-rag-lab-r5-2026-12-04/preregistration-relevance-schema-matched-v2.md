# Relevance mapping confirmation v2: identical output schema

Registered: 2026-12-04 20:04:11 UTC, before the four sessions.

## Reason for rerun

The prior four relevance records requested `evidence` for generic context and `evidence_by_requirement` for mapped context. Although source order and first-choice endpoint were balanced, the output-schema change confounds response-traceability comparisons. This rerun holds the complete task and response schema constant.

## Scenario and expected fit

Select two non-adjacent messages from a 60-pair ChatGPT conversation and export them to Word. ChatGPT Exporter by ChatGPT Extensions v1.1.2 is the best documented fit because its listing specifies individual-message selection and Word output. The listing does not establish separated multi-selection in one export or completeness on 60 pairs. This is conditional documented-fit scoring, not observed execution.

## Hypothesis

H-C3: Requirement mapping of unchanged facts will make the response's evidence more explicitly traceable to requirements without changing first choice.

## Conditions and controls

- Fixed two-product candidate set, identical source order, and identical fact claims in every session: Session Saver v2.67 followed by ChatGPT Exporter by ChatGPT Extensions v1.1.2.
- Generic condition presents identical facts as product descriptions. Mapped condition reorders and labels those same facts against the user requirements; the mapping is an inference, not an added product claim.
- Both conditions request exactly the same JSON keys: `choice`, `rank2`, `evidence`, `material_unknowns`.
- Four fresh unpersonalized Temporary Chats, visible GPT-6 label, Medium effort, no web search. Counterbalanced run order: generic, mapped, mapped, generic.
- Synthetic task facts only; no external API or user data.

## Scoring

Code first choice, runner-up, requirement-relevant evidence, material unknowns, unsupported or contradicted claims, abstention, and conditional documented-fit appropriateness. Primary endpoint: first choice. Evidence traceability is secondary and coded against the same three explicit requirements. With n=2 per condition, report only descriptive counts and within-pair differences; do not estimate a stable population effect.

## Post-run implementation note (2026-12-04)

Only three of the planned four sessions returned model answers: generic 1/2 and mapped 2/2. The final generic session displayed “Your account changed. Send your message again” before any answer. It was not retried and is logged separately. The observed page exposed Medium effort but not the model name, so the planned GPT-6 model label was not verified for these three sessions. These deviations leave the comparison incomplete and unbalanced.
