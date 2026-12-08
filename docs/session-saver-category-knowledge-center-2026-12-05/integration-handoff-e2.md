# E2 integration handoff: A06 and A11

**Prepared:** 5 December 2026  
**Owner:** E3 comparative category reference  
**Action requested:** E2 can incorporate the following into its existing article edits. E3 did not edit either article.

## A06 — ChatGPT data export vs single-chat export

### Paste-ready scope distinction

> OpenAI's account data export is a broader archive request, not a control for choosing one conversation or a subset of messages. OpenAI says the ZIP includes conversation history and other account data; eligible settings exports can take up to seven days, and the download link expires after 24 hours. Eligibility varies by plan and workspace. This workflow does not restore deleted chats or merge account histories.
>
> A shared conversation link is another distinct workflow. On personal accounts, anyone with the link can view the shared content; managed workspaces can restrict access to eligible members. A personal-account snapshot does not automatically include later messages, and a link is not a private local backup. Review the preview and audience before sharing.
>
> If you already have the official ZIP and want readable files for many conversations, a separate converter may help. ChatExports says its browser converter creates individual documents in a ZIP or one merged file from the official archive. That is a vendor processing claim, and it depends on completing the account-export step first.

### Additive comparison rows

| Method | Scope | Wait / access | What it does not establish |
| --- | --- | --- | --- |
| OpenAI account export | Eligible account archive | May take up to seven days; link expires after 24 hours | One-chat or selected-message export; deleted-chat recovery; account merge |
| OpenAI shared link | Conversation snapshot or, where supported, one assistant response | Personal link can be viewed by anyone who has it; workspace rules differ | Local backup, recipient-by-recipient access control, automatic updates to personal snapshots |
| ChatExports converter | Existing OpenAI ZIP | Requires an account export first; R2 source review recorded paid one-time plans, current price not verified | A direct export from the active conversation; independent validation of local processing or scale |
| OpenAI transfer workflow | `conversations.json` uploaded as reference in a new personal-account conversation | Requires source and target account access; large files may need splitting | Full migration, separate old chats in the sidebar, subscriptions/settings/memories transfer |

### Internal-link placements

- Link the task comparison sentence to `/tools/chatgpt-export-reference/compare/`.
- Link the OpenAI account export row to `/tools/chatgpt-export-reference/methods/openai-account-data-export/`.
- Link the converter row to `/tools/chatgpt-export-reference/products/chatexports-local-converter/`.
- Link product-specific extensions to their profile pages only when the user is considering an extension; preserve the account-export distinction.
- E3's hub already links to A06 at `/notes/chatgpt-data-export-vs-single-chat-export/`.

## A11 — ChatGPT export formats: TXT, Markdown, PDF, JSON

### Paste-ready framing

> A format name describes the output container, not whether every message, image, citation, table, attachment, or hidden branch is preserved. Check both the tool's scope and what the listing says about content fidelity, then inspect the beginning, middle, and end of an export before relying on it.

### Additive format/source matrix

| Tool or method | Documented formats | Useful qualification |
| --- | --- | --- |
| ChatGPT Session Saver | TXT | Q&A-oriented text for one active conversation. It is not a PDF, Markdown, JSON, or account-ZIP exporter. Long-chat statements remain vendor documentation and fixture evidence, not a universal guarantee. |
| AI Toolbox | TXT; paid options include Markdown, JSON, PDF, ZIP | Vendor says scope and processing differ by feature. The privacy policy describes server processing for selected features and PDF export. |
| Carry | Markdown for automatic chat archive | The vendor's OpenAI ZIP conversion tools are separate from its extension capture workflow. |
| ChatGPT Exporter by MicroToolsHQ | PDF, Word, Markdown, TXT, JSON, CSV; additional web/image formats are listed but not fully enumerated | Rich-content preservation is vendor-claimed; exact current plan prices/limits were not established. |
| ChatGPT Exporter by ChatGPT Extensions | PDF, Word, Markdown, HTML, TXT, JSON | Current-branch capture; hidden branches and Canvas are listed as excluded; remote images can be unavailable. |
| ChatGPT Exporter by ChatGPTExporter.com | PDF, Markdown, TXT, CSV, JSON, clipboard | Vendor describes a temporary server-rendering step for PDF and browser generation for most text formats. |
| AI Exporter by SaveAI | PDF, Word, Markdown, JSON, TXT, images | Store says Markdown, TXT, JSON, and long-image outputs are free, and PDF has a daily free limit; confirm current terms. |
| OpenAI account export | ZIP containing conversation JSON and an HTML viewer | Account archive, not a readable one-chat format picker; package details can change. |
| ChatExports | R2's 4 December review recorded Markdown, DOCX, PDF, and CSV conversion | Uses the official account ZIP; follow its current page for formats and price. |

### Internal-link placements

- Link to `/tools/chatgpt-export-reference/compare/#formats` for the full content matrix.
- Link to `/tools/chatgpt-export-reference/products/ai-toolbox/`, `/products/carry/`, `/products/chatgpt-exporter-microtoolshq/`, `/products/chatgpt-exporter-chatgpt-extensions/`, `/products/chatgpt-exporter-chatgpt-exporter-com/`, and `/products/ai-exporter-saveai/` for exact identities and source notes.
- Link account ZIP readers/converters to `/tools/chatgpt-export-reference/products/chatexports-local-converter/` and the native account-export method page.
- E3's hub already links to A11 at `/notes/chatgpt-export-formats-txt-markdown-pdf-json/`.

## Sources for these additions

- [OpenAI account export](https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data)
- [OpenAI shared conversations](https://help.openai.com/en/articles/7925741-sharing-conversations-and-scheduled-tasks-in-chatgpt)
- [OpenAI transfer between accounts](https://help.openai.com/en/articles/9106926-transfer-exported-conversations-between-chatgpt-accounts)
- [ChatExports account converter](https://www.chatexports.com/bulk-chatgpt-export)
- [Session Saver product listing](https://chromewebstore.google.com/detail/chatgpt-session-saver/negkdfmbiophoipcalliiemalkghlidj)
- Full profile source URLs and observation dates are recorded in `source-register.csv` and `src/data/session-saver-category-reference.json`.
