# Session Saver: Analytics, AI Discovery & Acquisition Baseline

**Research date:** December 4, 2026  
**Project:** Getmanov.com · [ChatGPT Session Saver](https://getmanov.com/tools/session-saver/) · Chrome Web Store ID `negkdfmbiophoipcalliiemalkghlidj`  
**Purpose:** A continuation of the October 8 technical audit and November 26 growth reassessment, with current evidence through the latest complete analytics date available in each product.  
**Scope:** Read-only research. No analytics configuration, production content, indexing requests, Store listing, publishing, or deployment was changed.

## Executive summary

- **Search Console Web search recovered in the latest 28-day comparison.** Sitewide clicks were 154 vs 81 (+90%) on 19.1k vs 14.3k impressions. The 56-day comparison is nearly flat (235 vs 240 clicks); the 90-day comparison is materially higher (381 vs 168). These are sitewide figures and include Pet Sitting and other sections.
- **Saver articles account for most observed Search Console clicks, while the commercial product page contributes very few.** Visible Saver article URL rows sum to 139 clicks in the latest 28 days, 218 in 56 days, and 347 in 90 days. The product page has 1, 1, and 4 clicks in those windows. GSC filtered page tables can be partial, so article counts are visible-row sums, not certified cluster totals.
- **Google AI visibility is informational.** The AI report shows 54 clicks / 4.92k impressions in Nov 5–Dec 2; visible `/notes/` rows contribute 50 / 4,838, while the product page has 0 clicks / 1 impression. Six top informational pages account for 50 AI clicks. The product page therefore has little observed Google AI exposure or click-through.
- **Identifiable website AI referrals are small but real.** Website GA4 records five AI Assistant sessions (four from `chatgpt.com`, one from `perplexity.ai`) in Nov 5–Dec 2. Those sessions landed on Pet Sitting and case-study pages, not Session Saver. No Gemini, Copilot, or Claude referral session was visible in the available report. This does not rule out untagged or referrerless visits.
- **Store-specific GA4 shows an `install` event, but it is not the missing Chrome Web Store dashboard.** The property recorded 38 install event occurrences / 37 users vs 18 / 18 in the matched 28-day comparison. Store-specific GA4 is filtered, and event counts are not an authoritative CWS installation, uninstall, or weekly-user series. CWS developer dashboard metrics remained inaccessible in the authenticated browser.
- **The version discrepancy is resolved by publication evidence.** The public Store listing/package identifies v2.67, published October 14, 2026. The site’s “v2.65” text is an explicitly dated September 2026 release note. A Nov 26 commit also removed “Version 2.65” from a current-version FAQ answer; that dated release note remains historical copy.
- **All 10 URLs submitted on Nov 26 now report “Page is indexed” in read-only URL Inspection on Dec 4.** This establishes current status for those 10 only; it does not establish that submission caused inclusion or that all 23 articles are indexed now.
- **No clean post-November-update Search window is available.** The November core update completed Nov 24, the December core update began Nov 24 and remained in progress on Dec 3, and GSC data currently ends Dec 2. Timing alone cannot establish either update caused the observed movement.
- **The measurable funnel breaks between aggregate events.** GA4 records outbound Store-click events and separate Store visits and install events, but no joined visitor-to-store-to-install path. Extension telemetry has low opt-in participation and cannot represent the full installed base.

## 1. Evidence periods and interpretation

| Source | Current period / latest date | Comparison | Notes |
| --- | --- | --- | --- |
| Google Search Console, Web | Latest processed day Dec 2 | Matched prior period of same length | Search Console property `sc-domain:getmanov.com`; figures below are sitewide unless a Saver URL filter is named. |
| Google Search Console, AI features | Latest processed day Dec 2 | Matched comparisons shown for 56d and 90d | The AI performance report exposes pages, countries, devices, and days, but no query dimension. |
| Website GA4 | Nov 5–Dec 2 | Oct 8–Nov 4 | Property `Getmanov.com`, ID `383304139`; report says 100% of available data. |
| Store GA4 | Nov 5–Dec 2 | Oct 8–Nov 4 | Property is the Store ID; report property banner says filtering is on and some data may be removed. |
| CWS public listing | Checked Dec 4 | Published version record | Public listing confirms v2.67 and Oct 14, 2026 update. Developer dashboard itself was not accessible. |
| Ten submitted Saver URLs | Checked Dec 4 | Submission recorded Nov 26 | Read-only URL Inspection. No further indexing submission was made. |

Matched GSC windows are inclusive calendar days: **28d Nov 5–Dec 2 vs Oct 8–Nov 4; 56d Oct 8–Dec 2 vs Aug 13–Oct 7; 90d Sep 4–Dec 2 vs Jun 6–Sep 3.** GSC impressions are rounded in the UI summary and exported extract. Position can move with query mix. The page-filtered and country/device tabs did not reconcile to chart totals; use them directionally, not as complete denominators.

The November 26 report is a historical observation: it described **23 Saver articles, 13 of 23 indexed, 116 organic clicks in its latest matched 28-day cluster window, and approximately 4,880 sitewide Google Generative AI impressions in Oct 28–Nov 24**. Ten excluded article URLs were then submitted for indexing. Those historical figures are retained with their original dates and are not substituted for the current Dec 4 checks.

## 2. Google Search Console

### Matched Web search comparisons

| Window | Sitewide current clicks / impressions / CTR / avg position | Prior matched clicks / impressions / CTR / avg position | Change / reading |
| --- | --- | --- | --- |
| 28d, Nov 5–Dec 2 vs Oct 8–Nov 4 | 154 / 19.1k / 0.8% / 8.1 | 81 / 14.3k / 0.6% / 7.5 | Clicks +90%, impressions +34%; average position worsened 0.6. |
| 56d, Oct 8–Dec 2 vs Aug 13–Oct 7 | 235 / 33.4k / 0.7% / 7.8 | 240 / 33.6k / 0.7% / 8.8 | Clicks and impressions nearly flat; average position improved 1.0. |
| 90d, Sep 4–Dec 2 vs Jun 6–Sep 3 | 381 / 52.7k / 0.7% / 7.9 | 168 / 31.2k / 0.5% / 12.8 | Clicks +127%, impressions +69%; average position improved 4.9. |

These top-line results are **not Saver-only**. The current 28-day Saver URL rows visible in GSC are primarily the `/notes/` article cluster; the sitewide residual also includes Pet Sitting, case studies, and other pages. Do not assign the sitewide gain to Session Saver.

### Saver article cluster and product landing page

| Window | Saver article URL-row sum (clicks / impressions), current vs prior | Product page (clicks / impressions), current vs prior |
| --- | --- | --- |
| 28d | 139 / 18,625 vs 79 / 14,082 | 1 / 51 vs 0 / 63 |
| 56d | 218 / 32,707 vs 207 / 32,615 | 1 / 114 vs 3 / 73 |
| 90d | 347 / 51,716 vs 151 / 28,375 | 4 / 165 vs 0 / 178 |

The article counts are sums of visible Saver canonical URL rows, approximately 22 of the 23 article URLs. GSC warns filtered charts and table results can be partial. The product URL was isolated with a URL filter. The difference from the sitewide total cannot be cleanly assigned to non-Saver pages because anonymized queries and partial filtered rows are possible.

Within the latest 28 days, the leading visible article rows were: single-chat 63 clicks / 4,189 impressions; no-scroll 21 / 2,582; copy-paste 18 / 4,051; long-chat 15 / 2,285; temporary-chat 9 / 1,263; reuse 5 / 2,673; extension-safety 4 / 112. These results reinforce the informational guide as the current search-entry surface. The product page has very low Google organic click volume.

### Query, country, and device detail

A filtered, roughly three-month Web query view for Saver pages (Sep 3–Dec 2; totals 351 clicks / 62.4k impressions / 0.6% CTR / position 7.8) displayed low-volume intent around exporting one conversation. Examples included “chatgpt export single chat” (4 clicks / 592 impressions), “chatgpt export one chat” (3 / 116), “how to export a single chat from chatgpt” (1 / 288), “export single chatgpt conversation” (1 / 78), and “how to save chatgpt conversation without login” (1 / 52). The query view is a filtered snapshot and its 91-day range is not the matched 90-day comparison.

Country and device tabs for the Saver filter showed only small, incomplete row totals that did not reconcile with the page/chart total. Consequently, this report makes no geographic or device-mix claim. The product page’s visible 28-day query “chrome tools for saving chatgpt sessions” had 28 impressions vs 9 in the prior window and zero clicks.

### Google AI visibility by page type

| AI report window | Current clicks / impressions / CTR | Prior comparison | Visible URL pattern |
| --- | --- | --- | --- |
| 28d Nov 5–Dec 2 | 54 / 4,920 / 1.1% | Not captured in the matched prior-period view | Visible `/notes/` rows: 50 / 4,838; product page: 0 / 1. |
| 56d Oct 8–Dec 2 | 86 / 9,230 / 0.9% | 80 / 8,760 / 0.9% | `/notes/`: 81 / 9,158 vs 76 / 8,772; product: 0 / 3 vs 1 / 8. |
| 90d Sep 4–Dec 2 | 136 / 13,800 / 1.0% | 52 / 7,540 / 0.7% | `/notes/`: 128 / 13,766 vs 51 / 7,538; product: 1 / 8 vs 0 / 10. |

For the latest 28 days, top informational pages were single-chat 20 clicks / 1,656 impressions; no-scroll 14 / 987; long-chat 6 / 547; copy-paste 5 / 614; reuse 4 / 484; temporary-chat 1 / 350. They sum to 50 clicks / 4,638 impressions. Thus AI citations/impressions and clicks are concentrated in informational URLs; there is no evidence that Google AI visibility is sending meaningful direct demand to the commercial landing page.

The historical approximately 4,880 AI impressions from Oct 28–Nov 24 and current 4,920 for Nov 5–Dec 2 are separate, overlapping observations. Their similarity suggests broadly similar scale, not a clean before/after trend. Google’s AI report lacks query detail, so the cited prompt/intent cannot be recovered from GSC.

### Indexing recheck and core-update interpretation

All ten URLs submitted on Nov 26 now show **URL is on Google → Page is indexed → HTTPS** in Dec 4 URL Inspection. The URL list and status date are in `exports/indexing_recheck.csv`. This is a status observation only; indexing cannot be attributed to the submission. The remaining 13 article URLs were not rechecked as a group, so the Nov 26 total of 13 indexed cannot be upgraded to a current 23-URL count.

Google’s November 2026 core update ran Nov 10–24 ([Search Status record](https://status.search.google.com/incidents/WLxcJyC6jMWMfryxsKMc)). Its completion is followed by a December core update that began Nov 24 and was still active Dec 3 ([Search Status record](https://status.search.google.com/incidents/AXrqxXXdtSjj3672ux7X)). Current GSC reporting ends Dec 2. The 28-, 56-, and 90-day comparisons all mix update periods; even the latest 28 days includes both updates. There is not yet a complete post-November, post-December-update window. These comparisons are useful monitoring, not causal attribution. Follow Google’s [core update guidance](https://developers.google.com/search/docs/appearance/core-updates) after complete windows mature.

## 3. Website GA4 and acquisition path

### Website traffic mix

Website GA4 recorded **578 sessions vs 381** in the matched 28-day periods. Direct was 272 vs 220; Organic Search 224 vs 122; Referral 74 vs 26; AI Assistant 5 vs 0; and Unassigned 3 vs 2. Overall engagement rate was 27.85% vs 29.92%; average engagement time per session was 28s vs 17s. The native CSV in `exports/ga4_website_traffic_acquisition_native.csv` preserves source/medium rows and both periods. The native prior-period source/medium rows sum to 380, one below the displayed report total of 381; this one-session discrepancy is unresolved and is not assigned to any channel.

Organic Search includes 193 Google, 19 Bing, 9 DuckDuckGo, and 3 Yahoo sessions in the current period. This is evidence of visits attributed to those source channels, not proof of a specific ranking or of AI citation.

GA4 also surfaced an automated anomaly insight for the website property: Dec 2 `page_view` events reached 149 against an expected value of 16; related insights reported Chrome-browser page views rising from 10 to 145 and Serbia page views rising from 0 to 135. This is an Analytics-generated alert, not a verified explanation. It may make the period’s sitewide event/session increase less representative; no relationship to Session Saver, AI referrals, or bots was established. See `exports/ga4_website_anomaly.csv`.

### Identifiable AI referrals and landing pages

The AI Assistant channel recorded 5 sessions: `chatgpt.com / ai-assistant` 4 sessions (3 engaged; avg 26s) and `perplexity.ai / ai-assistant` 1 (engaged; avg 6m39s). No Gemini, Copilot, Claude, or other identifiable AI session source was visible in the report. Source attribution is incomplete where referrers are stripped or sessions are classified as direct/unassigned.

All five observed AI sessions landed on non-Saver pages: `/en/novi-sad/pet-sitting/home-visits` (2), `/case-studies` (1), `/ru/novi-sad/pet-sitting` (1), and `/ru/novi-sad/pet-sitting/prices` (1). No Session Saver landing URL appears in this AI landing-page extract. The source-to-landing pairing was not available for all rows, so the CSV keeps source-level and landing-level observations separate rather than inventing a join.

The `/tools/session-saver` page received 24 sessions vs 27 from all channels, with 1m33s vs 11s average engagement time. These are not organic-only sessions and do not demonstrate a conversion rate.

### Website-to-Store events

The Events report recorded `chrome_store_click`: 23 events / 21 users vs 18 / 15, and `session_saver_cta_click`: 19 / 17 vs 16 / 16. The event report did not expose `source_page` or `cta_location` values, so the source article, page placement, and unique user path are unavailable. GA4 marked no key events. The click event is direct evidence of the tracked outbound action, but not evidence that the Chrome Web Store page loaded or that the visitor installed the extension. The Events report’s `session_start` count was 579 vs 379, while Traffic acquisition reported 578 vs 381 sessions; these are retained as separate metrics and not forced to reconcile.

The extension telemetry specification confirms that extension install IDs are not joined to the website GA cookie/client ID. It also documents that the event implementation is opt-in. Low participation is a known limitation; opt-in observations must not be generalized to all installations.

## 4. Chrome Web Store and Store-specific GA4

### Public listing and version record

The public [Chrome Web Store listing](https://chromewebstore.google.com/detail/chatgpt-session-saver/negkdfmbiophoipcalliiemalkghlidj) showed version **2.67**, last updated **October 14, 2026**, and the October hotfix change note. The local package manifest also identifies 2.67. The website retains a dated “What’s new · September 2026 · v2.65” note; this is a prior release entry, not the current package version. Commit `049f4ec` on Nov 26 changed a FAQ answer to remove the stale current-version wording. The dated v2.65 release note remains in place as history.

### Available Store GA4 metrics

Store-specific GA4 property `negkdfmbiophoipcalliiemalkghlidj` recorded 96 sessions vs 90 (+6.7%), 84 active users vs 65, 83 new users vs 64, and 31 engaged sessions vs 20. The property prominently warns that report filtering is on and data may be removed.

Its Events report recorded 111 `page_view` events / 86 users vs 102 / 65 and 38 `install` event occurrences / 37 users vs 18 / 18. `install` is an observed GA4 event; it is not a unique CWS dashboard installation count, and the event count can differ from users. No uninstall event appeared in the available report. Current Store GA4 channels included Direct 61, Organic Search 26, Unassigned 6, AI Assistant 2, and Organic Social 1. Both AI sessions were attributed to ChatGPT; neither was engaged in this Store report. These are Store property traffic events, not listing impressions from CWS Dashboard.

### Installation-event velocity around the v2.65 and v2.67 listing updates

| Public listing update | Before window | After window | Events per day (before → after) |
| --- | --- | --- | --- |
| v2.65, Sep 29 | Sep 14–28: 0 install events / 0 users (15 days) | Sep 29–Oct 13: 2 / 2 (15 days) | 0.00 → 0.13 |
| v2.67, Oct 14 | Sep 16–Oct 13: 2 / 2 (28 days) | Oct 14–Nov 10: 26 / 26 (28 days) | 0.07 → 0.93 |

The v2.67 window records 13 times the earlier event count. Its 28-day “before” window contains the 15-day period after v2.65, so the two comparisons are nested rather than independent. The v2.65 comparison starts from zero, and both rely on GA4 `install` events in a property whose filtering warning says data may be removed. These are descriptive event volumes, not official CWS installation counts and not causal evidence that either listing update increased installations.

### CWS developer dashboard access

Listing impressions, official listing page views, installs, uninstalls, weekly users, and CWS acquisition-source reports were not obtainable from the authenticated Developer Console view used in this research; the view returned “Not allowed.” The official metrics definitions are available in [Chrome Web Store metrics documentation](https://developer.chrome.com/docs/webstore/metrics?authuser=0000), but those definitions do not supply the project’s account data. No other agent’s Chrome tab or dashboard was inspected or changed.

## 5. Additional discovery mechanisms and AI grounding evidence

### Bing Webmaster Tools

Bing Webmaster Tools was not accessible in the signed-in browser session. The sign-in flow offered a Google account identity to bing.com and disclosed `openid`, `profile`, and `email` scopes. To avoid transmitting that identity to a different service without explicit destination/data authorization, the flow was not completed. No site ownership, Bing AI Performance, grounding query, cited URL, Topics Portfolio, or Bing index report was accessed. Bing’s public [AI Performance preview](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/), [AI Visibility Insights](https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/), and [Topics Portfolio beta](https://blogs.bing.com/webmaster/2026/10/introducing-topics-portfolio-beta-in-ai-performance/) describe citations, sampled grounding queries, intent and topic grouping, and citation-share views. These are product capabilities, not project observations.

### Consumer-answer observations from adjacent research streams

Two separately run exploratory research streams in this shared project contain small, non-probability AI-answer observations; they are preserved with source and scope in the register and are **not pooled with analytics**:

- The Dec 4 external-source sample observed no generic Google AI Overview mention in 3 unbranded prompts; one branded Google answer in 1 branded prompt linked the product page and CWS listing. Bing Copilot named/recommended Session Saver in 1 of 2 prompts matching a long active chat / local searchable TXT / Q&A constraint, with citations to the product page and Store listing. A prior Nov 26 Google AI Mode sample reported 0 product mentions in 5 prompts and one owned-guide citation. These prompt counts are too small and context-specific to estimate mention rate or market share. See [`citation-observations.md`](../session-saver-external-source-research-2026-12-04/citation-observations.md).
- Pet Sitting GEO work on Dec 1 observed Perplexity and Brave Search retrieving/citing Getmanov **Pet Sitting** pages, not Session Saver. See the [Pet Sitting AI search report](../pet-sitting-ai-search-research-2026-12-01/report.md) and methods note. It is evidence of discovery of other site sections only.
- The separate Session Saver AI baseline stream’s run log and coding outputs were header-only at the time this package was prepared. It is not treated as completed evidence. See [`README.md`](../session-saver-ai-search-baseline-2026-12-04/README.md).

### Search index and crawler access

The live `robots.txt` uses `User-agent: *`, disallows legacy Tilda action paths and escaped-fragment URLs, and advertises `https://getmanov.com/sitemap-index.xml`. It has no AI-specific crawler block for Session Saver URLs. This confirms **robots permission**, not that any search or AI crawler visited, indexed, cited, or used the pages. No origin/CDN request logs were available to verify real crawler visits; a manual user-agent request would not prove a historical visit either.

Official crawler documentation is listed in the source register: OpenAI, Perplexity, Anthropic, Google-Extended/AI features, Brave, and Applebot. `robots.txt` permission, a GSC index status, a human referral in GA4, and a third-party answer citation are distinct evidence types. This research has no verified product-specific crawler visit for OpenAI, Perplexity, Google, Microsoft, Anthropic, Brave, Apple, or another AI bot.

## 6. Funnel observability matrix

| Transition | Classification | Direct evidence available | What remains unjoined or unknown |
| --- | --- | --- | --- |
| **AI visibility** | **Directly measurable, partial** | Google AI report gives page-level impressions/clicks. Small exploratory answer samples record visible mentions/citations. | GSC has no AI query dimension here; Bing project reports are inaccessible; answer sampling is not stable or representative. |
| **AI visibility → Website visit** | **Indirectly observable** | Google AI clicks and GA4 source/medium sessions can be reviewed separately; 5 identifiable AI sessions were recorded on the site. | No citation/answer impression ID joins to a visit. Referrers can be lost; source and landing-page tables do not fully join. |
| **Website visit → Store visit** | **Indirectly observable, with directly counted click proxy** | Website GA4 counts `chrome_store_click` (23 events / 21 users current period); Store GA4 independently records sessions and one Chrome Web Store referrer session. | An outbound click does not prove the Store loaded; no unique site visitor-to-Store session join, event source-page detail, or shared ID. |
| **Store visit → Installation** | **Indirectly observable** | Store GA4 has 38 `install` event occurrences / 37 users and 96 Store-property sessions in the current period. | No session-level sequence, cohort join, or accessible authoritative CWS installations/acquisition report. Filtering may remove data. |
| **Installation → Activation** | **Currently unobservable for the whole installed base** | Optional opt-in telemetry can report `extension_installed` for the participating subset. | Low participation prevents generalization; no Store install ID to telemetry ID reconciliation or full-base activation denominator. |
| **Activation → Product usage** | **Currently unobservable for the whole installed base** | Optional opt-in telemetry defines events such as `save_started`, `job_completed`, `job_failed`, and `export_downloaded` for its consenting subset. | No representative usage series for all users and no Store-to-telemetry linkage. Do not infer usage from weekly user counts or installs. |

The telemetry design explicitly avoids reading or sharing the website GA cookie and does not attribute an individual website visit to a particular extension install. No new tracking system or consent change is proposed here.

## 7. Highest-value growth opportunities

1. **Improve the handoff from the existing search-winning guides to the Store.** Single-chat, no-scroll, copy-paste, and long-chat pages already bring the bulk of observed organic clicks; product-page organic clicks remain only 1 in the latest 28d and 4 in 90d. Make the existing path to the product page easy to understand and evaluate. This is an opportunity hypothesis, not a conversion-rate conclusion: current click-event detail does not reveal source article or CTA placement.
2. **Align snippets and article answers to one-chat export intent.** Search impressions exist for “export single chat” and “export one chat” language, with low absolute clicks. Review the existing guide’s result wording and its match to one-conversation searches before creating more similar URLs. This recommendation uses the GSC query sample; it does not claim that metadata changes will improve ranking.
3. **Make product capability language clear in AI-readable answers.** Small exploratory Copilot evidence surfaced the precise use-case phrasing around a long active conversation, local searchable TXT, and Q&A; Google branded discovery also surfaced owned Store/product pages. Ensure the public product and guide pages answer that use case clearly and accurately when normal content work resumes. Treat the sample as a prompt for further observation, not a measured AI share.
4. **Recover existing dashboard evidence before judging acquisition.** The highest-value unresolved evidence is the CWS Developer Dashboard series (listing impressions/views, installs/uninstalls, weekly users, acquisition) and Bing AI Performance/Topics Portfolio. These are already-existing reports; no tracking system is required. Access currently blocks independent verification, and Store GA4’s filtered event stream is not a substitute.
5. **Keep dated release history distinct from current version.** Public Store evidence confirms v2.67 while the site retains dated v2.65 history. The FAQ wording was already corrected on Nov 26. Future reporting should cite the public publication record and keep historical release notes dated.

## 8. Limitations and work not performed

- Search Console raw export was attempted once through the authenticated interface and blocked by the browser (`ERR_BLOCKED_BY_CLIENT`); it was not retried. CSV extracts in this package are explicit UI captures with rounded values and reconciliation notes. GA4 report CSVs downloaded natively are preserved unchanged.
- Bing authentication was stopped before account identity data was transmitted. The existing authenticated Google/Bing Webmaster reports were therefore not available.
- Chrome Web Store Developer Console returned “Not allowed.” No dashboard metrics are fabricated or inferred from another researcher's open tab.
- No direct origin request logs, Google/Bing/AI crawler logs, complete product-store user path, or representative post-install telemetry series was available.
- GA4 Store property includes a data-removal/filtering notice. Both GA4 products expose event and user numbers, but those are not automatically identical to CWS official metrics or unique users.
- Search Console last complete date was Dec 2; this is not a full clean post-update period.
- The ten submitted URLs were checked read-only. No request-indexing action was clicked.
- Existing technical SEO audit findings are reused. This work did not repeat broad technical auditing or make production changes.

## 9. Deliverable files

- [`source-register.md`](source-register.md) — source, access status, provenance, and confidence notes.
- [`baseline.json`](baseline.json) — machine-readable evidence and observability state.
- [`exports/README.md`](exports/README.md) — data definitions, period notes, and export inventory.
- Native GA4 CSV exports and derived GSC/GA4/indexing/crawler extracts are in [`exports/`](exports/).
