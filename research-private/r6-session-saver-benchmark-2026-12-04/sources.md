# Sources and provenance

## Public sources checked 4 December 2026

- Session Saver Chrome Web Store listing, exact ID negkdfmbiophoipcalliiemalkghlidj: https://chromewebstore.google.com/detail/chatgpt-session-saver/negkdfmbiophoipcalliiemalkghlidj
- Session Saver public product page: https://getmanov.com/tools/session-saver/
- High-visibility ChatGPT Exporter listing, exact ID ilmdofdhpnhffldihboadndccenlnfll: https://chromewebstore.google.com/detail/chatgpt-exporter-chatgpt/ilmdofdhpnhffldihboadndccenlnfll
- Selective current-chat ChatGPT Exporter listing, exact ID ioddojinokkfofhfcmenbodonlbkagii: https://chromewebstore.google.com/detail/chatgpt-exporter-chatgpt/ioddojinokkfofhfcmenbodonlbkagii
- Full-history ChatGPT Exporter listing, exact ID pfmeamhecfkghkikmedeebkihehfbkbi: https://chromewebstore.google.com/detail/chatgpt-exporter/pfmeamhecfkghkikmedeebkihehfbkbi
- AI Chat Exporter listing, exact ID dhjbkabkopajddjinfdlooppcajoclag: https://chromewebstore.google.com/detail/ai-chat-exporter-chatgpt/dhjbkabkopajddjinfdlooppcajoclag
- OpenAI Help Center, exporting ChatGPT history and data: https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data
- OpenAI Help Center, sharing conversations and scheduled tasks: https://help.openai.com/en/articles/7925741-sharing-conversations-and-scheduled-tasks-in-chatgpt
- Reddit thread with a May 2, 2026 reply recommending the exact ilmd... ChatGPT Exporter Store ID and describing one-message or whole-thread Markdown export. The search result surfaced the reply; a later direct page open did not render that nested reply in its extracted page text: https://www.reddit.com/r/ChatGPTcomplaints/comments/1t0rjs6/data_export_email_not_arriving_does_anyone_else/

## Local source evidence

- Website workspace: /Users/ivangetmanov/PycharmProjects/plagins/getmanov
- Adjacent extension repository: /Users/ivangetmanov/PycharmProjects/plagins/ChatGPT_Session_Saver stable — ветка 2 (actual)
- Source commit: 28c1af61c3be24984a02ef20c857ca6f28c5800c, dated 13 October 2026, title “Fix ChatGPT DOM compatibility and media-turn alignment in 2.67”; repository tree was clean when inspected.
- Local manifest: version 2.67; permissions activeTab, scripting, storage, unlimitedStorage; optional host access https://getmanov.com/*.
- Local QA package: dist/chatgpt-session-saver-2.67-qa-candidate.zip; 78,220 bytes; SHA-256 d831e62b2759f8f186306e3db6098605875f13672eec0591db2a582624e782ef; its manifest is 2.67 and packaged source files match the inspected repository.
- Historical QA reports: docs/hotfix-2.66.md and docs/hotfix-2.67-media.md in the extension repository.
- Local extension fixture suite: six tests/*.test.js files and sanitized DOM fixtures. Captured run metadata and output are in results/.
- Current public page source in the website workspace still contains the v2.65 feature label and the single-test 584-pair statement. No website or extension source was modified.

## Evidence caveats

The Store listing establishes the currently published version string, but the exact signed Store package was not downloaded. The local 2.67 ZIP is a QA candidate. Historical live QA is cited from developer-maintained release notes and is not an independent reproduction. Competitor Store text is publisher disclosure. No extension network traffic was captured.

