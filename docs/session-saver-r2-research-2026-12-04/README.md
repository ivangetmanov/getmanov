# Session Saver R2: Deep SERP Research and Customer Scenario Universe

**Research date:** December 4, 2026  
**Scope:** ChatGPT conversation preservation, export, reuse, organization, transfer, and recovery-related expectations.  
**Work type:** Research only. No production pages, URLs, Store listing, extension source, analytics, or settings were changed.

## What the research says

The market is larger than “download one chat.” Search results and first-party support reveal at least six separate jobs:

1. Save one active conversation in a usable local file.
2. Preserve a very long or dynamically loaded thread without silent omissions.
3. Export some turns, recent turns, or a selected group of conversations.
4. Back up, search, organize, or convert an account-wide archive.
5. Carry useful context into a new conversation, account, or AI product.
6. Find, archive, or recover a missing conversation before the user loses access.

These jobs share words such as “export,” “download,” and “save,” but they have different inputs, outputs, privacy expectations, and product requirements. Search-engine summaries often blur them. The first-party OpenAI account export is account-level; a shared link is viewable and shareable but is not a local editable file; third-party single-chat tools and bulk converters solve different scopes.

## Commercially relevant findings

- **Single-chat intent is validated and currently valuable.** The November assessment reports A02 received 63 clicks and 4,031 impressions in the latest matched 28-day period, up from 17 and 2,192 in the prior period. The exact 23-page cluster rose from 57 clicks / 10,756 impressions to 116 / 16,076. This supports protecting current intent and strengthening accuracy, not adding near-duplicate pages.
- **Long-chat accuracy is a genuine trust issue.** One Reddit report documents partial copy and print-to-PDF results on a very long thread, while comments describe missing middle sections and attempts across browsers and methods. This is anecdotal and does not establish the root cause. It supports a reproducible benchmark, integrity checks, and careful “verify the result” guidance.
- **Continuation is a separate workflow from exporting.** An OpenAI Developer Community request describes moving a long, ongoing project into a new chat and losing instructions, decisions, corrections, preferences, project structure, progress, and files. Search results show “context full,” “continue in a new chat,” and handoff prompts. Session Saver can provide a transcript reference, but it does not synthesize or transfer a concise handoff state.
- **Official transfer guidance changed the scope of the question.** The current OpenAI Help Center article says exported JSON can be uploaded to a new personal account as reference, but this does not recreate separate chat records, sidebar, settings, memory, files, subscriptions, or workspace access. It is not full migration.
- **Archive and delete need distinct, current guidance.** OpenAI’s support article says archived conversations remain searchable and can be unarchived; deleted chats cannot be restored through ChatGPT or Support. This is a user-trust need. Session Saver can only preserve a chat while it is accessible; it cannot recover a deleted or inaccessible chat.
- **Bulk archive and local organization are active competitor categories.** AI Toolbox markets cross-platform search, folders, bulk archive/delete/export, and multi-chat search. ChatExports converts OpenAI’s full ZIP locally, then lets users filter or multi-select records. These are materially different alternatives to Session Saver’s active-chat Q&A capture.
- **Session Saver is narrowly differentiated by structured Q&A, not by bulk coverage or file-format breadth.** Current code/landing support Entire Chat, last 10/20/30 pairs, position-based extraction, multiple tabs, saved-run recovery, Q&A search/copy, and local TXT. It does not output Markdown/PDF/JSON, create account-wide backups, recover deleted chats, or transfer/import into another product.
- **Current implementation evidence is bounded.** Source and hotfix notes record a hidden-tab run that returned 20 pairs while skipping four intervening pairs; the defect remains unresolved. Version 2.67 fixes a narrow image-only user-turn alignment issue, but image files/descriptions are not exported. The product page still calls out v2.65 while the current Store page reports v2.67.
- **A product language claim needs precision.** The live Store listing reports English as its language. The source tree has no Chrome _locales/message bundles and visible popup strings are English. The extractor preserves text; it is not a translation tool. Hotfix notes say recognition of a ChatGPT “unable to load history” state is English-only and other ChatGPT interface locales are unverified.

## Method and limitations

### Manual search coverage

Live Google search interfaces were used for English intent, long-chat continuation, recovery, selective/bulk export, and Russian, Spanish, German, Japanese, and Portuguese queries. People Also Ask, AI Overviews, related searches, and visible organic results were recorded. A separate signed-out autocomplete observation captured the visible dropdown for “ChatGPT export”: exporter, export chat, extension, data, PDF, all chats, viewer, TXT, and Firefox variants. This is a query-shaping snapshot, not volume evidence. Bing was sampled for long-chat and single-chat exporter intent. The Chrome Web Store’s own search UI was used for “ChatGPT exporter” and “ChatGPT session saver.” Actual pages were opened and read for OpenAI Help Center, OpenAI Developer Community, Reddit, GitHub, ChatGPT Exporter, ChatExports, AI Toolbox, and Session Saver’s live Store listing.

### Browser-context caveat

The first Google observations came from the shared Chrome profile, signed in to a Google account and showing personalized results for Serbia/Petrovaradin. That session was not used for further work once other sessions were actively changing it. A clean signed-out Google page and CWS search were then observed in Codex’s separate in-app browser. This was not Chrome Incognito. A separate Incognito process was launched with a temporary profile, but it was not exposed to the computer-use browser connector, so no Incognito results were captured. The SERP observations file labels each session explicitly. Do not treat the signed-in positions as neutral ranks.

Search-result layouts, AI Overviews, Store metrics, and official help text can change. All web findings in this pack are dated snapshots. Search volume is not provided where reliable data was unavailable. GSC rows are small and country-level; they cannot establish language demand. No extension was installed or independently benchmarked during this work. Competitor claims are attributed to their own pages or Store snippets.

### Existing research inputs

- October SEO audit: ../session-saver-seo-audit-2026-10-08.md
- October evidence snapshot: ../session-saver-seo-evidence-2026-10-08.json
- November growth reassessment: ../session-saver-performance-growth-reassessment-2026-11-26.md
- Product page: ../../src/pages/tools/session-saver/index.astro
- Product privacy page: ../../src/pages/tools/session-saver/privacy-policy/index.astro
- Extension source and release notes: /Users/ivangetmanov/PycharmProjects/plagins/ChatGPT_Session_Saver stable — ветка 2 (actual)/

The October country tables are page-filtered and the article-level examples are sparse. For example, A02 had India 1 click / 77 impressions, but country does not reveal query language and this is not evidence for Hindi localization. The two reports do not provide current keyword volume. The November report explicitly describes the inability to use a compatible Chrome Web Store Developer Dashboard time series. The current live Store listing snapshot is captured separately below.

## Files in this research pack

- source_register.csv — source and provenance register for repository evidence, live result pages, and open-source documentation. The primary-evidence cell keeps compact source notes.
- serp_observations.csv — dated queries, locale, session context, SERP features, visible results, and exact query URL encoding for non-English queries.
- keyword_topic_map.csv — intent clusters and query families; the notes cell retains problem, source, coverage, fit, volume, and editorial-route observations in source order.
- scenario_matrix.csv — 48 situations with objective, state, a parseable ordered profile, and evidence references. The profile cell preserves this sequence: size/complexity; scope; format; content; technical constraints; privacy; downstream workflow; alternatives/limits; Saver fit; current pages; requirements; acquisition value; content form.
- current_page_coverage.csv — all 23 current article URLs and the product page, with their strongest covered intent, overlap risk, and likely section-level extensions.
- competitor_inventory.csv — actual competitor pages read plus SERP/Store-only observations. Its evidence cell groups scope, formats, selection, privacy claims, content coverage, limits, and product comparison.
- language_assessment.csv — website localization, Store localization, UI localization, and language-of-conversation support assessed as separate opportunities.
- editorial_and_authority_strategy.md — prioritized editorial work, research assets, tools, internal links, and reference-site strategy.

### Cross-reference keys

- `G##`, `L##`, and `AC##` in `serp_observations.csv` identify English Google/Bing, localized Google, and autocomplete observations. Their source IDs/URLs resolve through `source_register.csv`.
- `K##` keyword/topic rows cite source IDs and page IDs in their evidence notes. `S##` scenario rows cite source IDs and `A##` page IDs.
- `A01`–`A23` identify current articles; the product landing page has its own row in `current_page_coverage.csv`.
- `C##` identifies competitor/method rows; source URLs and evidence labels are included in `competitor_inventory.csv`.
- `language_assessment.csv` separates website, Chrome Web Store listing, extension UI, and conversation-text support for each language/market.

## Immediate decisions

1. Preserve all 23 current URLs. No new page is justified solely by a synonym of “export/download/save a conversation.”
2. Treat A02 and A01/A03/A04 as the commercial core, while adding current method and limitation details only where evidence supports them.
3. Build the neutral comparison and integrity research asset before making stronger claims about complete exports.
4. Extend A22 with context handoff and account-transfer guidance first. Consider a separate continuation resource only after query evidence distinguishes it from reuse/export.
5. Add concise, authoritative archive/deletion and managed-workspace caveats to the most relevant existing pages, with a path to official Help Center instructions.
6. Do not start broad site translation. Test Portuguese and Russian first, Spanish next, and assess German/Japanese as smaller candidates. Validate English-language India acquisition separately from Hindi or other localization; the small India country row does not reveal query language. Decide website, Store, UI, and conversation-language support independently.
7. Keep product fit honest: Session Saver is for local Q&A capture from an active ChatGPT conversation. It is not a full account backup, attachment archive, recovery product, or cross-provider importer.
