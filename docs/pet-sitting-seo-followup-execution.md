# Pet-sitting SEO follow-up execution

**Review date:** 25 November 2026  
**Scope:** Approved homepage localization links, GSC recheck, and Crawl Stats 404 investigation for getmanov.com. Account-specific evidence is private. No service conditions, commercial page copy, SEO/schema architecture, redirects or routes were changed in this pass.

## Homepage locale links

The existing homepage pet-sitting card already linked to the RU main page. The implementation in `src/pages/index.astro` preserves that link and adds ordinary crawlable HTML links beside it to:

- EN: https://getmanov.com/en/novi-sad/pet-sitting/
- SR: https://getmanov.com/sr/novi-sad/pet-sitting/

The presentation remains within the existing card and uses compact “English” and “Srpski” links. No new section or page was added. Production verification is recorded below after deployment.

## GSC URL Inspection: all 27 URLs

Current snapshot from the Search Console domain property `sc-domain:getmanov.com`, inspected 25 November 2026. “Indexed” means URL Inspection reported “URL is on Google” and “Page is indexed” at review time. Status is a snapshot and can change.

| Locale | Page | Current path | 25 Nov status |
|---|---|---|---|
| EN | Main | /en/novi-sad/pet-sitting/ | Indexed |
| EN | Cat alone during travel | /en/novi-sad/pet-sitting/can-cat-stay-alone-for-a-week/ | Indexed |
| EN | Cats | /en/novi-sad/pet-sitting/cats/ | Indexed |
| EN | Dogs | /en/novi-sad/pet-sitting/dogs/ | Indexed |
| EN | Home visits | /en/novi-sad/pet-sitting/home-visits/ | Indexed |
| EN | Sitter versus boarding | /en/novi-sad/pet-sitting/pet-sitter-vs-boarding/ | Indexed |
| EN | Prepare cat for boarding | /en/novi-sad/pet-sitting/prepare-cat-for-boarding/ | Indexed |
| EN | Prepare dog for boarding | /en/novi-sad/pet-sitting/prepare-dog-for-boarding/ | Indexed |
| EN | Prices | /en/novi-sad/pet-sitting/prices/ | Indexed |
| RU | Main | /ru/novi-sad/pet-sitting/ | Indexed |
| RU | Cat alone during travel | /ru/novi-sad/pet-sitting/can-cat-stay-alone-for-a-week/ | Indexed |
| RU | Cats | /ru/novi-sad/pet-sitting/cats/ | Indexed |
| RU | Dogs | /ru/novi-sad/pet-sitting/dogs/ | Indexed |
| RU | Home visits | /ru/novi-sad/pet-sitting/home-visits/ | Indexed |
| RU | Sitter versus boarding | /ru/novi-sad/pet-sitting/pet-sitter-vs-boarding/ | Indexed |
| RU | Prepare cat for boarding | /ru/novi-sad/pet-sitting/prepare-cat-for-boarding/ | Indexed during this recheck |
| RU | Prepare dog for boarding | /ru/novi-sad/pet-sitting/prepare-dog-for-boarding/ | Crawled — currently not indexed |
| RU | Prices | /ru/novi-sad/pet-sitting/prices/ | Indexed |
| SR | Main | /sr/novi-sad/pet-sitting/ | Indexed |
| SR | Cat alone during travel | /sr/novi-sad/pet-sitting/can-cat-stay-alone-for-a-week/ | Indexed |
| SR | Cats | /sr/novi-sad/pet-sitting/cats/ | Indexed |
| SR | Dogs | /sr/novi-sad/pet-sitting/dogs/ | Indexed |
| SR | Home visits | /sr/novi-sad/pet-sitting/home-visits/ | Indexed |
| SR | Sitter versus boarding | /sr/novi-sad/pet-sitting/pet-sitter-vs-boarding/ | Indexed |
| SR | Prepare cat for boarding | /sr/novi-sad/pet-sitting/prepare-cat-for-boarding/ | Not indexed; sitemap detected, no crawl recorded |
| SR | Prepare dog for boarding | /sr/novi-sad/pet-sitting/prepare-dog-for-boarding/ | URL unknown to Google; no sitemap/referring page or crawl reported |
| SR | Prices | /sr/novi-sad/pet-sitting/prices/ | Indexed |

**Current total:** 24 indexed; 3 not indexed. The remaining URLs are three localized preparation guides, not core service pages.

### Change since the 24 November P0 snapshot

The earlier report showed only nine URLs indexed at its inspection snapshot. By this recheck, 15 additional URLs were reported indexed. Changes include all EN guides/prices and home visits; RU cat-alone, home visits, preparation-cat and prices; and seven SR pages. The currently indexed count is 24/27. Google processed more of the current localized cluster between snapshots, but the evidence does not establish that any one indexing request caused a particular URL to be indexed.

The RU dog-preparation page remains “Crawled — currently not indexed.” Its last reported crawl was 29 August 2026, 21:35:55; Googlebot smartphone crawl allowed, page fetch successful, indexing allowed, and the user-declared canonical matched the RU URL. The SR cat-preparation URL is now detected through the active sitemap but has no crawl recorded. The SR dog-preparation URL still reports unknown to Google and no detected referring sitemap/page in URL Inspection, despite its presence in the currently served child sitemap. This may reflect processing/reporting lag; no technical block was established.

### Indexing requests and live tests

- The 24 November P0 report documents 11 accepted requests, plus one request rejected because the daily quota was exhausted. The full list is in [pet-sitting-search-visibility-p0-2026-11-24.md](pet-sitting-search-visibility-p0-2026-11-24.md).
- On this pass, Google accepted one additional request for RU prepare-cat-for-boarding into its priority crawl queue. A later inspection reported that URL indexed. The timing is noted; it is not proof the request caused indexing.
- The next request, for SR prepare-cat-for-boarding, returned a “Quota exceeded” message. Google said to try again tomorrow. No further requests were submitted after that response.
- RU prepare-dog and SR prepare-dog remain unsubmitted in this pass because the quota had been reached. Do not repeatedly resubmit unchanged indexed URLs. An accepted queue request is not a guarantee of crawling or indexing.
- Separate Live URL Tests for EN and SR home-visits pages were both performed on 25 November. Both returned “URL is available to Google” and “Page can be indexed”; each reported one valid Breadcrumbs item.

### Sitemap state

| Submitted sitemap | Submitted | Last read | Status | Discovered pages |
|---|---|---|---|---:|
| https://getmanov.com/sitemap-index.xml | 24 Nov 2026 | 24 Nov 2026 | Success | 67 |
| https://getmanov.com/sitemap-0.xml | 1 Sept 2026 | 25 Nov 2026 | Success | 67 |
| https://getmanov.com/taekwondo/sitemap.xml | 8 Sept 2022 | Not reported | Couldn't fetch | 0 |

The active child sitemap contains the 27 localized pet-sitting URLs. The older Taekwondo sitemap submission is a legacy failed entry; it is not the active sitemap index. No sitemap change was made during this work.

## Crawl Stats: investigation of 404 responses

The Crawl Stats report was last updated **23 November 2026**. It showed **805 total crawl requests**, with **18% Not found (404)**. The 404 drill-down showed a 142-request summary card and 146 example rows across 14 distinct URLs; the GSC display totals differ slightly, so the examples are treated as a sample rather than a complete inventory. The sample dates below are copied from GSC; GSC showed local-formatted timestamps and the report does not establish a source/referrer for each request.

On 25 November, a direct GET check of each of the 14 sampled URL strings returned HTTP 404 with no redirect. None of the sampled paths is a pet-sitting URL.

### Common relationship checks for all 14 samples

- **Internal links:** GSC Links reported 176 internal links and listed 14 linked target pages. None of these 14 sampled 404 paths appeared in that target list. The current site source contains no exact in-scope link to these paths; the exception is the explicit Taekwondo retirement rule. GSC link reports can lag and are not a full historical backlink audit.
- **Sitemap:** exact `<loc>` checks against the current public `sitemap-0.xml` found none of the 14 sampled 404 paths. English pet pages under `/en/novi-sad/...` are in the sitemap; the root `/en/` is not an exact sitemap entry.
- **External links:** GSC's External links report showed 16 total links; its displayed top linked-page rows were only the homepage (15) and `/case-studies/seo-case-b2b/` (1). No sampled 404 URL appeared there. This is only the visible GSC Links evidence, not proof no third-party URL has ever linked to a sample.
- **Current response:** each row was checked with a direct HTTP GET on 25 November 2026. Every row returned 404 and no redirect. GSC crawl timestamps are historical observations from August–November, not today's response.

### Sampled URL inventory

| Exact URL | GSC 404 examples (oldest–newest; count) | Prior validity / likely type | Assessment and proposed correction |
|---|---|---|---|
| https://getmanov.com/taekwondo | 28 Aug–20 Nov 2026; 16 | Confirmed retired content: an archived page remains in `archive/retired-pages/taekwondo/`; `public/_redirects` explicitly returns a 404 for this path and variants. | Intentional retirement; current 404 matches the explicit rule and the goal of removing the page from Search. No redirect or change proposed. |
| https://getmanov.com/apple-app-site-association | 15–16 Nov 2026; 2 | No file or route found in the current source. This is an Apple app-association filename, but no associated app/domain-link requirement was established. | 404 is expected unless an app integration requires the file. No correction proposed without that product requirement. |
| https://getmanov.com/.well-known/apple-app-site-association | 15–16 Nov 2026; 3 | Same as above; no current source file/route. | 404 is expected absent an app-association requirement. No correction proposed. |
| https://getmanov.com/notes/b2b-seo-agency/ | 29 Oct–15 Nov 2026; 3 | Prior article content is preserved in the non-routed `src/pages__backup_before_cleanup/notes/b2b-seo-agency/` directory. | Old page now absent from live routes; no internal/sitemap/backlink signal in the checked reports. No action proposed unless owner review finds valuable historical traffic or links. |
| https://getmanov.com/en/ | 6 Sept–12 Nov 2026; 14 | No standalone locale-root route was found; current English pages are nested below `/en/novi-sad/pet-sitting/`. | Invalid/unsupported root locale path on the current site. It is not an exact sitemap entry. Keep 404 unless an English homepage is intentionally planned. |
| https://getmanov.com/index.php?page=furniture&section=90&pagenum=2 | 7 Nov 2026; 1 | Query-string path resembles a legacy CMS/page parameter; no matching route, internal link, sitemap entry or historical source was found. | Likely a bot-generated or obsolete non-existent path, but the source cannot be proved from this sample. No correction proposed. |
| https://getmanov.com/asset/upload/d8a82715e798d7311c6974395fd8986a.mp4 | 28 Sept–14 Oct 2026; 2 | The exact asset is absent from current source/assets and no current content reference was found. The exact historical origin could not be established. | Missing legacy/unknown media path; no current use or sitemap listing. No replacement or redirect proposed without evidence the asset should remain available. |
| https://getmanov.com/notes/b2b-seo-technical/ | 14 Sept–7 Oct 2026; 21 | Prior article content is preserved in non-routed `src/pages__backup_before_cleanup/notes/b2b-seo-technical/`. | Old article is not a current route; no relevant internal/sitemap/backlink evidence in reports. No action proposed absent URL-level value evidence. |
| https://getmanov.com/notes/seo-b2b-2024/ | 14 Sept–3 Oct 2026; 7 | Prior article content is preserved in non-routed `src/pages__backup_before_cleanup/notes/seo-b2b-2024/`. | Old article is not a current route. Do not guess a replacement URL or redirect. Review only if historical traffic/backlinks justify it. |
| https://getmanov.com/notes/b2b-seo-kpi/ | 10 Sept–2 Oct 2026; 19 | Prior article content is preserved in non-routed `src/pages__backup_before_cleanup/notes/b2b-seo-kpi/`. | Old article is not a current route; no checked link/sitemap signal. No action proposed absent value evidence. |
| https://getmanov.com/projects/ | 14 Sept–1 Oct 2026; 15 | Prior projects-page source is preserved in `src/pages__backup_before_cleanup/projects/`; current case-study routes are separate. | Retired route; a link to `/case-studies/` might be relevant only if historical link/traffic data support it. No redirect proposed in this investigation. |
| https://getmanov.com/notes/b2b-seo-audit/ | 10 Sept–30 Sept 2026; 19 | Prior article content is preserved in non-routed `src/pages__backup_before_cleanup/notes/b2b-seo-audit/`. | Old article is not a current route; no checked link/sitemap evidence. No action proposed absent value evidence. |
| https://getmanov.com/notes/export-long-chats-without-losing-context/ | 24–25 Sept 2026; 3 | No exact current or archived route was found. A different current article uses the slug `export-long-chatgpt-chats`; topic similarity alone does not establish equivalence. | Exact path is unknown/non-current. Do not redirect to a merely similar article without confirming historical intent or links. |
| https://getmanov.com/notes/b2b-seo-branding/ | 4–23 Sept 2026; 20 | Prior article content is preserved in non-routed `src/pages__backup_before_cleanup/notes/b2b-seo-branding/`. | Old article is not a current route; no checked link/sitemap evidence. No action proposed absent value evidence. |

The archived B2B articles and old projects page were found in the repository's explicitly non-routed backup directory; their original content existed, but that does not establish current traffic or justify a redirect. The exact legacy CMS and media paths had no matching current source. No representative Crawl Stats URL was assumed to represent all 404s.

### Pet-sitting impact and follow-up

No pet-sitting route appears among the 14 sampled 404 paths. All 27 pet-sitting URLs are present in the active public child sitemap; the GSC 404 samples therefore do not identify an observed break in the pet-sitting cluster. The aggregate 18% applies to the domain's crawl mix, including retired B2B content, unsupported locale-root requests, missing metadata/media paths and a query-string URL. It should not be described as an 18% pet-sitting error rate.

No redirect, route, page-removal, static-asset or business-condition change was made. If the owner wants a later 404 cleanup, the useful next evidence would be URL-specific historical organic traffic and direct external-link targets for the old note/project paths; the current top-links report does not show them.

## Verification and deployment

- `npm run verify` passed on 25 November 2026. The Astro build generated 67 pages; the internal-link/image check passed for 68 pages; analytics checks passed for 59 requested public pages; pet-calendar, pet-enquiry, pet-article, pet-SEO and RU/EN/SR pricing-guide checks passed.
- `git diff --check` passed before commit. Commit `e42b04e` (`fix(home): link all pet-sitting locales`) was pushed to `origin/main`.
- Production homepage returned HTTP 200 after deployment. Its server-rendered HTML contains exactly one direct anchor each to `/ru/novi-sad/pet-sitting/`, `/en/novi-sad/pet-sitting/`, and `/sr/novi-sad/pet-sitting/`.
- Only the approved homepage source change will be pushed. This research and account-specific GSC evidence remain private workspace files and are not included in the deployment commit.
