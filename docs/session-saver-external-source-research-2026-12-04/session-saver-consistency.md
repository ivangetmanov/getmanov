# Session Saver public entity consistency assessment

**Evidence date:** 4 December 2026. This is a research audit of public product descriptions and their linked mirrors. It is not an implementation, privacy, or security audit.

## Canonical public identity

| Field | Current observed representation | Evidence / confidence | Assessment and research-only action |
|---|---|---|---|
| Product name | ChatGPT Session Saver | Official product title/schema and CWS listing; high | Use this full name consistently in any future external profile. Avoid shortening to “Session Saver” in contexts where another product could be confused. |
| Chrome Web Store ID | negkdfmbiophoipcalliiemalkghlidj | CWS listing and linked profiles; high | Treat the 32-character ID as the stable listing identity. |
| Canonical product URL | https://getmanov.com/tools/session-saver/ | Official page and SoftwareApplication schema; high | Use this destination as the canonical product URL. Keep the CWS install URL as a separate field. |
| Store URL | https://chromewebstore.google.com/detail/chatgpt-session-saver/negkdfmbiophoipcalliiemalkghlidj | Official Store; high | Confirm the ID whenever a third-party profile or copy is changed. |
| Developer identity | Ivan Getmanov on the official page/structured data; Store displays the verified website-owner relationship and its EEA “non-trader” designation | Official site and CWS; high | Keep the public human developer name and website aligned. A directory’s phrase “single independent developer” is its own description, not the formal Store developer field. |
| Pricing | Free; no login, API key, external account, or paid plan required | CWS, official page, BestAIFor; high for sampled public text | Retain “free” only while this remains the actual offer; avoid “free forever” unless that is an explicit commitment. |
| Current release | CWS showed version 2.67, updated 14 October 2026 | First-party Store observation; highest confidence in current release | This is the current observed Store version, not a continuously monitored status. |
| Release history | CWS release notes distinguish September major update v2.65 from an October v2.67 hotfix: UI compatibility, detection/order, and image-only-question support | Official Store history; high | Preserve the distinction when summarizing versions or feature dates. |
| Site release label | Product page’s “What’s New — September 2026 — v2.65” remains visible | Official product page; high | This may accurately describe the September feature release, but “What’s New” can read as current. In a future copy review, label it “September feature release (v2.65); current Store version 2.67, updated 14 October.” Do not edit in this research task. |
| Third-party version snapshots | Chrome-Stats showed v2.65 / 29 September in a snapshot ingested 11 October; ExtensionDownloader mirrored v2.67 / 14 October but reported a lower estimated user count than the Store | Third-party automated mirrors; medium-to-low | The mismatch is explained by capture/update timing and stale aggregation. Do not cite those snapshots as current Store state. |
| Misleading version lookalike | A local telemetry/schema example with v2.50 is an event example, not a public product release claim | Workspace docs; high | Exclude from public-version conflict reporting. |

## Capabilities, scope, and limits

| Field | Observed public facts | Assessment |
|---|---|---|
| Main job | Save/export an active ChatGPT conversation as clean, searchable question-and-answer text | Core message is consistent on the official page, Store, and BestAIFor. |
| Collection range | Entire active chat; last 10, 20, or 30 Q&A pairs; or a range above/below the current reading position | Product page and Store describe these scopes. Keep “Q&A pairs” so it is not mistaken for selecting arbitrary individual messages. |
| Long conversations | Detects and processes available older content dynamically; can recover available saved runs and continue after closing the popup; one manual product-page test produced 584 pairs | Store/page claims are not a general guarantee. Always pair the 584-pair observation with the explicit “one test, not a guarantee” caveat. User should keep the original ChatGPT tab open and check completeness. |
| Additional functions | Separate searchable Q and A columns, copy questions/answers separately, multiple ChatGPT tabs with independent jobs | Public descriptions agree. Verify release notes before promising this in older directories. |
| Output formats | TXT only | Consistent in the official listing and BestAIFor. PDF, Markdown, HTML and JSON are not advertised capabilities. Do not let a directory or AI answer imply otherwise. |
| Supported AI platform | ChatGPT web conversations in Chrome | Chrome-only and ChatGPT-only is the public scope. Do not imply Firefox, Edge, mobile, Claude, Gemini, or account-wide export. |
| Account-wide export | Not offered; OpenAI’s account export is a distinct native path | State the distinction clearly. The official OpenAI account-export guide is a useful neutral alternative for full backups. |
| Content completeness | Depends on content available in the live ChatGPT page; no universal completeness guarantee | This limitation is described in the Store FAQ/page. Keep it visible in comparison and tutorial assets. |
| Images/attachments | CWS release history mentions restored support for image-only questions, but the product is not advertised as preserving attachments or all image content in output | Do not convert “image-only question support” into an attachment-preservation claim. |

## Privacy, permissions, support, and description

| Area | Public representation | Assessment and action |
|---|---|---|
| Conversation content | Official page and listing say conversation processing is local and content is not sent to developer servers | Treat as publisher representation; this task did not independently instrument the current extension. Keep “conversation content” explicit. |
| Optional analytics | Official copy says optional analytics are off by default / require consent and exclude conversation content. The privacy policy describes consented pseudonymous installation/event telemetry and says its event schema excludes conversation text, URLs, conversation identifiers, search queries, and raw errors/stacks | The phrase “local processing” should not imply zero telemetry. Keep the distinction between local conversation content and optional, consented operational analytics. |
| Store data categories | The listing identifies User activity and Website content as data categories and includes the Store data-use declaration | These labels are Store disclosure categories, not by themselves proof that conversation text is uploaded. Make the detailed privacy policy easy to find. |
| Permission snapshot | A Chrome-Stats listing snapshot reported activeTab, scripting, storage and unlimitedStorage, plus optional getmanov.com host access for the older indexed build | This is not a current permission audit. Recheck the live Store and current packaged manifest before quoting exact permissions publicly. |
| Privacy link | CWS points to https://getmanov.com/tools/session-saver/privacy-policy/ | Official link is aligned with the product page. Keep this destination reachable and current. |
| Support/documentation | Product page, policy, linked explanatory notes; public footer includes ivangetmanov@icloud.com and t.me/getmanov_marketing | These are available support routes. Avoid promising response times unless published. Use product docs as documentation, not as third-party validation. |
| Store language | CWS listing observed in English; extension UI language was not represented as localized in the reviewed public claims | Google Russian and Serbian queries surfaced localized competitor recommendations. Localized copy is a distribution experiment only if it accurately states the English UI/support situation. |
| Product description | CWS emphasizes free use, long chats, Q&A, TXT, multiple scopes/tabs, local processing, opt-in analytics, and update maintenance | Broadly aligned with official page. Keep the first sentence narrow and recognizable; do not add unrelated general AI claims. |

## Conflicts and corrections to prepare

1. **Current v2.67 versus a visible v2.65 “What’s New” label.** This is the only confirmed version-copy ambiguity on the official site. It is likely an accurate September release note, while the Store documents the October hotfix. In a future content review, add the current Store version/date and label v2.65 as the September feature release.
2. **Old mirror stats versus the Store.** Chrome-Stats captured an earlier 2.65 listing state on 11 October. ExtensionDownloader later copied 2.67 but estimates users differently. These are crawl timing/measurement differences, not competing first-party versions. Cite the Store for current version and current user/rating display.
3. **“Local” versus analytics.** The precise statement is that conversation content is processed locally and excluded from optional analytics; consented operational events may be transmitted. Avoid a broad “no data leaves your browser” claim unless every category and current implementation supports it.
4. **Narrow TXT purpose versus multi-format competitors.** External snippets should say “ChatGPT-only, active conversation, Q&A TXT.” A broad “ChatGPT exporter” description could be confused with multi-format tools sharing that name.
5. **Localized answer visibility versus support.** Russian and Serbian queries surfaced competitors, while the reviewed listing is English. If localization is considered, accurately disclose what is localized (product page, listing, UI, or support) rather than implying all layers are translated.

## Entity markup and ranking boundary

The official page’s SoftwareApplication representation already includes the product name, Chrome OS, official page, install URL/Store ID, and Ivan Getmanov as author. No extra third-party profiles should be added to sameAs unless a real, owner-controlled profile exists and is verified. BestAIFor is already a third-party profile, not an owner-authored account.

Consistent, precise fields help users and systems identify the same software across the Store, product page, help, and directory pages. This audit provides no causal evidence that entity consistency by itself improves Google rank, AI retrieval, or recommendations.
