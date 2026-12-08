# Pet-sitting crawl and internal-authority research

**Research date:** 25 November 2026  
**Scope:** The 27 RU/EN/SR pet-sitting URLs on getmanov.com; Google Search Console crawl/link reports; rendered HTML links from the local production build. This is a private research artifact. No site or Search Console settings were changed during this pass.

## Findings

Google is crawling the domain, and the pet-sitting cluster appears in actual crawl examples. The available Crawl Stats report does not expose exact crawl frequency per section or URL. It shows 805 total requests across the whole property in the 90-day report, including page resources and repeat requests, with only 3% of requests classified as discovery and 97% as refresh. For a 27-URL cluster, this is evidence to monitor discovery and prioritization, not evidence of crawl-budget exhaustion.

The local rendered HTML has no pet-sitting orphans: all 27 localized pages have at least one ordinary anchor link. However, the homepage directly links only to the Russian main page. English and Serbian pages sit one or more clicks deeper. Search Console's own internal-link report snapshot listed only the RU main pet-sitting page among its reported targets. That report can lag or omit links, so the absence of the other URLs there is not proof that they are unlinked.

The highest-value internal-link change to investigate is a contextual homepage service card that links directly to the EN and SR main pages as well as RU. It would reduce their homepage click depth from 2 to 1 for EN/SR main pages and from 3 to 2 for their main service and money pages. Existing contextual links within the cluster are already useful and should be preserved.

## Search Console Crawl Stats

Source: [GSC Crawl Stats](https://search.google.com/search-console/settings/crawl-stats?resource_id=sc-domain%3Agetmanov.com), last updated 23 November 2026. The 90-day view is domain-wide.

| Metric | Observed value | Scope and interpretation |
|---|---:|---|
| Total requests | 805 | Whole property; includes resource fetches and repeated requests, not 805 unique pages |
| Download size | 14.9 MB | Whole property |
| Average response time | 280 ms | Whole property |
| Main hostname getmanov.com | 779 requests; 286 ms | Host status: “Problems in the past” |
| www.getmanov.com | 26 requests | Host status: “No problems” |
| Main-host responses | 74% 200, 18% 404, 7% 301, each robots-unavailable and 5xx below 1% | Counts from response-code breakdown; percentages rounded |
| Crawl purpose | 97% refresh, 3% discovery | Whole-property requests; not pet-section-specific |
| File types | HTML 36%, images 19%, JS 15%, other 7%, CSS 5% | Whole-property requests; remaining categories not included here |
| Googlebot types | Smartphone 51%, page resource 20%, image 11%, desktop 8%, other agent 8% | Whole-property requests; remaining categories not included here |

The chart showed short-lived daily spikes around late August and late October/early November, with most days at low single digits or low teens. This is a visual reading of the chart, not a calculated daily series. The report did not expose a pet-sitting-only request trend.

Clicking the main-host 404 response showed 142 requests, including non-pet paths such as /en/ and /taekwondo, plus Apple association files and a legacy note path. That shows why the aggregate 18% 404 share must not be interpreted as pet-sitting errors. No pet-sitting 404 was established by the available evidence.

The representative successful-URL examples included RU/EN main, dogs, cats, comparison, preparation guides, and RU home-visits paths. Latest pet URL visible in the sample was the EN cats page on 22 November. The example list is not exhaustive: Google states that Crawl Stats example URLs are representative and absence from the sample does not mean a URL was not crawled. It also states that sites with fewer than 1,000 pages generally do not need this level of crawl-budget analysis. See [Crawl Stats report guidance](https://support.google.com/webmasters/answer/9679690) and [Google crawl-budget guidance](https://developers.google.com/crawling/docs/crawl-budget).

**Conclusion:** The cluster is present in Google crawl examples; no exact crawl frequency can be inferred for individual pages or the cluster. The main questions are whether priority localized URLs have been discovered/crawled since the 24 November submissions, and whether Google chooses to index them. Do not label the situation a crawl-budget problem.

## URL-level evidence and indexing context

The prior private GSC RCA recorded 27 current sitemap URLs, with the current sitemap index and child sitemap submitted successfully. On 24 November, URL Inspection reported RU and EN home-visits pages as discovered but not yet crawled, SR home-visits and main pages as unknown to Google, and RU prices as unknown. The following P0 session accepted indexing requests for RU/EN/SR home visits, SR main/dog/cat pages, RU/EN/SR prices, EN cat-alone, and EN dog-preparation. A request is a crawl-queue submission, not an indexing promise. Those submissions were after the Crawl Stats report's 23 November update, so the 90-day aggregate does not measure their result.

The 200-response examples contain successful fetches of several pet-sitting pages. URL-level facts must remain separate from the whole-domain crawl totals above. No current URL-level error for a pet-sitting page was verified in this research pass.

## Internal links and click depth

Method: parsed ordinary anchor links in the local rendered HTML build (dist, built 24 November) and calculated shortest link depth from the root homepage. Counts below are the number of distinct source pages in that HTML graph linking to a destination. They are not Search Console PageRank or authority scores.

| Destination page group | RU incoming sources / depth | EN incoming sources / depth | SR incoming sources / depth |
|---|---:|---:|---:|
| Main pet-sitting page | 12 / 1 | 11 / 2 | 11 / 2 |
| Dog boarding | 11 / 2 | 11 / 3 | 11 / 3 |
| Cat boarding | 11 / 2 | 11 / 3 | 11 / 3 |
| Home visits | 11 / 2 | 11 / 3 | 11 / 3 |
| Pet sitter vs boarding | 11 / 2 | 11 / 3 | 11 / 3 |
| Prices | 9 / 2 | 9 / 3 | 9 / 3 |
| Prepare cat for boarding | 9 / 2 | 9 / 3 | 9 / 3 |
| Prepare dog for boarding | 9 / 2 | 9 / 3 | 9 / 3 |
| Can a cat stay alone for a week | 9 / 3 | 9 / 4 | 9 / 4 |

All 27 URLs were reachable through ordinary HTML anchors in the build. No orphans were found. Most links come from sibling/service navigation, localized alternatives, and relevant cross-links among service pages and support guides. The homepage's single local-service card links only to /ru/novi-sad/pet-sitting/. The EN/SR language switches provide additional paths, but do not place the localized main page at depth one.

Google Search Console's Links report showed 176 internal links and 14 destination pages in its displayed table. The RU main page had 5 links in that report; no other pet URL was shown. The external report showed 16 links total, with the homepage receiving 15 and a B2B case-study page 1; no pet URL appeared among the reported externally linked pages. Top source domains included chrome-stats.com (5) and spravka-region.ru (5), with smaller counts from extpose.com, google.com, and klc.it. These are GSC report signals, not a complete backlink index and not evidence that each link is relevant or valuable. [GSC Links report](https://search.google.com/search-console/links?resource_id=sc-domain%3Agetmanov.com).

## Search performance as an observable signal

The 23 August–22 November 2026 GSC page-filter snapshot recorded 504 impressions and 27 clicks across the cluster (5.4% CTR, average position 10.5). Nine URLs had reported impressions. These are search outcomes, not direct PageRank measurements.

| URL | Clicks | Impressions | CTR | Average position |
|---|---:|---:|---:|---:|
| /ru/novi-sad/pet-sitting/dogs/ | 8 | 36 | 22.22% | 21.89 |
| /en/novi-sad/pet-sitting/ | 6 | 57 | 10.53% | 9.68 |
| /ru/novi-sad/pet-sitting/ | 5 | 31 | 16.13% | 10.06 |
| /en/novi-sad/pet-sitting/cats/ | 3 | 62 | 4.84% | 7.81 |
| /ru/novi-sad/pet-sitting/cats/ | 3 | 10 | 30.00% | 6.20 |
| /en/novi-sad/pet-sitting/dogs/ | 1 | 25 | 4.00% | 11.16 |
| /ru/novi-sad/pet-sitting/pet-sitter-vs-boarding/ | 1 | 215 | 0.47% | 9.31 |
| /en/novi-sad/pet-sitting/pet-sitter-vs-boarding/ | 0 | 59 | 0% | 11.17 |
| /en/novi-sad/pet-sitting/prepare-cat-for-boarding/ | 0 | 9 | 0% | 18.33 |

The combined 274 impressions and 1 click for comparison-page variants are the most measurable snippet/query-fit opportunity. The low-volume page CTRs should not be treated as stable benchmarks.

Google Search's generative-AI features report counted 66 cluster impressions during the same period, mainly on comparison, cat, main, and dog pages. This is an early Google Search AI signal; it is not a measure of ChatGPT or other assistant citations. Sitewide GA4's prior snapshot attributed 2 of 31 pet-sitting sessions to chatgpt.com / ai-assistant, both landing on EN home visits. That is referral attribution only, not a total measure of LLM visibility.

## Concrete internal-link recommendations

| Source | Destination | Suggested placement and anchor | Why appropriate | Expected benefit | Effort |
|---|---|---|---|---|---|
| https://getmanov.com/ | https://getmanov.com/en/novi-sad/pet-sitting/ | Add an EN destination to the existing local-service card or its language selector; anchor: “Home pet boarding in Novi Sad” | The card already describes local pet care and currently points only to RU | One fewer click to EN main; stronger first-party audience routing and direct discovery | Low |
| https://getmanov.com/ | https://getmanov.com/sr/novi-sad/pet-sitting/ | Same card/selector; anchor: “Čuvanje ljubimaca u Novom Sadu” | Same local-service context for Serbian readers | One fewer click to SR main; clearer Serbian entry route | Low |
| https://getmanov.com/ru/novi-sad/pet-sitting/ | https://getmanov.com/ru/novi-sad/pet-sitting/home-visits/ | Keep the current contextual home-visits link prominent near service choice/pricing; anchor: “Выезды к питомцу домой” | It is a direct alternative to home boarding when the animal stays in its own home | Reinforces the service distinction and reaches the home-visits money page | Already present; preserve |
| https://getmanov.com/en/novi-sad/pet-sitting/can-cat-stay-alone-for-a-week/ | https://getmanov.com/en/novi-sad/pet-sitting/home-visits/ | Preserve the in-context link in the “leave the cat at home” discussion; anchor: “home visits for cats in Novi Sad” | Directly answers the article's main decision and matches the target service | Supports conversion and the relevant home-visits URL | Already present; preserve |
| https://getmanov.com/en/novi-sad/pet-sitting/home-visits/ | https://getmanov.com/en/novi-sad/pet-sitting/prices/ | Keep the visible guide link to visit prices; anchor: “How much do in-home pet-sitting visits cost in Novi Sad?” | Answers the likely follow-up before enquiry | Improves helpful navigation and reinforces price intent | Already present; preserve |

Do not add pet links to unrelated B2B or SEO articles simply to increase link counts. Google's guidance asks for crawlable anchors and descriptive context, not keyword-stuffed anchors: [Link best practices](https://developers.google.com/search/docs/crawling-indexing/links-crawlable).

## Domain architecture

**Recommendation: remain on getmanov.com and improve the current section's prominence.** Evidence against a domain-level suppression hypothesis: 9 pet URLs earned impressions; RU/EN main, dog, and cat pages rank and receive clicks; the cluster was fetched in crawl examples; Google Search AI reported 66 impressions; and the cluster has a separate localized URL structure and contextual navigation. The cluster remains small and has limited external links concentrated on its landing pages, which is a more directly supported growth constraint than the domain covering multiple topics.

A separate domain would divide the existing 27 URLs, current site data, internal links, and limited external signals, and would require migration work. No evidence in the reviewed reports supports a migration as an SEO remedy. Revisit only if the pet service becomes an independently branded, operational business with a stable local customer base and a reason for customers to use a dedicated brand. That is a business/brand decision, not an SEO fix demonstrated by the current data.

## Important freshness gate before promotion

The final current product rules supplied earlier in this project specify one standard service area/pricing approach, 1–2 pets included, a standalone dog walk, and an “ask first” boundary outside the normal area. The live EN home-visits page read on 25 November still displays green/yellow price zones (+500 RSD), says the standard price covers up to three pets, and does not display a separate standalone dog-walk offer. The private source config also still contains the older zone/quantity rules. Resolve this fact mismatch before reusing page details in a listing, new content, or external campaign. It is a content/conversion accuracy issue, not an indexing defect.

## Sources and limitations

- Private GSC evidence: docs/pet-sitting-search-visibility-rca-2026-11-24.md and docs/pet-sitting-search-visibility-p0-2026-11-24.md. These account-specific files remain private.
- [Live EN home-visits page](https://getmanov.com/en/novi-sad/pet-sitting/home-visits/) read 25 November 2026.
- [Google Crawl Stats report help](https://support.google.com/webmasters/answer/9679690).
- [Google crawl-budget documentation](https://developers.google.com/crawling/docs/crawl-budget).
- [Google link best practices](https://developers.google.com/search/docs/crawling-indexing/links-crawlable).
- [Google AI features and your website](https://developers.google.com/search/docs/appearance/ai-features).

The HTML graph was measured from the local build and the Crawl Stats/Links evidence came from Search Console. Neither can reveal Google's full ranking signals or external link graph. The Crawl Stats example table is explicitly representative rather than complete.
