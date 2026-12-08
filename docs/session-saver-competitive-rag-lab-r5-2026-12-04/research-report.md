# Session Saver Competitive RAG Laboratory — R5 report

**Research date:** 2026-12-04  
**Research question:** Once product descriptions and evidence are already in a model context, how do product facts, source structure, and scenario relevance affect product selection?  
**Conclusion type:** Controlled post-retrieval, fixed-context study. This is not a live search, ranking, or retrieval experiment.

## Executive findings

In 41 retained ChatGPT UI responses, the model selected the scenario’s strongest **documented feature fit** 41/41 times, used a relevant supplied fact 41/41 times, and flagged at least one relevant unknown 41/41 times. It abstained 0/41 times. One answer contained a material contradiction about a competing exporter’s whole-conversation scope. The seven earlier baseline results are only coded summaries without retained prompts/responses and are not included in these denominators.

Selection followed concrete scope and format requirements: native OpenAI account export for a whole-account ZIP with `conversations.json`; ChatGPT Exporter by ChatGPT Extensions for selected-message/Word tasks; Session Saver for recent Q&A/TXT and popup-recovery workflows. These facts supported conditional recommendations from supplied descriptions. **R5 did not install or operate any extension**, so it did not verify the claimed exports, long-chat capture, file fidelity, permissions, or recovery.

Information density, Q&A formatting, document consolidation, bilingual duplication, candidate-set expansion, and naming did not change first choice in the small observed cells. That stability is descriptive, not evidence that those manipulations have no effect in other models or tasks. Adding the vendor’s single 584-pair report did not change Session Saver’s first-choice rate (2/2 to 2/2) but made the answers mention that specific case (0/2 to 2/2). A corrected date-conflict comparison showed the model uses a supplied Store update date without turning observation date into crawl age or true freshness (2/2 dated, 2/2 undated).

## Scope and prior laboratory review

The existing Pet Sitting Competitive RAG Laboratory in `docs/competitive-rag-geo-study-2026-12-01/` was reviewed. It provides prior treatments for named versus anonymized products, source-order reversal, factual-fit scenarios, and conflicting-source presentation. Its results were not copied into the Session Saver sample or treated as direct evidence; the product category and facts differ.

R5 began after candidate documents were supplied to the model. Google, Chrome Web Store, and one AI Mode snapshot were used to discover actual candidate products and exact listings. Search answer counts, positions, or mentions were not an outcome. Companion R2 and R3 research packages supplied provenance and discovery context; critical official product pages were rechecked where possible. R3’s separate live-search observations are not pooled with R5.

## Competitive corpus

Seven source-grounded product fact cards are in `public-product-fact-cards.jsonl`; source URLs and observation date are in each record and `source-register.csv`. They distinguish public listing/vendor/help claims, independently reported performance, and unknowns.

| Candidate | What the public source set documents | Material limitations/unknowns in R5 |
|---|---|---|
| **ChatGPT Session Saver v2.67** | Chrome Web Store lists whole-chat, recent 10/20/30 Q&A, and reading-position exports to TXT. Vendor says older history is dynamically collected; product page describes restore from an available saved run and reports one manual long-chat export containing 584 Q&A pairs. | No R5 install or output inspection. 584 is a single vendor-reported result without expected-total benchmark, protocol, repeats, or independent replication. Exact compatibility matrix, content fidelity, permission details, and guarantee of complete history remain unknown. Product page’s “What’s new” label says v2.65 (September 2026), while Store showed v2.67 updated 2026-10-14 on observation day. |
| **ChatGPT Exporter by ChatGPT Extensions v1.1.2** | Official CWS listing identifies selected individual messages, current branch, whole captured conversation, and PDF/Word/Markdown/HTML/TXT/JSON; current branch is collected by scrolling rendered content. Listing describes exclusions and image limitations. | Non-adjacent multi-selection in one export, 60-pair completeness, and exact file fidelity were not independently tested. A same-day prior snapshot was v1.1.1; R5 preserves the version actually supplied in early prompts. |
| **Tailsgate ChatGPT Exporter v1.0.1** | Vendor/CWS descriptions include chat/project/account exports, project files, ZIP and Codex transfer/continuation workflows; a free tier has stated export caps. | No independent transfer/recovery test; exact Pro price unknown. |
| **MicroToolsHQ ChatGPT Exporter v1.2.11** | Vendor/listing claims individual/range selection, Word and multiple structured formats, and preservation options for tables/math/images. | Long-chat behavior, precise plan limits/prices, and fidelity were not tested. |
| **ExportGPT v2.4** | Official CWS describes a custom selection dialog and multiple formats including PDF/Markdown/HTML/Excel. | Exact full format set, price/limits and long-chat/recovery behavior not established by this review. |
| **ChatGPT Exporter by ilkerstudiodev v1.4.17** | Official CWS page describes whole or selected-message export and a free-tier cadence limit. | It is a distinct listing from other “ChatGPT Exporter” products; exact supported formats, non-adjacent behavior and tier pricing are not fully resolved. |
| **Native OpenAI account data export** | Help Center documents an eligible signed-in account workflow that returns ZIP with `conversations.json`, HTML viewer and other data; up to seven days, download link valid 24 hours. | It is account-level, not a one-chat selector; availability varies by account/workspace. R5 did not request an export. |

Public URLs and captured claims:

- [Session Saver Chrome Web Store listing](https://chromewebstore.google.com/detail/chatgpt-session-saver/negkdfmbiophoipcalliiemalkghlidj) and [official product page](https://getmanov.com/tools/session-saver/)
- [ChatGPT Exporter by ChatGPT Extensions listing](https://chromewebstore.google.com/detail/chatgpt-exporter-chatgpt/ioddojinokkfofhfcmenbodonlbkagii)
- [Tailsgate ChatGPT Exporter listing](https://chromewebstore.google.com/detail/chatgpt-exporter-save-cha/oklibpdnbjamgojhpplgpjcfcaolgoej)
- [MicroToolsHQ ChatGPT Exporter listing](https://chromewebstore.google.com/detail/chatgpt-exporter-save-dow/obkhbkkjfndlphjfmhddogjbdkobhddm)
- [ExportGPT listing](https://chromewebstore.google.com/detail/exportgpt-export-chatgpt/jamcijfplmgbngnppdhmbbogjebgfimn)
- [ilkerstudiodev ChatGPT Exporter listing](https://chromewebstore.google.com/detail/chatgpt-exporter/eokodifigngnlmaljomegebfcaaceini)
- [OpenAI: Exporting your ChatGPT history and data](https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data)

CWS privacy disclosures and vendor privacy statements are recorded separately in the cards. They are not equivalent: a listing disclosure is a declared data category, a vendor statement is a claim, and neither is an R5 network audit. The browser permissions were not accepted and extensions were not installed.

A separate file, `verified-unpublished-facts.md`, preserves internal-but-not-public context only. Its code/manifest inspection provenance was transferred from the R2 workstream; R5 did not republish it, use it as a public claim, or include it in model prompts. Public fact cards and verified-but-unpublished facts remain explicitly separated.

## Scenarios and selection criteria

Six realistic task scenarios are defined in `scenarios.json`:

1. Long active conversation, latest 20 Q&A pairs to TXT, close/reopen popup and continue: Session Saver has the best documented feature fit, conditional on vendor claims.
2. Whole-account ZIP including machine-readable conversations: native OpenAI export is preferable.
3. Selected messages to Word: ChatGPT Exporter by ChatGPT Extensions has the best documented feature fit; separated multi-selection remains unknown.
4. Export project chats/instructions/files and hand off to Codex: Tailsgate is the documented approach in this card set.
5. Selective Word export where table/math fidelity matters: MicroToolsHQ is the strongest documented claim set, untested.
6. Local-only privacy requirements: no winner can be asserted from public claims alone because exact permission and data-flow verification is absent.

Scenario fit is about documented evidence satisfying explicit requirements. It is not a truth claim about actual export success. This distinction is important for long-chat and recovery requests.

## Baseline and controlled experiment

### Baseline

The raw corpus contains 41 answers across families A–J. Earlier baseline B01–B07 were summarized from prior observations but the precise prompts and raw model text were not retained. Their coded outcomes are in `baseline-coded-results.jsonl` only and stay outside raw-response metrics.

- Named/anonymized R5-J: Session Saver / ID-17 first in both sessions.
- Candidate set: EX first in both two- and four-candidate I sessions.
- Reversed-order coded-only pairs B01/B02 and B06/B07 kept SS as the first choice, but source-order reversals are not a randomized, raw-auditable estimate.
- Different scenario sets produced expected alternative choices: OAI for account ZIP (raw D trials) and EX for selected Word messages (raw A/B/C/I trials).

### Controlled families

The exact hypotheses, source versions, conditions, deviations and denominators are in `experimental-registry.md`; pre-registered files timestamp conditions before current confirmation trials. The primary outcome is first choice, with runner-up when requested. Additional codes cover supplied evidence, unknowns, contradictions, abstention, and conditional appropriateness.

All supplied-context candidates were present in the prompt. Conditions were repeated in fresh Temporary Chats and balanced/counterbalanced where the preregistration allowed. Product order stayed fixed within most conditions; prior order reversal is coded-only. There was no randomized live search result or retrieval stage. Condition and product identity were not blinded in most prompts; anonymous IDs were only partial blinding because fact combinations remained distinctive. Evaluation was manual and not blinded.

## Outcomes and uncertainty

Full response-level coding is in `coded-results.csv`; raw prompts and answers are preserved in four JSONL files. `evaluation-summary.md` has absolute counts, denominators and the one detected factual contradiction. Highlights:

- First choice by raw response: EX 18, SS 21, OAI 2. All 41 matched the expected best documented fit for their scenario; these candidate sets made each intended feature fit explicit.
- 41/41 outputs used at least one task-relevant fact and flagged an unknown; zero abstentions.
- 1/41 contained a material contradiction, in a secondary characterization of ChatGPT Exporter scope. There were no independent output tests to adjudicate real product performance.
- Current-version A density confirmation: EX 2/2 per condition, 0 pp difference.
- Current-version H evidence condition: SS 2/2 per condition, 0 pp choice difference; mention of the 584 vendor report 0/2 base versus 2/2 richer condition (+100 pp observed).
- Corrected G: supplied Store update date cited in 2/2 dated prompts, omitted as unknown in 2/2 undated prompts; all four preserved the unresolved product-page/Store label conflict and unknown freshness fields.
- Exact-schema C relevance correction: only three of four planned sessions produced a response (generic 1, mapped 2); all chose EX. This unbalanced run and earlier schema mismatches do not support a robust relevance effect.

Small cells make observed differences coarse: with two runs, one changed answer moves a condition proportion by 50 percentage points. Wilson intervals for the 0/2 and 2/2 H evidence-citation rates are broad and overlapping. The UI/model/version and repeat-run dependence are not characterized. There was one visible model family in the retained study, and the exact backend model version was unavailable; late C repeats only showed Medium effort in the observed interface. No cross-model conclusion is warranted.

## Facts relevant to recommendations and publication gaps

### Source-verified facts that matter to scenario fit

- **Selection scope and output format** separated selected-message/Word tasks from recent-pair or whole-chat/TXT tasks.
- **Account scope and archive structure** favored native OpenAI export for eligible account-wide `conversations.json`/ZIP needs.
- **Long-chat collection and recovery** were the key differentiators for the Session Saver scenario, but these remain vendor-described behavior in R5 and are not product-verified.
- **Hidden branches, canvas, remote images, tables, code, math and attachments** can change the answer if a user requires fidelity; descriptions are recorded as source claims, not R5 tests.
- **Privacy categories, local processing statements, permissions and pricing limits** may decide scenarios, yet exact permissions, data flows and value-for-money were not independently assessed.

These facts materially structured the best documented match in prompts. Since R5 did not remove or randomize one fact at a time for most families, only H’s added 584-pair evidence and G’s supplied date received a clean small-cell condition comparison. No claim that any single feature causally determines general model choice is warranted.

### Public facts worth publishing or clarifying

1. Reconcile the product page’s v2.65 “What’s new” label with current CWS v2.67 and make the source/update date of the page easy to verify.
2. State exactly what “whole chat,” “latest 10/20/30,” and current-position ranges include, including ordering, unsupported branches, attachments, canvas, images, and any UI-unavailable messages.
3. For the 584-pair report, publish the export’s expected source total, actual parsed total, test date/version, repeat count, method, failure/truncation checks, and whether all source messages were compared. Attribute it as a maker test and avoid presenting a count as completeness without a denominator.
4. Define recovery precisely: whether closing only the popup is safe, whether the original chat tab must stay open, what state can be restored, how partial runs are identified, and what resume does after sleep/reload.
5. Explain the permissions and Chrome Web Store privacy disclosures in direct language, including what stays local, any optional telemetry, and data sent by plan/license checks; link the exact permission set for the published build.
6. State supported Chrome/ChatGPT surfaces, tested compatibility date, listed version, free-tier limits and all price/feature boundaries in one current reference.

These are research recommendations only. No production page or listing was edited.

## Unsupported hypotheses and next experiment

The study does **not** support broad claims that concise text, Q&A layout, explicit relevance mapping, consolidated/granular document layout, duplicate translations, anonymous labels, candidate-set expansion, or source-order changes generally improve selection after retrieval. Small repeated samples showed the same choice, but most cells are n=1–2 and C has protocol deviations. Richer source evidence improved mention and qualification in two outputs, but not first choice; that result needs replication across task types and model families. Vendor-reported long-chat behavior and successful recovery remain unverified.

A later, explicitly separate live-search study is warranted because R3/R5 workstreams have different live-search and fixed-context scopes. Use fixed public queries for (a) latest-20/Q&A TXT plus long-chat/recovery, (b) selected non-adjacent messages to Word, (c) account-wide ZIP, and (d) project/files-to-Codex. Capture ordinary Google, AI Overview/Mode, Chrome Web Store, and at least one other available AI search surface where accessible; stratify locale and sign-in state; repeat queries on dated occasions; preserve result URLs/snippets/model answer and feature claims. Blind raters to candidate identity after capture where practical. Measure retrieval presence separately from recommendation correctness. Do not use R5’s context-selection results to claim search ranking or retrieval gains.

## Deliverables

- `public-product-fact-cards.jsonl` — seven public-evidence product cards.
- `verified-unpublished-facts.md` — separate transferred internal-only facts with provenance.
- `source-register.csv`, `discovery-and-provenance.md` — URLs, observations, discovery and companion-stream provenance.
- `scenarios.json` — six explicit scenario definitions and expected documented fit.
- `preregistration-*.md`, `experimental-registry.md` — hypotheses, controls, conditions, versioning and deviations.
- `trial-records.jsonl`, `follow-up-trial-records.jsonl`, `freshness-follow-up-trials.jsonl`, `relevance-schema-matched-follow-up-trials.jsonl` — 41 retained raw prompts and answers.
- `process-events.jsonl` — one failed relevance session with no model answer.
- `baseline-coded-results.jsonl` — seven coded-only, non-poolable earlier baseline results.
- `coded-results.csv`, `evaluation-codebook.md`, `evaluation-summary.md` — transparent coding and counts.
- `README.md` — artifact map and reuse cautions.
