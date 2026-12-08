# Draft materials — not submitted

These are working drafts for a future approved experiment. Nothing here was entered into a website, sent to a person, or published.

## FutureTools submission draft

**Name:** ChatGPT Session Saver  
**Website:** https://getmanov.com/tools/session-saver/  
**Install page:** https://chromewebstore.google.com/detail/chatgpt-session-saver/negkdfmbiophoipcalliiemalkghlidj  
**Category:** Productivity (or closest available AI productivity category)  
**Pricing:** Free  
**Description:**

> ChatGPT Session Saver is a free Chrome extension for saving the available content of an active ChatGPT conversation as searchable question-and-answer text. Save the whole available thread, the last 10, 20, or 30 Q&A pairs, or a range above or below the current reading position. It processes conversation content locally and exports TXT only. It works with ChatGPT in Chrome; it is not an account-wide history exporter or a PDF, Markdown, or JSON exporter. Completeness depends on the content ChatGPT makes available, so check the saved file.

**Maker disclosure, if a field permits:** Built and maintained by Ivan Getmanov.  
**Submission check:** The FutureTools intake page says submissions are reviewed and inclusion is not guaranteed. No fee is shown on the reviewed form; verify before any final submission.

## Product Hunt concept — only after existing-page verification

**Status:** Do not submit until the suspected existing listing is verified and a major update provides a valid reason to relaunch.

**Name:** ChatGPT Session Saver  
**Tagline concept:** Save an active ChatGPT conversation as searchable Q&A text  
**Short description concept:**

> A free Chrome extension for saving the available content of one active ChatGPT conversation as a local TXT file. Choose the full available thread, the latest 10/20/30 Q&A pairs, or a range near your current position. ChatGPT-only and TXT-only; it does not replace the full-account export. Very long conversations can expose only the content available to the page, so check the exported file.

**Maker comment concept:**

> I built ChatGPT Session Saver to make one long active conversation easier to keep and search as plain text. I’m the developer, and this launch is about the specific Q&A TXT workflow. It is not an independent review. I’ll answer questions about the scope, local processing, limits, and release.

**Assets needed:** Current Store icon and screenshots, a short real-feature demo using synthetic chat content, current release notes, exact Store install URL, and a clear maker disclosure. Follow current Product Hunt rules. Do not buy or solicit votes.

## Benchmark brief — proposed, not run

**Working title:** One long ChatGPT conversation, saved as TXT: a versioned export comparison

**Question:** For a single active ChatGPT conversation, how much of a known synthetic transcript does each selected tool export, in what order and format, and what does the user need to do to verify the result?

**Candidate test set:** Session Saver; exact, ID-pinned versions of two or three tools already surfaced in the sampled answers (for example ExportGPT, ChatGPT Exporter listing A, AI Exporter, or ChatGPT to PDF); and OpenAI’s native account export as a distinct full-history baseline. Include only tools actually installed and tested for the report. Do not collapse two extensions that share “ChatGPT Exporter” into one product.

**Proposed protocol:**

1. Create a wholly synthetic conversation with a ground-truth transcript and stable message IDs. Include short and long cases, repeated text, code/tables, and image-only prompts only where the test fixture can verify them.
2. Record the browser, operating system, test date, extension Store ID, publisher, version, relevant permissions/data declarations, settings, and which product claims are publisher claims.
3. Run each exact product/version on the same available conversation. Save its output and score messages present/missing, order, duplication, role pairing, and whether the output is searchable. Repeat runs to identify variability.
4. Measure elapsed time and visible failure/recovery behavior. If privacy is compared, describe exactly how network requests were observed and what was/was not tested. Do not infer “safe” from permissions or one test.
5. Publish the transcript fixture, scoring sheet, product versions, output files where licensing permits, and all failures alongside the summary. Date any correction and retain historical versions.

**Required disclosure:** “This test was prepared by the developer of ChatGPT Session Saver. It is a reproducible, maker-run comparison, not an independent audit or a guarantee that every user conversation will export completely.”

**Do not claim before measurement:** universal long-chat completeness, independent validation, a security certification, superiority across all formats, or the absence of every telemetry event.

## Educational video outline — 90 seconds

**Audience problem:** “I need to keep one long ChatGPT conversation in a readable file, without exporting my whole account.”

- **0:00–0:10 — Set the distinction.** Explain that account-wide history export and saving one active conversation are different jobs.
- **0:10–0:25 — Show the real task.** Use a synthetic ChatGPT conversation and show the selected scope: available full thread, last 10/20/30 Q&A pairs, or a range above/below the current position. Avoid saying “arbitrary individual messages.”
- **0:25–0:45 — Show the file.** Export TXT and open it. Point out the Q&A structure and demonstrate a text search.
- **0:45–1:00 — State the limits.** Chrome and ChatGPT only; TXT only; the page may not expose every message in every very long thread; leave the chat open and inspect the output.
- **1:00–1:15 — Explain privacy precisely.** Conversation content is processed locally according to the published product description; optional analytics are separate, off by default/consent-based, and exclude conversation content according to the policy.
- **1:15–1:30 — Give neutral choices.** Link the official Store page and OpenAI’s account-export help. Make the developer relationship explicit. Do not ask viewers for ratings or upvotes.

**Possible title:** “Save one long ChatGPT conversation as searchable TXT (Q&A format)”  
**Description links:** official product page, Store listing, privacy policy, and OpenAI account-export help. Use a source-specific campaign parameter only if later approved and instrumented.

## Transparent community answer — draft only

> OpenAI’s account export is the route for downloading your history; it is different from exporting just the conversation that is open now. The official guide is here: https://help.openai.com/en/articles/7260999-how-do-i-export-my-chatgpt-history-and-data
>
> I make ChatGPT Session Saver, a free Chrome extension. It saves the content available in the active ChatGPT conversation as Q&A TXT, including the whole available thread or the last 10/20/30 pairs or a range near your current position. It is ChatGPT-only and TXT-only, and it cannot guarantee that every very long conversation is fully exposed to the page. Keep the tab open and check the exported file. Product page: https://getmanov.com/tools/session-saver/

**Use only if:** the question is still active, this answer is relevant, community rules permit a product link, and the maker disclosure stays visible. If the product link is not appropriate, omit it and answer with neutral/native options.

## Language-specific distribution brief — English source only

Google’s Russian and Serbian Latin answers named competitors; the sampled Session Saver Store language was English. Before any translated distribution:

- commission a fluent human review for each language;
- separate localized page/listing text from UI and support language;
- preserve the same product name, Store ID, free price, ChatGPT-only scope, TXT-only output, current version, privacy distinction, and completeness caveat;
- localize one high-intent guide per language first, not many near-duplicate pages;
- measure each language separately through organic queries, referral sessions, Store CTA clicks, and attributed installs.

No Serbian or Russian promotional text is drafted here, to keep this research package in English as requested.
