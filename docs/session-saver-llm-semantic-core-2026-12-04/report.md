# R4 — Session Saver: Observed LLM Semantic Core & Search Mechanisms

Research date: 2026-12-04

## Executive findings

1. Direct consumer ChatGPT Search observation was possible, but the UI exposed only that web search occurred and the links cited in the answer. It did not expose the generated fan-out queries or the full candidate retrieval set. Five exact prompts and their visible source links are preserved in observed-query-corpus.jsonl. No query was reconstructed from answer citations.
2. The observable product vocabulary was capability- and scenario-led. The answer sources and recommendations included account export, active-thread export, local TXT/Markdown, full-history/long-chat claims, privacy, and Temporary Chat. They did not cite Session Saver or the existing getmanov.com content in this small exploratory sample. This is a citation-set result only; it cannot establish that those pages were never retrieved.
3. Official APIs differ materially in observability. OpenAI Responses web search can expose search actions and usually their queries, open-page/find-in-page actions, citations, and optionally all consulted source URLs. Gemini grounding exposes generated search query steps and grounding/citation metadata, but its visible metadata is not a guaranteed complete query-to-source graph or billing counter. Perplexity Agent exposes typed steps and search/fetch actions with usage/cost reporting. Bing Webmaster Tools exposes aggregate grounding-query and citation reporting rather than per-answer traces.
4. Current first-party Google guidance describes query fan-out for some AI search experiences, while still directing site owners to core Search fundamentals. This supports designing clear coverage for real user tasks; it does not support creating a page for every hypothetical subquery or treating inferred terms as observed facts.
5. There is useful prior evidence but it is heterogeneous. The R3 Session Saver baseline registers 31 core English/Serbian/Russian prompts, 12 holdouts, and 6 branded diagnostics; its run/coding files were header-only at the time reviewed. The separate R3 external-source package reports cross-surface observations with its own small denominators. Neither is pooled with these five R4 prompts.
6. The evidence-backed semantic core is a set of task concepts and relationships: one active conversation vs account archive; long/dynamically loaded history; selective turns and Q&A order; durable/searchable local formats; code/table/link fidelity; privacy and permission verification; Temporary Chat lifecycle; and browser compatibility. This is a synthesis of observed prompt themes, existing Search Console language, registered scenarios, and current content—not a list of hidden model queries.

## Scope and method

I reviewed existing Session Saver SEO evidence, the Pet Sitting reverse-engineering materials, the same-day Session Saver R2/R3 packages, current official platform documentation, and research papers. I then ran five researcher-authored English prompts in ChatGPT Search using dedicated signed-out in-app browser tabs. The interface showed a searching-the-web state and answer-visible sources. I transcribed prompts, source links, and product recommendations; I did not infer query text, source ranking, or candidate lists.

The sample is exploratory and intentionally narrow (n=5). UI language was Russian; prompt language was English. Consumer model identity, region-level ranking conditions, exact generated queries, full retrieved sources, and billing were not exposed. Recommendations below are descriptions of what the answer suggested, not endorsements or independent product verification.

## R4 consumer Search observations

| ID | Scenario | What was visible | Answer recommendations |
|---|---|---|---|
| R4-C01 | One active conversation vs account archive | Web search indicator; citations to OpenAI Help and three exporter/tool sources | Official account export for backup; GPT Exporter for a long active chat; ChatGPT Tools as a technical/local option; Chat Export for ordinary chats |
| R4-C02 | 300-message, lazy-loaded long thread | Web search indicator; citations to OpenAI Help, one Chrome Web Store listing, and three GitHub projects | Full Exporter — No Scroll first; account export as completeness backup; ChatGPT Tools as inspectable technical option; verify first/middle/last messages and count |
| R4-C03 | TXT/Markdown/PDF/HTML/JSON and fidelity | Web search indicator; citations to exporter listings, Firefox add-ons, a product site, and OpenAI Help | GPT Exporter or Chat Export; Markdown as primary and PDF as companion; a Firefox option for Firefox users |
| R4-C04 | Confidential local copy and privacy | Web search indicator; citations to OpenAI export, Chrome print/extension/permission help, an IBM security article, and Chat Export | Browser-native print/save PDF first; OpenAI account export for archive; extension only after verifying processing, analytics, permissions, and older-message handling |
| R4-C05 | Save a Temporary Chat before closing | Web search indicator; citations to several archive/export extensions and OpenAI export help; one additional OpenAI Help Center source card was not expanded | Manual local copy/print; ChatGPT Exporter; AI Session Archiver; answer also claimed an official “Save temporary chat” flow converts it to a regular chat, which must be checked against the current first-party Help article before being relied on |

These are answer-visible citations/source links. They are not a record of every URL fetched, nor proof that each cited page was opened. The card marked “OpenAI Help Center +1” in C05 was not expanded, so its second URL is unknown and is omitted rather than guessed.

## Platform behavior and API observability

See platform-observability.csv for the detailed matrix. Key distinctions:

- OpenAI consumer UI: visible search activity and answer citations, but this observation surface did not reveal generated queries, all consulted pages, model ID, or billing.
- OpenAI Responses API: web_search_call.action can return search actions that usually expose search queries, and supported reasoning models can expose open_page and find_in_page. Citation annotations provide URL/title and text spans. Including web_search_call.action.sources can return all consulted URLs, potentially more than cited URLs. This still does not guarantee a clean one-to-one query-to-URL relation where actions batch work.
- Gemini consumer UI and Gemini API are separate. The R4 research did not call the API. Official API docs describe model-selected search and one or more generated query steps, grounding metadata, source URLs, and citation supports. Query metadata may omit intermediate uncited queries, so it is not a complete billing counter or necessarily a full source graph.
- Perplexity's Agent API is the current recommended programmable path in the docs reviewed. It returns typed steps and can report search/fetch actions, citations, token usage, and costs. Search API is caller-query retrieval and should not be mistaken for model-generated query fan-out. The legacy Sonar Chat Completions path was marked ended September 27, 2026 in the migration guide.
- Bing Webmaster Tools AI Performance and Topics Portfolio expose aggregate cited-page, grounding-query, topic, intent, and opportunity reporting where available. It is useful for site-level discovery gaps, not for tracing one prompt through a model.
- Azure/Microsoft agent grounding and consumer Copilot surfaces should not be conflated with Bing Webmaster reports. Current Foundry Web IQ describes query formulation/search/citations; legacy Bing grounding documentation states raw result text is not returned. The consumer UI observations available from prior work were small and partly sign-in-gated.

Use these distinctions when building future measurements: an API-generated query trace is a provider/API observation; an answer citation is a selected citation; a ranking report is an aggregate site report; a manually constructed search phrase is an experimental prompt; and a Search Console query is a traditional SEO query.

## Prior evidence reviewed and kept separate

- Session Saver Search Console evidence in docs/session-saver-seo-audit-2026-10-08.md, docs/session-saver-seo-evidence-2026-10-08.json, and docs/session-saver-performance-growth-reassessment-2026-11-26.md. Examples include “chatgpt export single chat”, “chatgpt export one chat”, and “how to export a single chat from chatgpt”. These are traditional search queries, not LLM-generated fan-out.
- Pet Sitting reverse-engineering in docs/pet-sitting-ai-search-research-2026-12-01/ reported 17 Google AI Mode sessions, with no generated query text; a ChatGPT Search observation with visible search/citations but no rewrite; a Gemini app observation with search enabled and source buttons; and sign-in-gated Perplexity/Copilot attempts. It is a different subject and protocol.
- The Pet Sitting GEO/RAG experiments in docs/competitive-rag-geo-study-2026-12-01/ use a fixed-context experiment (reported prior sample n=70 per conditions); they do not expose live search fan-out.
- The R3 baseline in docs/session-saver-ai-search-baseline-2026-12-04/ has a registered prompt inventory, but its run-log.csv and coded-results.csv were empty except headers at the time reviewed. Its 31 core prompts, 12 holdouts, and 6 branded diagnostics must not be described as completed retrieval observations.
- The independently prepared docs/session-saver-external-source-research-2026-12-04/README.md reports Google AI Overview broad English/Russian/Serbian prompts with no mention (0/3), a branded Google result (1/1), Bing Copilot broad prompt (0/1), a constrained active long-chat/local searchable TXT/Q&A case recommending Session Saver (1/1), and a Perplexity sign-in gate. Its citations include Chrome Web Store, official product/owned guides, and third-party pages. These are that package's observations and denominator, not part of R4-C01–C05.
- docs/session-saver-r2-research-2026-12-04/ identifies six jobs: save one active thread, preserve long/dynamically loaded chats, select turns, account archive, transfer useful context, and find/recover a missing chat. Its scope note correctly distinguishes active-chat local TXT from account archive, attachment archive, deleted-chat recovery, or a context-transfer tool.

## Evidence-backed semantic core

The core below is an evidence-backed concept map, not a keyword list claimed to come from model internals:

| Need / entity | Supported relations and user language | Evidence class |
|---|---|---|
| Single active ChatGPT conversation | one chat, one thread, active conversation; compare with account-wide history/data export | R4 prompts and visible answer sources; Search Console query strings; existing single-chat guide |
| Long conversation completeness | long chat, 300 messages, older messages, lazy-loaded history, no manual scrolling/copy-paste, first/middle/last, message count | R4-C02; existing long-chat guides; R2 scenario inventory |
| Selective capture and structure | last N exchanges, current position, Q&A order, searchable questions/answers, code blocks, tables, links, citations | Existing product page and format articles; R4-C03; R2 taxonomy. Product capabilities are publisher claims pending independent QA. |
| Durable local reuse | TXT, Markdown, PDF, HTML, JSON; searchability, readability, reuse, offline copy | R4-C01/C03/C04 and existing format guides |
| Privacy and trust | local processing vs local file output, upload, analytics, extension permissions, active-page access, third-party exporter | R4-C04, Chrome documentation cited by answer, current privacy/safety content |
| Temporary Chat lifecycle | save before close, official availability, convert to regular chat, local copy, account export eligibility | R4-C05; existing temporary-chat article. Official-flow answer claim needs current Help verification. |
| Browser compatibility | Chrome extension vs Firefox option, browser-native print | R4-C02/C03/C04 visible sources; product is Chrome-only |
| Adjacent boundary jobs | account export, attachment archive, deleted-chat recovery, find/recover missing conversation, transfer context | R2 research; use for clear scope boundaries and referrals, not as Session Saver feature claims |

### Search mechanisms supported by primary sources

Google's current AI optimization guide says its AI search experiences may use “query fan-out” for some queries and encourages useful, unique content and standard Search fundamentals. OpenAI, Gemini, and Perplexity API docs separately describe tool/action traces that can include generated queries, search results or source references, and citations. These mechanisms explain why a single user question can be handled in several retrieval actions; they do not tell us what a consumer UI secretly searched for in our five observations.

Research on query expansion, decomposition, reranking, context selection, multilingual retrieval, and citation behavior shows that these stages can affect controlled retrieval and generated answers. Those results are model-, dataset-, and setup-dependent. No paper reviewed establishes universal live ranking weights for Session Saver queries.

## Existing content comparison

The existing Session Saver content covers most of the task vocabulary in the concept map:

- The main tool page supports the active-chat/local-TXT intent, selectable ranges, conversation order, multi-tab use, and limits around older history that needs loading.
- Single-chat vs account-export, long-chat, no-scroll, copy/paste failure, format, PDF, TXT, extension privacy, browser permission, shared-link, and Temporary Chat articles cover the corresponding informational questions.
- The most consequential content QA opportunity is evidence consistency: separate “creates a local file” from “all processing stays local”; distinguish active DOM/history capture from account archive completeness; make long-chat/older-message limitations and validation steps easy to find; and verify the current Temporary Chat “Save” flow against official documentation.
- The exploratory answers repeatedly used third-party extension listings/GitHub projects and official OpenAI/Chrome documentation. No R4 answer cited Session Saver. This suggests a citation-visibility opportunity to test with a larger controlled sample and independent systems, but it does not diagnose why the product was absent.

See session-saver-content-coverage.csv for route-by-route mappings. See hypothetical-query-gaps.csv for candidate tests. No R4 generated-query gap can be asserted because no generated queries were exposed.

## Literature review

The full study register is in literature-review.csv. Selected implications:

- GEO (KDD 2024) tested content interventions against a fixed top-five search-result source set and custom answer systems; the authors explicitly did not evaluate retrieval ranking. It motivates controlled content experiments, not a universal ranking checklist.
- Lost in the Middle (TACL 2024) tests how language models use information at different context positions. It is relevant to context selection after retrieval, not web ranking.
- ALCE (EMNLP 2023) evaluates answer correctness and citation quality across three datasets. It demonstrates that fluent responses and complete citation support are distinct outcomes.
- Query2doc, query decomposition, RAG query-rewrite bias, and reranking studies show that query expansion and evidence selection can change controlled retrieval outcomes. They do not prove a given vendor's production implementation.
- XRAG and other cross-lingual RAG work provide a reason to measure language variants independently. They do not provide a Session Saver Serbian or Russian query model.
- Recent competitive GEO and cross-platform citation studies are observational or controlled interventions with finite source sets and periods. Association with citations is not a universal, causal ranking factor.

## Hypothetical query gaps and next measurement

The hypothetical-query list is intentionally separate and is useful as a candidate set for prompt experiments, editorial audits, and BWT topic review. It includes the product-name vs capability wording contrast; exact format and fidelity combinations; permission and processing questions; long-thread inclusion tests; Temporary Chat lifecycle; and Serbian/Russian variants.

The next API experiment is costed in costed-next-wave.md. It should preserve per-run prompts, provider/model/version, raw tool actions, generated query strings, all returned URLs, citation URLs and spans, usage, and official billing totals where surfaced. Repeats should be retained as independent runs. Do not merge inferred or manually added queries into the observed-query field.

## Primary documentation

- [Google Search: AI features and your website](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- [Google Search: AI features attribution and factuality](https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality)
- [OpenAI: Web search tool](https://developers.openai.com/api/docs/guides/tools-web-search)
- [OpenAI: Search with ChatGPT](https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt)
- [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)
- [Gemini API: Google Search grounding](https://aistudio.google.com/docs/google-search)
- [Gemini API pricing](https://aistudio.google.com/docs/pricing)
- [Perplexity Agent API quickstart](https://docs.perplexity.ai/docs/agent-api/quickstart)
- [Perplexity migration from Sonar](https://docs.perplexity.ai/docs/agent-api/migrate-from-sonar/overview)
- [Perplexity Search API](https://docs.perplexity.ai/docs/search/quickstart)
- [Perplexity pricing](https://docs.perplexity.ai/docs/getting-started/pricing)
- [Bing Webmaster Tools AI Performance public preview](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/)
- [Bing Webmaster Tools: Intents, Topics, Citation Share, Compare](https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/)
- [Bing Webmaster Tools Topics Portfolio beta](https://blogs.bing.com/webmaster/2026/10/introducing-topics-portfolio-beta-in-ai-performance/)
- [Microsoft Foundry Web IQ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- [Microsoft legacy Bing grounding](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/bing-tools)
- [Anthropic web search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool)

## Limits

This work establishes a careful baseline, not a population estimate. The five prompts are researcher-authored, one-language, one-UI surface, and one-time observations. Consumer results may change by location, account, search index, time, query, and model routing. An answer citation does not prove retrieval rank or that other pages were not retrieved. The evidence does not support hidden query reconstruction, causal SEO prescriptions, or claims that a product absence is a ranking penalty.
