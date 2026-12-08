# AI-search and recommendation baseline for GetManov pet sitting

**Collection date:** 1 December 2026 (Europe/Belgrade)  
**Scope:** getmanov.com pet-sitting and home-visits cluster; private research only.  
**Status:** no website, metadata, structured data, route, analytics, or production change was made. No API credits or subscriptions were used.

## Executive summary

1. **Production is RU/EN/SR only.** The live sitemap contains 27 pet-sitting URLs, nine per language. HU, UK, and DE pet-sitting main routes return HTTP 404 and are absent from the live sitemap; the working tree contains newer, uncommitted code, which is not evidence of a production launch.
2. **Search Console shows some AI-feature exposure, but low volume.** Across 30 Aug–29 Nov 2026, the GSC Generative AI report page table showed 6 clicks and 92 impressions over 18 pet-sitting URLs. It covers Google AI Overviews and AI Mode, not Gemini app or Search Labs. Page-indexing diagnostics separately identify three pet support guides not indexed.
3. **Google AI Mode surfaced GetManov in multiple languages.** In 17 exploratory query-runs across two intents, GetManov was cited in 8/17 (47%), explicitly named as an option/recommendation in 5/17 (29%), and first in an explicit recommendation in 2/17 (12%). These are **query-run incidence rates**, not market share, ranking positions, or stable probabilities. The test session was signed in, one query was repeated heavily, and answer variance was observed.
4. **Cross-language retrieval is already visible.** The UK query cited the RU main page twice; a DE query cited the EN cats page once. That is 3 cross-language site citations among 17 runs (18%), or 3/8 of runs with a GetManov citation (38%). HU query-runs did not cite the site; no HU URL is live.
5. **Home-visits visibility is uneven by language.** A matched dog-home-visit/walk prompt cited and led with GetManov in EN, but did not cite it in RU, SR, or HU. Those three answers primarily surfaced local directories, marketplaces, ads, and other providers.
6. **The answers are not consistently fact-safe.** One EN answer got current GetManov walk/no-walk prices right, but incorrectly implied Petrovaradin may incur a travel surcharge. RU/SR/HU outputs quoted unrepresentative-looking citywide ranges and made broad claims that sitters generally send photos after every visit. Other responses included unsupported “cage-free” or app-camera claims and a real conflict between Darvin’s Russian and Serbian prices.
7. **Consumer/API limits matter.** Google AI Mode, ChatGPT Search, and Gemini consumer UIs did not expose raw generated subqueries. Perplexity and Copilot reached sign-in gates; Bing Webmaster Tools’ AI Performance property report was inaccessible. No missing citation is treated as evidence that the page was not retrieved.

The owner-supplied context of Google- and Perplexity-attributed enquiries, ChatGPT referral sessions, and past first-place recommendations is retained as prior anecdotal evidence, not recounted as a new independently measured result.

## 1. Live production and indexing baseline

### Published locale coverage

The current production `sitemap-0.xml` contains 67 URLs, of which 27 are pet-sitting pages: 9 RU, 9 EN, 9 SR. The sitemap index was successful in GSC, last read 30 Nov 2026. Direct checks on 1 Dec returned HTTP 404 for `/hu/novi-sad/pet-sitting/`, `/uk/novi-sad/pet-sitting/`, and `/de/novi-sad/pet-sitting/`. Those pages were not present in the sitemap. The six-language configuration visible in the local working tree is uncommitted and has not been counted as production coverage.

### Google Search Console

- **Ordinary Search performance, all getmanov.com pages:** 30 Aug–29 Nov 2026: 391 clicks, 53.2k impressions, 0.7% CTR, average position 7.8. This is domain-wide and must not be attributed to the pet cluster.
- **Generative AI features report, all site pages:** same period: chart showed 140 clicks, 14.3k impressions, 1% CTR. GSC’s new report covers AI Overviews and AI Mode; it excludes Gemini app and Search Labs. Latest data may be preliminary, and GSC notes that chart and page-table totals can differ because aggregation differs.
- **Pet-sitting page table:** 18 rows with visible impressions summed to 6 clicks and 92 impressions. The page-level figures are in [`gsc-ai-feature-pages.csv`](./gsc-ai-feature-pages.csv); 9 other sitemap URLs were not present in the non-zero page table. A zero here means no row/impression in that report view, not no organic visibility in all Google Search.
- **Indexing, report updated 27 Nov:** property-wide 60 indexed, 25 not indexed, five reason groups. Three pet URLs are specifically in non-indexed groups: RU `prepare-dog-for-boarding` is “Crawled - currently not indexed”; SR `prepare-cat-for-boarding` and `prepare-dog-for-boarding` are “Discovered - currently not indexed.” The other unindexed URLs were not classified as pet issues.

### Current live visit facts used for claim checking

The public EN [home-visits page](https://getmanov.com/en/novi-sad/pet-sitting/home-visits/) returned HTTP 200 and currently says: around 30–60 minutes; base visit 1,500 RSD; an approximately 30-minute dog walk 2,000 RSD; base/green price 1,500 RSD, yellow/extended area +500 RSD per visit, and an outside-area price checked individually; one, two, or three visits per day; minimum one visit; up to three pets at one address at the standard price, with advance agreement if care takes substantially more time; familiar medication according to instructions; and photos/video plus an update after every visit. The user’s earlier confirmed locality rule identifies Petrovaradin as Zone 1. The current public page displays green/yellow areas and an interactive map but does not publish neighborhood boundaries. These live facts supersede older provisional price/frequency text from earlier project turns for this production audit.

## 2. Platform architecture and observable behavior

Read [`architecture-and-methods.md`](./architecture-and-methods.md) for the evidence-labelled platform matrix and primary sources. The short version:

- **ChatGPT Search:** OpenAI documents prompt rewriting into one or more targeted queries and additional searches after results; Memory and general IP-derived location can influence the flow. Consumer UI showed web search and citations, not query rewrites. The Responses API may expose search-action queries and sources, but it is a separate paid surface, and was not called.
- **Google AI Mode/Overviews:** Google documents query fan-out for some prompts, grounding in Search systems, and the need for normal indexing/snippet eligibility; no special GEO markup. Consumer UI exposed answer/source cards/local results, not raw fan-out. Its GSC AI report is limited to Overviews and AI Mode.
- **Gemini app/API:** consumer search was used once with Search explicitly enabled; source links were visible, raw queries were not. Gemini API grounding can expose query/tool steps but was not used.
- **Perplexity:** the public UI hit a sign-in gate. Official APIs differ: Search API gives ranked results without a generated response, while the Agent API produces answer/search steps and is paid. The deprecated Sonar endpoint is not treated as current consumer behavior.
- **Copilot/Bing:** public Copilot reached sign-in. Bing Webmaster Tools’ AI Performance preview can show citation trends/URLs and sampled grounding queries; those counts are not rankings, and the property view was unavailable.

Public documents do not disclose enough to independently reconstruct candidate retrieval, semantic ranking/reranking, passage selection, entity resolution, citation ordering, or recommendation logic. Therefore the report distinguishes **not cited** from **not retrieved**.

## 3. Benchmark and actual consumer search tests

[`benchmark-prompts.csv`](./benchmark-prompts.csv) contains 72 natural customer prompts: 12 per language (8 core, 4 reserved holdout). [`brand-diagnostics.csv`](./brand-diagnostics.csv) has six separate brand-specific diagnostic prompts and is excluded from the blind set. Actual live testing in this cycle is a pilot subset, not all 72 prompts:

- Google AI Mode: a cat-boarding prompt translated to RU/EN/SR/HU/UK/DE, with repeat runs (13 total query-runs across six languages).
- Google AI Mode: a dog home-visit/walk/update prompt in EN/RU/SR/HU (4 additional runs). UK/DE home-visit prompts remain unrun.
- ChatGPT Search: one RU no-brand prompt in a temporary chat; search used, but memory/custom instruction contamination cannot be excluded.
- Gemini app: one RU search-enabled prompt; the initial chat without Search was logged as a setup control and excluded from search metrics.
- Perplexity/Copilot/Bing Webmaster Tools: sign-in barriers prevented output/property measurements; no account sign-in was attempted.

The exact prompts, answer text or labelled summary, cited URLs, product, language, geography, capture level, and recommendation status are in [`observations.jsonl`](./observations.jsonl). The EN/RU/SR/HU dog-home-visit answer bodies were extracted from the accessibility tree and lightly normalized; the cat-boarding observations include structured summaries rather than byte-for-byte transcripts, and the UK capture is partial. Earlier-run transcript text was not retained verbatim, so it is not reconstructed. Search responses can change within a single session. Do not treat the one-shot per-language panel as unbiased, a stable ranking, or an estimate of all query demand.

## 4. Semantic core and generated queries

Prompts were written as customer scenarios and tagged by service, pet, location, duration, price or care constraint, and intent. The core includes broad choice prompts and specific conditions; four holdouts per language are marked reserved. Branded prompts are separated.

No raw AI-generated subqueries were observed in the consumer interfaces. Google’s query preview repeated the user prompt; ChatGPT showed “Searched the web” and source links; Gemini showed source buttons. [`generated-query-log.csv`](./generated-query-log.csv) records those limits. Official API docs describe query metadata for some products, but no API was called, so no API query appears here. [`inferred-semantic-hypotheses.csv`](./inferred-semantic-hypotheses.csv) is explicitly inferred and is not mixed with user prompts or generated queries. “Not exposed” is not an empty query value.

## 5. GEO metrics and competitor visibility

### Google AI Mode query-run metrics

| Language | Runs | GetManov cited | Explicitly named | First explicit recommendation | Cross-language citations |
|---|---:|---:|---:|---:|---:|
| EN | 3 | 3/3 | 2/3 | 1/3 | 0/3 |
| RU | 4 | 0/4 | 0/4 | 0/4 | 0/4 |
| SR | 3 | 2/3 | 2/3 | 0/3 | 0/3 |
| HU | 3 | 0/3 | 0/3 | 0/3 | 0/3 |
| UK | 2 | 2/2 | 0/2 | 0/2 | 2/2 to RU page |
| DE | 2 | 1/2 | 1/2 | 1/2 | 1/2 to EN page |
| **Total** | **17** | **8/17 (47%)** | **5/17 (29%)** | **2/17 (12%)** | **3/17 (18%)** |

“Cited” includes a GetManov URL visible in the answer/source panel. “Explicitly named” requires the brand in the answer body as a local option/provider; a source card alone does not count. “First” means first in a direct choice/recommendation statement, not first cited URL. These are answer incidences, not citation share across all domains. Full citation share is **not estimable** because the UI hid/aggregated some source cards and the complete cited-source denominator was not captured for every response.

Repeated identical prompts produced different provider sets and detail. In the cat-board panel, RU remained absent across three runs; EN was cited in both runs but named as an option in only one; DE shifted from no GetManov to a GetManov citation and first recommendation. This is enough to demonstrate variance, not quantify a robust probability.

### Competitor visibility

Across the nine current runs with complete visible answers, the most frequently named alternatives were PetBacker and Pansion za ljubimce (6/9 each), Cat Place and Darvin (5/9 each), and Aristocat (4/9). Mei’s Cat Sitting and Pet Nanny appeared in three. These counts measure answer-body provider mentions in this small captured subset; they are not market share or stable “share of voice.” See [`provider-mention-incidence.csv`](./provider-mention-incidence.csv) and [`competitor-visibility.csv`](./competitor-visibility.csv) for per-run roles. Hotel, vet, independent-sitter, marketplace, directory, and classified-ad options appear together, so future analysis should score service-type fit separately.

### Other product observations

- **ChatGPT Search (RU, n=1):** named GetManov first in a “what I would choose” section and cited several GetManov pages. The result may be personalized by account history or custom instructions and is excluded from unbiased baseline metrics. Its 30–40k RSD estimate for two standard home visits/day over 10 days is mathematically consistent with the current 1,500–2,000 RSD per-visit zone range, assuming no dog-walk surcharge or extra care.
- **Gemini Search (RU, n=1):** after Search was explicitly enabled, it listed local hotel, veterinary, directory, and sitter alternatives but no GetManov. This is a single signed-in, exploratory sample; the app did not expose its query rewrites.
- **Perplexity, Copilot, Bing AI Performance:** no output/site metrics; signed-out access gates. The correct metric is “not observed,” not 0% citation.

## 6. Multilingual retrieval

- EN prompt → EN cats/home-visits pages in the cited runs.
- SR prompt → SR cats page in two boarding runs.
- UK prompt → RU main pet-sitting page in two runs, although the UK route is not live.
- DE prompt → EN cats page in one run; another DE run had no GetManov citation.
- HU prompt → no GetManov URL in three runs; the HU route is not live.
- RU prompts → no GetManov URL in four runs, despite RU production pages being present.

The direct observation is cross-language *retrieval/link selection*, not proof that translation improved visibility. New HU/UK/DE URLs cannot be tested as live candidates before publication and indexing. Existing translations are variants of the same provider, not independent corroborating sources. Use [`cross-language-citations.csv`](./cross-language-citations.csv).

## 7. Claim accuracy and page selection

The live EN dog-home-visit answer selects the correct `/home-visits/` landing page and accurately repeats 1,500 RSD standard / 2,000 RSD with an approximately 30-minute dog walk, plus after-every-visit updates. It then incorrectly suggests Petrovaradin can attract the +500 RSD surcharge. The public page does not assign that neighborhood to the yellow zone, while the business rule previously confirmed Petrovaradin as Zone 1.

Other answer issues: local “typical” price ranges combine ad listings and mixed units; wide claims about all/most sitters sending photos are not supported by a representative sample; some cat-hotel copy is generalized as cage-free; and the Darvin cat price conflicts across its RU and SR provider pages (1,000 vs 1,200 RSD/night). [`fact-audit.csv`](./fact-audit.csv) separates supported, conflicting, and unsupported claims. No aggregate fact-accuracy percentage is reported because a complete claim-level denominator was not coded for every older summary-only response.

## 8. Prioritized hypotheses

1. **High: repeat and stabilize the measurement panel.** Identical prompts varied across runs. Run each language × product × intent at least five times in fresh conversations, with geography and account state documented; retain raw output.
2. **High: confirm locality wording in the live price map/page.** The EN answer inferred Petrovaradin as a surcharge area; ensure official page/map clearly conveys the assigned zone without publishing speculative neighborhood boundaries.
3. **High: investigate the three non-indexed support guides.** This is a concrete discoverability issue in the RU/SR support layer; verify internal links, canonical/indexability and request recrawl only after the normal SEO owner approves site work.
4. **Medium: measure correct service/page matching.** Use separate boarding, home-visit and dog-walk-with-visit scenarios; score route selection and service attribution rather than just brand mentions.
5. **Medium: standardize factual “answer units.”** Current prices, duration, zone, frequency, number of pets, meet-and-greet, update cadence, and care limits need consistent product facts across locales to reduce transfer errors. Confirm product facts before making any page edits.
6. **Medium: treat RU omission as a real test case.** RU pages are live but had 0/4 GetManov citations in the current localized prompts. Repeat with broad and constrained RU scenarios and inspect indexing, local entity sources, and page match before drawing a cause.
7. **Exploratory: measure after HU/UK/DE launch.** Wait for actual HTTP 200 + sitemap inclusion + indexing, then rerun the held prompt set. Do not attribute changes to translation alone if prices, links, schema, or local profiles also changed.

The full prospective test designs and confidence labels are in [`hypotheses-and-next-experiments.csv`](./hypotheses-and-next-experiments.csv). A separate [`competitive-rag-geo-study-2026-12-01`](../competitive-rag-geo-study-2026-12-01/README.md) folder contains a controlled supplied-document experiment protocol and source cards; it is a planned follow-up, **not a completed controlled result**.

## 9. Follow-up experiment plan

1. Freeze current live URLs, public facts, GSC tables, sitemap, and language status as baseline T0.
2. Keep the 72-question benchmark and branded diagnostics separate; preserve the reserved holdout set from content changes.
3. Test Google AI Mode, ChatGPT Search, Gemini, and Perplexity in fresh, signed-out or minimally personalized sessions where accessible. For blocked products, resolve access without purchasing or sharing credentials; until then report “not observed.”
4. Use at least five repeats per primary prompt/product/language; collect exact response text, source URLs, answer-body order, screenshot/DOM capture level, model label if visible, date/time, `gl`/language setting, and source panels. Avoid triggering repeated runs if the platform appears to rate-limit.
5. Track generated queries only when the consumer UI or an authorized, separately-labelled API actually exposes them; never reverse-engineer a “query” from a citation or answer.
6. Score service fit, first recommendation, citation presence, supported claim count, service/fact accuracy, correct landing page, and cross-language path with raw denominators. Keep broad and highly constrained prompts separate.
7. Repeat GSC AI-feature and indexing baselines in 28/90-day windows; annotate launches and other simultaneous site/profile changes. Use GSC only for Google AI Overviews/Mode and keep referral attribution as a separate acquisition metric.

## Package files

- [`benchmark-prompts.csv`](./benchmark-prompts.csv) — 72 multilingual prompts, core/holdout split.
- [`brand-diagnostics.csv`](./brand-diagnostics.csv) — six separate branded prompts.
- [`observations.jsonl`](./observations.jsonl) — 23 observations (17 Google AI Mode query-runs plus six access/product states, including one Gemini setup control).
- [`generated-query-log.csv`](./generated-query-log.csv) and [`search-query-observations.csv`](./search-query-observations.csv) — exposed versus not exposed queries.
- [`competitor-visibility.csv`](./competitor-visibility.csv), [`provider-mention-incidence.csv`](./provider-mention-incidence.csv), [`cross-language-citations.csv`](./cross-language-citations.csv).
- [`metrics.csv`](./metrics.csv), [`fact-audit.csv`](./fact-audit.csv), [`gsc-ai-feature-pages.csv`](./gsc-ai-feature-pages.csv), [`gsc-indexing-status.csv`](./gsc-indexing-status.csv), [`production-locale-status.csv`](./production-locale-status.csv).
- [`inferred-semantic-hypotheses.csv`](./inferred-semantic-hypotheses.csv), [`hypotheses-and-next-experiments.csv`](./hypotheses-and-next-experiments.csv), [`architecture-and-methods.md`](./architecture-and-methods.md).

## Main primary sources

- [Google AI features and your website](https://developers.google.com/search/docs/appearance/ai-features); [Google attribution and factuality](https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality); [GSC Generative AI report](https://support.google.com/webmasters/answer/16984139).
- [OpenAI ChatGPT Search](https://help.openai.com/en/articles/9237897-chatgpt-search); [Responses API web search](https://developers.openai.com/api/docs/guides/tools-web-search).
- [Gemini Google Search grounding](https://aistudio.google.com/docs/google-search); [Perplexity Search API](https://docs.perplexity.ai/docs/search/quickstart); [Perplexity Agent API](https://docs.perplexity.ai/docs/agent-api/quickstart).
- [Bing AI Performance preview](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/); [Bing AI Visibility Insights](https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/).
- [SIGIR 2026 Google/Gemini/AI Overviews study](https://web.njit.edu/~borcea/papers/acm-sigir26.pdf); [What Drives AI Citations? (Oct. 2026 preprint)](https://arxiv.org/abs/2610.15033); [Citation Absorption (Apr. 2026 preprint)](https://arxiv.org/abs/2604.25707); [XRAG (EMNLP 2025)](https://aclanthology.org/2025.findings-emnlp.849/).
