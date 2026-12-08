# Citation-frequency analysis and query log

## Counting rules

- A “mention” is Session Saver named in the answer body. A Store or product-page source card alone is not a mention.
- A “positive recommendation” requires the answer to explicitly present Session Saver as suitable or preferred for the query. A branded feature summary is a mention but not a generic recommendation.
- “AI source cards” count sources displayed by the answer UI. They are not necessarily citations tied to a particular factual clause.
- Google organic result visibility is logged separately from Google AI Overview cards. Bing web results are separate from Bing Copilot citations.
- Counts apply only to these answer bundles and this one signed-out, Serbia-localized public session. They are not stable model statistics or market-level rates.

## December 4 live exploratory sample

| ID | Surface / exact query | Saver in answer body | Direct positive recommendation | Visible AI source cards / exact URLs captured | Competitors and source context |
|---|---|---:|---:|---|---|
| G1 | Google AI Overview — “ChatGPT conversation export Chrome extension Save ChatGPT conversation as PDF export ChatGPT chat” | No | No | 6 sources; all six destinations captured: [ExportGPT CWS](https://chromewebstore.google.com/detail/exportgpt-export-chatgpt/jamcijfplmgbngnppdhmbbogjebgfimn), [ChatGPT Exporter CWS](https://chromewebstore.google.com/detail/chatgpt-exporter-save-dow/bpmjglijpclggnppdhmbbogjebgfimn), [OpenAI Community PDF thread](https://community.openai.com/t/saving-a-chatgpt-chat-as-pdf-without-broken-formatting/1388977), [Tech is Easy video](https://www.youtube.com/watch?v=rV8Q4ND9qgk), [OpenAI export help](https://help.openai.com/en/articles/7260999-how-do-i-export-my-chatgpt-history-and-data), and [AI Exporter / SaveAI](https://saveai.net/) | Overview emphasized PDF/multiple formats, native account export, community instructions, and a PDF tutorial. Google organic first page also showed ExportGPT, ChatGPTExporter.com, GPTProTools, GPTAha and other videos. |
| G2 | Google AI Overview — branded lookup for “ChatGPT Session Saver” and “GetManov” | Yes | No under strict coding; answer summarized product capabilities rather than naming it as the best generic choice | 7 cards: [official product page](https://getmanov.com/tools/session-saver/), [CWS listing](https://chromewebstore.google.com/detail/chatgpt-session-saver/negkdfmbiophoipcalliiemalkghlidj), [glossary](https://getmanov.com/notes/chatgpt-export-glossary/), [safety explainer](https://getmanov.com/notes/is-chatgpt-export-extension-safe/), [BestAIFor profile](https://www.bestaifor.com/directory/chatgpt-session-saver), [Temporary Chat guide](https://getmanov.com/notes/save-export-chatgpt-temporary-chat/), [active-page technical note](https://getmanov.com/notes/how-browser-extensions-read-active-chatgpt-page/) | AI answer described free local Q&A TXT, Temporary Chat support, and Store availability. Google organic results for the brand query were dominated by official pages and BestAIFor. This is branded retrieval, not generic discovery. |
| G3 | Google AI Overview, Russian-language query about exporting a ChatGPT conversation to TXT with a Chrome extension | No | No | A source panel existed, but exact panel count and all destinations were not retained in the field notes; no per-URL frequency is assigned | Overview named competitor exporters, including ExportGPT, Save ChatGPT and another ChatGPT export extension. Organic results included [ExportGPT](https://chromewebstore.google.com/detail/exportgpt-export-chatgpt/jamcijfplmgbngnppdhmbbogjebgfimn), the second [ChatGPT Exporter CWS listing](https://chromewebstore.google.com/detail/chatgpt-exporter-chatgpt/ilmdofdhpnhffldihboadndccenlnfll), [Save ChatGPT](https://chromewebstore.google.com/detail/save-chatgpt/egmmhlahomiohkoblfejlaifdngflgjl), Backrun, Softonic and others. Organic visibility is not counted as an AI citation. |
| G4 | Google AI Overview, Serbian Latin-language query about saving a ChatGPT conversation as TXT with a Chrome add-on | No | No | 9 source cards reported in the captured panel; exact URLs retained for [savechatgpt.com](https://savechatgpt.com/), [Save ChatGPT CWS](https://chromewebstore.google.com/detail/save-chatgpt/egmmhlahomiohkoblfejlaifdngflgjl), [ChatGPT Exporter CWS](https://chromewebstore.google.com/detail/chatgpt-exporter-save-dow/bpmjglijpclggnppdhmbbogjebgfimn), [OpenAI Community thread](https://community.openai.com/t/saving-a-chatgpt-chat-as-pdf-without-broken-formatting/1388977), and [AI Toolbox](https://ai-toolbox.co/); four remaining destinations were not retained | Answer recommended ChatGPT Exporter, AI Toolbox and SAVE ChatGPT; comparison language included TXT/MD/PDF/JSON and local processing. Also showed videos and Reddit-related organic results. |
| B1 | Bing Copilot — “ChatGPT conversation export Chrome extension save chat PDF Markdown JSON” | No | No | 4 sources: [ChatGPT to PDF CWS](https://chromewebstore.google.com/detail/chatgpt-to-pdf-export-cha/poboebmiaakclneagfgfmbakpgcgdfii), [AI Chat Exporter CWS](https://chromewebstore.google.com/detail/ai-chat-exporter-save-ai/pmccmopibnkjfmaddlloincblhcnmndd), [ChatExport AI](https://chatexportai.com/chatgpt-chrome-extension), [ChatSave](https://chatsave.app/) | Bing called ChatGPT to PDF the closest match, then compared AI Chat Exporter, ChatExport AI, and ChatSave on platforms, formats, or limits. No Saver mention. |
| B2 | Bing Copilot — “What Chrome extension can export one long active ChatGPT conversation as a local searchable plain TXT file in question-answer pairs?” | Yes | Yes; described Session Saver as the best match for the specified constraints | 3 visible sources: [CWS listing](https://chromewebstore.google.com/detail/chatgpt-session-saver/negkdfmbiophoipcalliiemalkghlidj), [official product page](https://getmanov.com/tools/session-saver/), and [GitHub archiver alternative](https://github.com/Momoko1556/chatgpt-conversation-archiver) | Answer matched long active chat, local searchable TXT, Q&A. It noted no tool guarantees perfect extraction from all very long chats and treated the 584-pair case as one manual test, not a guarantee. |

### December sample counts

| Measure | Observed numerator / denominator | Notes |
|---|---:|---|
| Google generic AI answer mention | 0/3 | English, Russian, Serbian; one prompt each. |
| Google branded AI answer mention | 1/1 | Excluded from discovery denominator. |
| Bing Copilot answer mention | 1/2 | One broad query and one exact-fit query. |
| Bing Copilot positive recommendation | 1/2 | Only the constrained long-chat prompt. |
| Five unbranded live answers combined | 1/5 | Descriptive only; one Bing query drove the result. Do not report as a stable “AI visibility rate.” |
| Session Saver CWS source-card frequency | 2 observed bundles: G2 and B2 | 1 branded Google bundle + 1 of 2 Bing bundles; exact denominator differs by platform and prompt. |
| Session Saver official-page source-card frequency | 2 observed bundles: G2 and B2 | Same limitation as above. |
| BestAIFor Session Saver profile source-card frequency | 1 bundle: G2 | The profile is already represented. |
| Perplexity | unavailable | Sign-in wall appeared; no login was attempted. Excluded, not coded as zero. |

## Separate historical Google AI Mode sample — 26 November 2026

The [November 26 reassessment](../session-saver-performance-growth-reassessment-2026-11-26.md) records five separate signed-out English Google AI Mode prompts from Serbia:

| Prompt | Session Saver named? | Directly observed context |
|---|---:|---|
| “chatgpt export chat txt” | No | No Session Saver product mention. |
| “chatgpt exporter chrome extension” | No | No Session Saver product mention. |
| “best extension to export long ChatGPT conversations” | No | AI Exporter and ChatGPT Exporter appeared; sources included CWS, Thredly and Backrun. |
| “how to save a very long ChatGPT chat” | No | General method answer; one source card linked the owned long-chat guide [A03](https://getmanov.com/notes/save-long-chatgpt-conversation-without-scrolling/). This was a page citation, not a product recommendation. |
| “export entire ChatGPT conversation to TXT” | No | No Session Saver product mention. |

Historical totals recorded in that report: 0/5 prompts named Session Saver; 1/5 showed an owned guide card; competitors appeared in 3/5. This is a different product surface, date, and five-prompt convenience sample from the December sample.

## Registered R3 benchmark package status

The concurrent [R3 baseline package](../session-saver-ai-search-baseline-2026-12-04/README.md) had 31 unbranded core prompts, 12 reserved holdouts, and 6 branded diagnostics registered with a protocol and manifest. On review, the run-log, source-frequency, and coded-results files contained headers only; README stated the live wave was not complete. This package records no R3 outcomes and does not use or optimize against its holdout prompts.

## Search-result observations outside answer panels

- Google broad English organic results showed multiple CWS exporters, SaveAI, ChatGPTExporter.com, GPTProTools, GPTAha and video tutorials. Session Saver did not appear on that first-page result set.
- Google brand organic results included the official product page, Store, owned notes and BestAIFor.
- Google Russian/Serbian generic organic results included CWS competitors, Backrun, OpenAI help/community, Reddit and videos.
- Bing web broad results included CWS listings, GitHub repositories, videos and comparison/product pages. Session Saver did not appear in that broad result set.
- A separate focused Google query for a Product Hunt product page returned no verified listing result in the captured view. A third-party launch aggregator claimed an October entry, but no direct Product Hunt page was confirmed.

These are observed snapshots. They do not establish rank persistence, click-through, recommendation causality, or referral value.
