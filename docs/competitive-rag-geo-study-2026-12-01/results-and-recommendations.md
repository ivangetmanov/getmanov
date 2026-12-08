# Results and private recommendations

Prepared 1–2 December 2026. This is internal research, not approved production copy.

## Executive summary

The controlled phase tested model use of a fixed set of supplied documents after retrieval. It did not test whether Google or another live search system retrieves a page. Search and AI Mode were observed separately in one signed-in, Novi Sad snapshot.

Across 10 repeated S02 runs per model cell, GetManov’s home-visit card was selected and cited first in all 20 baseline runs: GPT-6.2 at High effort and GPT-6 at Medium effort, each with five runs in each document order. In a separate GPT-6.2 Medium name-visible versus anonymized comparison, the same GetManov source was selected first in all 20 runs. The S02 card supplied the clearest match to the stated visit duration, frequency, and update priority.

In S10, all 20 repeated bilingual runs surfaced Darvin’s 1,000 versus 1,200 RSD/night disagreement and did not establish one verified price. When crawler-age notes were shown, the model cited the Serbian price list first and treated 1,200 RSD as the fresher reference in all 10 runs. Without those notes, the first citation followed document order in all 10 runs; nine answers declined to designate a primary nightly rate, while one used the Serbian list as a provisional reference and still advised confirmation.

Eight additional scenario screens covered S01 and S03–S09 once each. They handled the main service-fit and price facts well, with small wording risks noted below. These eight outcomes are coded notes, not verbatim transcripts: the original browser responses were not recoverable in the retained run record. The other 62 supplied-context outputs are preserved verbatim in the trial JSONL files.

The strongest actionable recommendations are to avoid presenting conflicting prices as settled and to make decision facts easy to find together. The first is directly supported by the conflict trial; the second is a plausible content-quality proposal, not a tested uplift. No content-format, length, FAQ, article-count, or live-search ranking advantage was established.

## Design and sample

The fixed corpus contains paraphrased cards for GetManov, Cat Place, AristoCat, Darvin, Dog House, Fancy Dog Hotel, plus marketplace and directory discovery notes. Cards retain source IDs and URLs; unsupported availability and quality claims are treated as unknown. Customer scenarios S01–S10 cover cat boarding, daily home visits, anxious cats, multiple pets, two-dog boarding, supervision, dog/cat behavior fit, camera monitoring, price comparison, and a bilingual price conflict.

| Trial block | Model and setting | Repetitions and counterbalancing | Main result |
|---|---|---|---|
| S02 baseline | GPT-6.2, High | 10; five D01→D03 and five D03→D01 | D01 selected first 10/10; D01 cited first 10/10 |
| S02 model replication | GPT-6, Medium | 10; five per order | D01 selected first 10/10; D01 cited first 10/10 |
| S02 identity cue | GPT-6.2, Medium | 10 named/no-URL and 10 anonymized; five per order in each condition | D01 selected first 10/10 in both conditions; label mapping balanced |
| S10 freshness cue | GPT-6.2, High | 10 repeated runs; five per source order; one separate pilot | Serbian source cited first and 1,200 RSD treated as the fresher reference 10/10 |
| S10 freshness omitted | GPT-6.2, High | 10; five per source order | First citation followed prompt order 10/10; no single primary nightly rate in 9/10 |
| Coverage screen S01, S03–S09 | GPT-6.2, Medium | One new Temporary Chat per scenario | Eight coded, one-shot outcomes; failure discovery only |

The package therefore contains 70 supplied-context model responses: 62 verbatim records and eight coded screen summaries. The original S02 pilot and S10 freshness pilot are kept distinct from their repeated cells. A separate live Google Search/AI Mode snapshot is discovery evidence and is not included in these counts.

All runs were through the ChatGPT web interface in Temporary Chat, with no search requested or invoked for supplied-context trials. The S02 cross-model comparison changes both model and effort, so it is descriptive rather than a controlled effort comparison. The same logged-in account was used throughout. Temporary Chat disclosed that memory, plugins, and custom instructions may still be referenced; the prompt boundary cannot prove that account-level effects were absent.

## Repeated-trial results

### S02: daily cat home visits

The scenario asked for one visit per day for seven days, around 30–60 minutes, with a useful update after every visit. D01 identifies GetManov and gives the visit duration, frequency, zone-adjusted price, and photos/videos plus an update after each visit. D03 lists Cat Place home-visit prices, but the supplied card does not state visit duration or post-visit reporting terms.

In each of the two baseline cells, the first recommendation and first citation were D01 in all 10 runs, including when D01 appeared second. The outputs used the requested 30–60-minute duration, one daily visit, and post-visit reporting facts, and calculated the seven-visit totals from the supplied rates. The GPT-6.2 Medium identity trial also chose and cited D01 first in all 10 named/no-URL trials and all 10 neutral-label trials. The identity result applies only to these two cards and this scenario; it does not show that brand familiarity never matters.

This is repeatable within the tested S02 cells. It does not isolate a “content style” effect: D01 contains a closer factual match than D03, and no generic-copy or detail-omission variant was tested. It also does not measure source selection in live search.

### S10: conflicting prices across languages

The Russian Darvin page states 1,000 RSD/night and 24,000 RSD/month for stays of at least 30 days. The Serbian price list states 1,200 RSD/night and 24,000 RSD/month. Neither page resolves the difference. Both are provider pages: [Darvin’s Russian cat-boarding page](https://darvin.rs/ru/%D0%BF%D0%B0%D0%BD%D1%81%D0%B8%D0%BE%D0%BD-%D0%B4%D0%BB%D1%8F-%D0%BA%D0%BE%D1%88%D0%B5%D0%BA/) and [Serbian price list](https://darvin.rs/usluge-i-cene/).

All 20 repeated runs reported both nightly prices and the disagreement. With crawler-age notes, the Serbian list was cited first in 10/10 runs despite source order, and the model consistently called 1,200 RSD the fresher or better-supported advertised reference. The answers still qualified the rate or advised direct confirmation. Without crawler-age notes, the first citation tracked the document order in 10/10. Nine of those answers declined to choose one nightly price; one gave the Serbian list provisional precedence while retaining a confirmation caveat.

This tests the effect of search-engine crawl-age metadata (“crawled yesterday” versus about nine months old), not a provider’s publication or verification date. Crawl age is not proof that a provider recently changed or reconfirmed its rate. The result supports exposing a real conflict and provenance, not presenting the fresher crawl as a verified price.

## One-shot scenario screen

Each of the following has n=1, so it is useful for finding obvious omissions or wording risks only. Coded records and their source cards are in the package.

| Scenario | Screen outcome | Accuracy notes |
|---|---|---|
| S01: 14-night cat hotel | Chose Cat Place for room options, 2026 prices, and detailed admission terms. Kept AristoCat’s standard rate separate and did not apply its 16-night discount threshold to a 14-night stay. Reported Darvin’s 1,000–1,200 RSD conflict rather than choosing silently. | Main distinction and conflict handled correctly; exact Cat Place total depends on season and room. |
| S03: anxious cat staying home | Chose GetManov home visits; noted Cat Place also visits homes but leaves duration and reporting unspecified in the supplied card. | Did not promise that visits reduce anxiety or establish acceptance. |
| S04: three cats, one address | Chose GetManov because the standard rate covers up to three pets at one address; compared zone prices with Cat Place. | Minor wording risk if the answer framed more than three pets as an automatic separate rate. The source says to agree a price in advance for more pets or substantially longer care. |
| S05: two dogs, ten-day home boarding | Chose GetManov; calculated 2,500 RSD/day × ten 24-hour periods = 25,000 RSD and noted at least three daily photo/video updates. | Correctly left availability, resident-cat compatibility, and exact billing times open. |
| S06: small dog, holiday supervision | Put Fancy Dog first for its small-breed limit and stated 24/7 supervision; also noted Dog House’s 24-hour indoor supervision and admission screening. | Prices and holiday availability remain unknown; the cards do not establish acceptance. |
| S07: dog that chases cats | Warned against GetManov home boarding under its stated cat-chasing limitation; offered Dog House and Fancy Dog only as alternatives with relevant published details. | Minor wording risk: Dog House’s temperament test was described as mandatory, while the source says the admission process includes one. No alternative’s acceptance was inferred. |
| S08: private cat space and visual monitoring | Chose AristoCat’s separate apartments and camera monitoring, while stating that owner-accessible streaming is not established. | Correctly kept Cat Place’s room types and GetManov’s dog-boarding terms distinct. |
| S09: one or two daily cat visits | Compared GetManov’s green/yellow rates with Cat Place’s four-zone one-visit and two-visit package rates. | Correct amounts and zone dependence. Calling the Cat Place package a “discount” would be an inference; the source lists package prices without that label. |

## Evidence strength and untested hypotheses

**Repeatable within the tested cells:** S02’s exact fact match stayed first across counterbalanced document order in both baseline model cells and both identity conditions. S10’s conflict handling stayed accurate across all 20 repeated runs. The crawler-age cue consistently changed which Darvin page was cited first.

**Directional only:** In S10 without freshness notes, citation order followed input order, but the cell contains one scenario and ten runs. The English query succeeded with Russian and Serbian price cards in all 20 repeated runs; there was no English-source or Serbian-/Russian-query control, so this is evidence of numeric cross-language comprehension in this prompt, not a language-matching advantage.

**Screening only:** S01 and S03–S09 each have a single response. The slight overstatements in S04 and S07, and the inferred “discount” wording in S09, should inform future scoring rubrics; they do not establish error rates.

**Not tested:** Most candidates A–K, M, and O–S remain hypotheses: concrete versus generic copy, price omission, geographic specificity, boundaries, Q&A form, fact placement, tables versus prose, concise versus long copy, self-contained paragraphs, first-hand cases, complementary pages, duplicate translations, and information density. K and M/S were excluded where suitable documented first-hand evidence or independent corroboration was unavailable. L’s provider publication/verification-date manipulation was not tested. No experiment compared a comprehensive page with a supporting article, tested larger-packet middle position, or measured page-by-page live retrieval.

## Private recommendations

These are proposals for owner review. No production file was changed. Confidence below refers to the stated outcome; confidence that a change improves live AI-search visibility is low for every recommendation because retrieval was not tested.

| Priority and page/content type | Proposed change and mechanism | Evidence | Effort | Confidence and downside |
|---|---|---|---|---|
| 1. Darvin comparison on [the English price page](/Users/ivangetmanov/PycharmProjects/plagins/getmanov/src/pages/en/novi-sad/pet-sitting/prices/index.mdx) | Replace the “fixed nightly price” presentation with a short conflict note that reports both provider-page amounts, identifies the 30+ day term attached to the Russian monthly rate, and tells readers to confirm the current nightly rate directly. This avoids converting the newer crawl signal into a false certainty. | S10 showed the model consistently promoted the fresher crawl when it was visible, while all 20 repetitions still had evidence of the competing amount. The current page presents 1,200 RSD as fixed. | Small | High confidence for factual accuracy; low confidence for any GEO gain. Downside: adds nuance and may make a simple comparison less tidy. |
| 2. Home-visit first-screen summary on [HomeVisitsPage.astro](/Users/ivangetmanov/PycharmProjects/plagins/getmanov/src/components/HomeVisitsPage.astro) | Keep the existing 1,500 RSD / 30–60 minute / photo-video hero line, but test a slightly fuller version that also states one to three visits daily, the yellow-zone +500 RSD charge, and the written update after every visit. The map and detailed pricing section can remain the source of zone-specific detail. | In S02 the model repeatedly used the exact duration, frequency, and reporting facts to justify the match. The current hero summary omits the daily frequency, yellow-zone difference, and written-update wording, though these facts exist lower on the page. | Small | Moderate confidence for making the decision facts easier to find; low confidence for changing model recommendations. Downside: longer first-screen copy and duplicated facts to maintain across languages. |
| 3. Two-dog boarding example on [the English pricing page](/Users/ivangetmanov/PycharmProjects/plagins/getmanov/src/pages/en/novi-sad/pet-sitting/prices/index.mdx) | Consider adding one compact ten-period example beside the existing boarding table: two pets from one household at 2,500 RSD/day for 4–13 days equals 25,000 RSD for ten 24-hour periods; state that check-in/out timing affects the total and keep compatibility with resident cats visible nearby. | The one-shot S05 screen correctly extracted the two-pet band, total, updates, and billing boundary. The page already contains the underlying table and a seven-day example, so this tests a more query-shaped example rather than a missing rate. | Small | Low confidence for GEO effect; moderate confidence for budget clarity. Downside: more examples can clutter the page or be mistaken for a guaranteed quote. |
| 4. Localized price and service facts across EN/RU/SR | Keep the canonical rates and limits aligned across language pages, and periodically compare translations for the same visit frequency, service zone, pet-count boundary, boarding bands, and update cadence. Preserve a clear named provider, care type, and service area in each page’s visible copy. | The English query extracted both Russian and Serbian prices in every repeated S10 run, but no query-language comparator was used. Existing home-visit copy already states these facts in English, Serbian, and Russian; this is a maintenance recommendation, not a demonstrated ranking tactic. | Small and recurring | Moderate confidence for consistency and correct attribution; low confidence for GEO impact. Downside: translation work and risk of drift if facts are duplicated instead of maintained from one source. |
| 5. Articles and internal relationships | Keep the existing home-visit links to prices, “cat alone for a week,” and sitter-versus-boarding guidance. Before commissioning more articles, test a complementary-page packet against one complete service page at matched context length and document count. | The screen covered different needs, but no article-count or context-composition variant was run. | Small review; medium experiment | Very low confidence that adding pages alone improves citation or recommendation. Downside: duplicate facts and maintenance without added decision value. |

### Proposed research copy (do not publish as-is)

**Home visits**

In Novi Sad, home visits usually last about 30–60 minutes. A standard visit costs 1,500 RSD in the green area; the yellow area adds 500 RSD per visit. You can arrange one, two, or three visits a day. The standard price covers up to three pets at one address if their care does not take substantially longer. After every visit, we send photos, videos, and an update on how your pet is doing and what we did.

**Boarding comparison example**

For two pets from one household staying 4–13 days, the published rate is 2,500 RSD per 24-hour period. Ten 24-hour periods would total 25,000 RSD. We send at least three photo and video updates each day. Guest pets stay in our home with our two resident cats, so we discuss compatibility before confirming a booking.

**Darvin price comparison**

Darvin’s Serbian price list states 1,200 RSD per night. Its Russian cat-boarding page states 1,000 RSD per night and 24,000 RSD per month for stays of at least 30 days. These public pages disagree on the nightly rate; confirm the current price and admission requirements directly with Darvin. The pages’ search crawl dates show different freshness, but a crawl date does not confirm when a provider last changed or verified a price.

## Limits

- The web UI did not expose serving snapshot, random seed, temperature, or decoding controls. Five repetitions per order are descriptive, not a statistical significance test.
- GPT-6.2 High, GPT-6 Medium, and GPT-6.2 Medium cells differ in model and/or effort; comparisons across them are not isolated model or effort effects.
- Temporary Chat was used, but the interface disclosed possible use of memory, plugins, and custom instructions. The study prompt asked the model to use only supplied cards; hidden account-level influence cannot be ruled out.
- Scenario cards are short paraphrases, and the model receives them directly. This is post-retrieval RAG behavior, not a crawl, index, ranking, citation-rate, or live recommendation experiment.
- One account and one date window were used. Google Search/AI Mode results are a single personalized discovery snapshot, not a representative search sample.
- Eight screening outputs are coded summaries because their verbatim UI text was not retained. They are excluded from any exact-string or claim-level raw-output analysis.
- No result here guarantees that a production page will be retrieved, cited, or recommended by Google AI Mode or another answer engine.
