# Pet-sitting search visibility RCA

**Prepared:** 24 November 2026  
**Scope:** RU, EN, and SR pet-sitting pages, including home visits and the pricing guide. Read-only review of GA4, Google Search Console, the live sitemap, and the local page/analytics implementation. No site or analytics settings were changed.

## Executive diagnosis

The data points to a small and still-developing search footprint, with a specific indexing/discovery lag for recently added localized pages. The evidence does **not** point to a broken canonical, hreflang, or structured-data architecture as the main cause.

1. **Google has little pet-sitting visibility to work with.** In the last three months, the GSC `pet-sitting` page filter shows **27 clicks from 504 impressions** (5.4% CTR; average position 10.5). The same filter showed zero in the previous three months. Only **9 distinct pet-sitting URLs** had impressions in the period; the live sitemap currently contains 27 pet-sitting URLs across RU, EN, and SR. No impression in this report does not by itself mean a URL is unindexed.
2. **One comparison article is the clearest CTR opportunity.** The RU and EN “pet sitter vs boarding” pages together received **274 impressions and 1 click** (0.4% CTR; average position 9.7). Its ranking is close enough to page one that the actual query mix and search snippet deserve review before writing more support content.
3. **Some localized URLs are not yet indexed.** GSC URL Inspection reported RU and EN home-visits pages as “Discovered – currently not indexed.” It reported the SR home-visits and SR main pages, plus the RU pricing guide, as “URL is unknown to Google” at inspection time. The currently served sitemap includes these paths, while GSC says its `sitemap-0.xml` was last read on 14 November, ten days before this audit. This points to sitemap processing/discovery lag for at least some newer pages; the exact timing of discovery is uncertain.
4. **Google generative search has begun showing the cluster.** GSC’s generative AI features report recorded **66 impressions** for pet-sitting pages in the last three months, versus zero in the previous three months. This is Google Search AI-feature visibility, not a measure of visibility in ChatGPT, Claude, or other answer engines.
5. **Lead attribution is not ready for an SEO ROI read.** GA4’s 28-day snapshot showed **3 `chatgpt.com / ai-assistant` sessions sitewide**, but they cannot be attributed to pet-sitting pages from that snapshot. The GA4 Key events card showed no data, and GA’s task panel still prompts to set up key events. The site code sends pet-enquiry events, but the home-visits form records a submit attempt before the network response and has no separate success event.

## Search Console evidence

### Pet-sitting page performance

GSC property: `sc-domain:getmanov.com`; search type: Web; last three months **23 August–22 November 2026**. GSC reported **370 clicks, 52.6k impressions, 0.7% CTR, and average position 8.1** for the whole property. The pet-sitting filter reported **27 clicks, 504 impressions, 5.4% CTR, and average position 10.5**. Roughly 1% of domain impressions and 7% of domain clicks were associated with this URL filter. These are small-volume figures; the cluster has not yet accumulated enough data for fine-grained conclusions.

The page breakdown below comes from GA4’s linked “Google organic search traffic” report (26 August–23 November). Its page totals reconcile to the GSC pet-sitting filter, but its date range differs by three days from GSC’s “last 3 months” preset.

| Page | Clicks | Impressions | CTR | Avg. position |
|---|---:|---:|---:|---:|
| RU dogs `/ru/novi-sad/pet-sitting/dogs/` | 8 | 36 | 22.22% | 21.89 |
| EN main `/en/novi-sad/pet-sitting/` | 6 | 57 | 10.53% | 9.68 |
| RU main `/ru/novi-sad/pet-sitting/` | 5 | 31 | 16.13% | 10.06 |
| EN cats `/en/novi-sad/pet-sitting/cats/` | 3 | 62 | 4.84% | 7.81 |
| RU cats `/ru/novi-sad/pet-sitting/cats/` | 3 | 10 | 30.00% | 6.20 |
| EN dogs `/en/novi-sad/pet-sitting/dogs/` | 1 | 25 | 4.00% | 11.16 |
| RU “pet sitter vs boarding” article | 1 | 215 | 0.47% | 9.31 |
| EN “pet sitter vs boarding” article | 0 | 59 | 0% | 11.17 |
| EN “prepare cat for boarding” article | 0 | 9 | 0% | 18.33 |

The cat-page CTRs and the RU dog-page CTR are based on very few impressions. Treat them as early signals, not stable performance rates. The larger signal is the comparison article’s 274 impressions for one click.

### Queries Google is matching

The visible top rows in the filtered query report are mostly broad service terms, with no clicks in those rows. Examples include `петситтер` (27 impressions), `петситтер это` (15), `петситтеры` (5), `передержка собак в сутки` (5), `pet sitting` (4), and `кэтситтер` (4). It also shows a few low-volume English intents such as “special needs dog boarding near me” and “should i choose a dog hotel or pet sitter” (4 impressions each).

That indicates Google has started associating the cluster with the category, but the visible query set is not yet dominated by high-intent local searches such as pet sitting, dog boarding, cat sitting, home visits, and pricing **in Novi Sad**. Search Console’s filtered query tables can omit anonymized/low-volume queries and are explicitly partial, so this is a directional signal rather than a complete keyword list.

The country breakdown exposes only 16 Serbia impressions and 61 Russia impressions among its visible rows. Because the filtered breakdown is partial, it is not a reliable country-share estimate. It does show that the local Serbian opportunity needs more data.

### Google generative AI features

The GSC generative AI features report recorded **66 pet-sitting impressions** for 23 August–22 November, compared with zero in the previous three months. Visible pages included RU and EN comparison articles (19 and 13 impressions), EN cats (11), EN main (8), RU dogs (7), EN dogs (4), RU main (3), and EN “prepare cat for boarding” (1).

This is a positive early visibility signal inside Google Search’s generative AI features. It does not establish citation frequency or recommendation visibility in other LLM products.

## Indexing and sitemap evidence

At audit time, the live `sitemap-index.xml` pointed to `sitemap-0.xml`, and the currently served `sitemap-0.xml` listed **27 RU/EN/SR pet-sitting URLs**. The source `robots.txt` points crawlers to the sitemap index. In GSC, however:

- `sitemap-0.xml` had **Success**, last read **14 November 2026**, and 56 discovered pages.
- `sitemap-index.xml` had **Success**, last read **14 June 2026**, and 56 discovered pages.
- A legacy `/sitemap.xml` submission had **Couldn't fetch**, last read **19 October 2025**, with 15 discovered pages.

The discrepancy between the current public sitemap and some URL Inspection results is consistent with delayed sitemap processing. The old failed sitemap is not the sitemap named in the current `robots.txt`; it is cleanup work, not evidence that the active sitemap is broken.

URL Inspection results observed during this audit:

| URL | GSC result | Discovery detail |
|---|---|---|
| RU home visits | Discovered – currently not indexed | Sitemap detected; no referring page reported; no crawl yet |
| EN home visits | Discovered – currently not indexed | Sitemap detected; no referring page reported; no crawl yet |
| SR home visits | URL unknown to Google | No referring sitemap or page reported at inspection time |
| SR main pet-sitting page | URL unknown to Google | No referring sitemap or page reported at inspection time |
| RU pricing guide | URL unknown to Google | No referring sitemap or page reported at inspection time |

URL Inspection did not report a robots exclusion or `noindex` status for these URLs, but that report is not a live URL test; a live test was not run. For the RU/EN home-visits pages, it explicitly showed no crawl yet. The “URL is unknown to Google” results mean GSC had no recorded discovery for those URLs at inspection time, not that a crawl block was found. The local layout defaults to `index,follow`, and canonical, hreflang, and page-level schema are present in the shared page templates. URL Inspection data can lag the current live sitemap, so recheck after Google rereads it.

## GA4 and lead measurement

The GA4 Reports snapshot date range was **27 October–23 November 2026**. The sitewide session-source card showed 155 `google / organic` sessions and 3 `chatgpt.com / ai-assistant` sessions. Those figures are for the whole site and do not show which pet-sitting page, if any, received the ChatGPT visits.

GA4 showed no Key events data, while its setup panel still lists “Set up key events” as incomplete. The page code already emits events including `pet_sitting_enquiry_submit` and `pet_sitting_enquiry_success` for boarding, and `home_visits_form_start`, `home_visits_form_submit`, and `home_visits_telegram_click` for home visits. The home-visits submit event fires before the request is confirmed; the code does not send a distinct success event after a successful response. Marking the current submit attempt as a key event would therefore count failed requests as leads.

**Measurement consequence:** GA4 currently cannot give a trustworthy organic-to-enquiry conversion rate for the cluster. Do not use page engagement time or raw form attempts as a proxy for booked work.

## Root causes and confidence

| Finding | Evidence | Confidence |
|---|---|---|
| Low cluster reach is the main SEO constraint | 504 impressions across the filtered cluster; only nine URLs with impressions | High |
| Google has not processed or crawled some localized money pages | URL Inspection statuses plus sitemap last-read dates | High for the inspected URLs; medium as a cluster-wide cause |
| The comparison article has a snippet/query-fit problem | 274 impressions, 1 click, 0.4% CTR, average position 9.7 across RU/EN | High for the observed numbers; medium for the reason |
| Search intent is broader than the local service offer | Visible queries are mostly generic, with a few off-target English intents | Medium; query report is partial |
| GA4 cannot currently measure organic leads reliably | No key events data; home-visits form lacks a success event | High |
| Non-Google LLM visibility is unknown | Only three ChatGPT referral sessions sitewide, no pet-page attribution | High |

## Recommended next actions

### 1. Resolve discovery and indexing first

- In Search Console, resubmit the **current** sitemap index or child sitemap and recheck its last-read date. Prioritize URL Inspection and indexing requests for the SR main page, RU/EN/SR home-visits pages, and localized pricing guides.
- Confirm that important links from the already visible RU/EN main, dogs, cats, and comparison pages are crawlable in rendered HTML and lead to home visits and pricing. Source templates contain cross-service links, but GSC reported no referring page for the inspected home-visits URLs; verify Google sees those links after its next crawl.
- Clean up or replace the obsolete submitted `/sitemap.xml` entry if it is no longer intended to be maintained. Keep the sitemap declared by the current `robots.txt` as the source of truth.

### 2. Use existing impressions before adding more articles

- Review the actual SERP title/snippet and query mix for the RU/EN comparison pages. Test clearer local and service-specific wording there first; the current 0.4% CTR makes this the most measurable snippet opportunity.
- Keep the main dog, cat, home-visits, and pricing pages clearly separated by intent and language. Make Novi Sad/Petrovaradin, the specific service, area, price, and booking steps easy to find in visible copy. Do not broaden into unrelated English “near me” topics just because a few such impressions appear.
- Reuse existing support articles to link contextually into the relevant service page and pricing guide. Expand content only where it answers a real owner question and strengthens a money page.

### 3. Repair lead measurement before judging SEO ROI

- Add a separate home-visits success event only after the enquiry endpoint returns success. Keep `home_visits_form_submit` as an attempt/funnel event.
- Mark successful boarding and home-visits enquiry events as GA4 key events. Preserve `source_page`, locale, and `service_type`; do not send names, phone numbers, exact addresses, or pet-owner message contents to analytics.
- Build a small report by landing page, locale, Google organic sessions, enquiry starts, successful enquiries, and Telegram clicks. Separate all-site ChatGPT referrals from pet-sitting referrals.

### 4. Track LLM visibility with honest limits

- Continue monitoring GSC’s generative AI impressions for this page group. Separately sample a fixed set of RU, EN, and SR prompts in ChatGPT and other target answer engines, recording whether the site is cited and which page is cited.
- Keep the visible facts easy to quote: who provides the care, where, what each service includes, current pricing/area, and how to enquire. Structured data can support this, but it cannot substitute for crawled, indexed, useful page copy.

## Discussion prompts for the SEO review

1. Which language and local-intent queries should be the first growth target, given the current generic query mix and the very small Serbian signal?
2. Should the first content test target the comparison article’s CTR, or should indexing of home-visits/pricing pages take precedence?
3. Which three to five URLs should be submitted for indexing first, and what visible contextual links should connect the existing indexed pages to them?
4. What should count as a qualified enquiry event, and how should ChatGPT/LLM citations be sampled alongside GA4 and GSC?

## Evidence links and notes

- [GSC Performance, `pet-sitting` page filter](https://search.google.com/search-console/performance/search-analytics?resource_id=sc-domain%3Agetmanov.com&num_of_months=3&page=*pet-sitting)
- [GSC Generative AI features, `pet-sitting` page filter](https://search.google.com/search-console/performance/search-analytics/ai?resource_id=sc-domain%3Agetmanov.com&page=*pet-sitting&num_of_months=3)
- [GA4 Google organic search traffic report](https://analytics.google.com/analytics/web/?utm_source=OGB&utm_medium=app&authuser=0#/a273218419p383304139/reports/explorer?params=_u..dateOption%3Dlast90Days&ruid=search-traffic,search-console,search-console-topic&collectionId=search-console&r=search-traffic)
- Local technical context: `src/layouts/BaseLayout.astro`, `src/components/PetSittingPage.astro`, `src/components/HomeVisitsPage.astro`, `src/lib/pet-sitting-seo.mjs`, `astro.config.mjs`, and `public/robots.txt`.

Dashboard totals and query tables can be partial and use different date presets. The conclusions above distinguish observed metrics from explanations that still need validation. This document is an analysis artifact; no changes were published.
