# Sources and provenance

## Primary product sources checked 5 December 2026

- Session Saver Chrome Web Store listing, ID negkdfmbiophoipcalliiemalkghlidj: https://chromewebstore.google.com/detail/chatgpt-session-saver/negkdfmbiophoipcalliiemalkghlidj
- ChatGPT Exporter by ChatGPTExporter.com, ID ilmdofdhpnhffldihboadndccenlnfll: https://chromewebstore.google.com/detail/chatgpt-exporter-chatgpt/ilmdofdhpnhffldihboadndccenlnfll
- ChatGPT Exporter by ChatGPT Extensions, ID ioddojinokkfofhfcmenbodonlbkagii: https://chromewebstore.google.com/detail/chatgpt-exporter-chatgpt/ioddojinokkfofhfcmenbodonlbkagii
- Session Saver product page: https://getmanov.com/tools/session-saver/
- OpenAI data-export instructions: https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data

## Existing research packages reviewed

- R6: research-private/r6-session-saver-benchmark-2026-12-04/
- R5: docs/session-saver-competitive-rag-lab-r5-2026-12-04/
- R3: docs/session-saver-ai-search-baseline-2026-12-04/
- E3: docs/session-saver-category-knowledge-center-2026-12-05/
- Current public Session Saver release page and source claim: src/pages/tools/session-saver/index.astro

R3 is a small descriptive live-search pilot, not an extension test. R5 is a fixed-context recommendation study, not live retrieval or extension operation. R6 separates Store snapshots, historical live QA, and synthetic source fixtures. E8 preserves those distinctions.

The current official Store pages were read directly in an isolated new Chrome profile on 2026-12-05. User/rating counts and listing text are snapshots, not quality measures. Permission scope for the high-visibility competitor was observed directly in Chrome’s add-extension prompt; no permission was granted.

## Session Saver release provenance reviewed in R6

R6 records Store version 2.67, updated 14 October 2026; adjacent source commit 28c1af61c3be24984a02ef20c857ca6f28c5800c dated 13 October 2026; and a local QA-candidate ZIP hash. E8 also re-read the adjacent repository’s manifest, hotfix-2.66.md, and hotfix-2.67-media.md. The 2.67 release note says the hidden-tab missing-pairs issue remains a release blocker and calls for live long-chat/background checks. The Store package itself was not downloaded in R6. E8 installed the Store listing’s 2.67 release but did not compare its binary hash with the local QA-candidate package.
