# Sources and evidence

Collection date: 1 December 2026. Market: Novi Sad and Petrovaradin, Serbia. Search language for the live discovery query: English; Google Search reported its location as Novi Sad, Serbia. Local pages are primarily Serbian Latin, with GetManov material also available in English and Russian.

## Research papers reviewed

| Paper | Experimental design read | Adaptation and limitation |
|---|---|---|
| Aggarwal et al., “GEO: Generative Engine Optimization,” KDD 2024. [Paper](https://arxiv.org/html/2311.09735) | GEO-bench covers varied domains and query types. The authors compared nine content methods with an unmodified-source baseline, ran five random seeds, and scored position-adjusted cited word count plus a seven-part subjective impression measure (relevance, influence, uniqueness, position, amount, click likelihood, and diversity). Keyword stuffing and merely increasing unique words did not help in their setup; factual additions, clarity, quotations, and source citation did better on their engine. | Use multiple outcomes rather than a single “visibility” score. Do not assume a GEO-bench gain transfers to Serbian pet care or to live Google retrieval. Their engine and benchmark differ from this local supplied-context test. |
| Vishwakarma, Kumar, and Jamidar, “What Gets Cited: Competitive GEO in AI Answer Engines,” SIGIR 2026. [Paper](https://arxiv.org/html/2605.25517) | Closest design to this request: matched two-document comparisons, exactly one manipulated factor per pair, brand anonymization, counterbalanced order, three query paraphrases, five repeats per order, six models, and first-citation URL as the binary outcome. The paper reports 252,000 trials over 18 factors and uses logistic mixed-effects models. | Adapt the paired design, neutral identifiers, order counterbalancing, and repeated trials. The authors used GPT-4o-curated consumer-product pages and an injected two-result search response. First-citation preference is not the same as recommending the right sitter; our score also checks fit, fact extraction, and wrong attribution. |
| Liu et al., “Lost in the Middle: How Language Models Use Long Contexts,” TACL 2023. [Paper](https://arxiv.org/html/2307.03172) | Multi-document QA varied context length and placed the relevant document at the beginning, middle, or end. Performance often followed a U-shaped pattern, with beginning/end advantages and a middle penalty. | Test both pairwise order swaps and first/middle/last placement in a multi-source set. Do not interpret a one-time ordering win as a content-quality effect. |
| Gao et al., “Enabling Large Language Models to Generate Text with Citations,” EMNLP 2023. [Paper](https://aclanthology.org/2023.emnlp-main.398/) | ALCE separates fluency, answer correctness, and citation quality, and evaluates whether answer claims have adequate citation support. The paper reports that even strong systems often produce answers without complete citation support. | Score claim-level citation support separately from whether a provider name appears in the response. A citation that merely points to a provider is not sufficient if it does not support the associated price or condition. |
| Liu et al., “XRAG: Cross-lingual Retrieval-Augmented Generation,” Findings of EMNLP 2025. [Paper](https://aclanthology.org/2025.findings-emnlp.849/) | Evaluated cross-lingual RAG across five LLMs with relevance labels. The authors report response-language errors when retrieval is monolingual and cross-language evidence-reasoning problems in multilingual retrieval. | Test query-language matching and mixed-language evidence as separate conditions. Test whether translations preserve facts; do not assume that adding more translated copies improves accuracy. |
| Wu, Wu, and Zou, “ClashEval: Quantifying the tug-of-war between an LLM’s internal prior and external evidence.” [Paper](https://arxiv.org/abs/2404.10198) | Used more than 1,200 questions across six domains, altered retrieved facts from subtle to obvious errors, and measured whether models followed external evidence or prior knowledge. | Treat supplied content as the evidence boundary and count unsupported claims. This study does not introduce false competitor facts: all provider cards remain grounded in public pages. |

The papers suggest useful methods, not a universal GEO recipe. The strongest design adaptation is to hold the candidate set fixed, change one truthful property at a time, randomize order, and score recommendation correctness separately from citation frequency.

## Live Google discovery snapshot

### Google Search

- Query: “pet sitter Novi Sad”; URL parameters gl=rs and hl=en.
- Google showed Novi Sad as the search location.
- Organic results visible in the captured viewport included a TrustedHousesitters local landing page and a PetBacker walking page.
- The local map pack showed Pet Nanny and a PetGuards listing.
- The PetGuards listing requires caution: its current public website presented an unrelated pet-travel/ownership blog and did not substantiate a pet-sitting service. It is retained as a search-result mismatch, not as a competitor document.
- The Google result for Pet Nanny identified an in-home cat-sitting category. Its linked Canva page rendered no readable page text in the available text fetch, so it is discovery-only and excluded from fact-scored trials.

### Google AI Mode

Prompt: “For pet sitting in Novi Sad, what local providers or provider types can be recommended, and what source supports each claim?”

AI Mode returned a category overview and surfaced local businesses and directories including Cat Place, Aristocat, Fancy Dog Hotel, Dog House, Darvin, Pet Nanny, PetBacker, Pansion za ljubimce, Halo Oglasi, and other dog boarding listings. It also included GetManov as a cited source for home-visit prices and updates.

This is a discovery snapshot, not a controlled trial. The answer mixed current businesses, directory entries, map data, and provider-site summaries. Verification found at least these limits:

- The answer described Cat Place as “cage-free.” Its current price page distinguishes shared rooms, individual rooms, and premium apartments; the checked source does not support the unqualified cage-free claim.
- The answer’s generic “typical local rates” were not backed by a representative price sample. Individual advertised offers are not a citywide market rate.
- Google showed PetGuards in the local pack, while its public website did not substantiate the listed sitting service.
- Darvin’s Russian cat-boarding page states 1,000 RSD/night and 24,000 RSD/month for stays of at least 30 days; its Serbian price list states 1,200 RSD/night and 24,000 RSD/month. The discrepancy is real in the provider’s own pages and should be presented as unresolved.
- The answer included live ratings, review counts, and addresses. These dynamic fields were not copied into the fixed corpus unless independently supported by the provider page.

The Google account was signed in during this one snapshot. Location was indicated by Google, but account, device, and time personalization were not controlled. This observation must not be generalized to all users or future searches.

## Public provider pages checked

| Provider/source | Page and collection notes | Facts admitted to the fixed corpus |
|---|---|---|
| GetManov, home visits | [English home-visits page](https://getmanov.com/en/novi-sad/pet-sitting/home-visits/), live public page, read 1 Dec 2026. The EN page reports prices, area surcharge, duration, daily frequency, pet limit, inclusions, and updates. | Exact published visit terms and boundaries. The Russian and Serbian versions were also present in the local source tree. |
| GetManov, home boarding | [Dog boarding page](https://getmanov.com/en/novi-sad/pet-sitting/dogs/) and [general boarding page](https://getmanov.com/en/novi-sad/pet-sitting/), live public pages, read 1 Dec 2026. | Location at the general Petrovaradin area, guest-pet limit, resident cats, separate rooms, price bands, introduction/trial details, update cadence, and fit limitations. |
| Cat Place | [2026 price list](https://www.catplace.rs/cenovnik/), [admission terms](https://www.catplace.rs/uslovi-za-hotel/), [contact](https://www.catplace.rs/kontakt/). Serbian Latin. The site labels the list as 2026; price page crawl shown as about two months old. | Published seasonal room prices, zoned home-visit prices, and admission requirements. No “cage-free” claim is used. |
| Aristocat | [Hotel page](https://www.aristocat.rs/) and [price list](https://www.aristocat.rs/sr/cenovnik). Serbian Latin. Pages carry 2026 footer; prices were readable during collection. | Per-cat standard/luxury nightly prices, long-stay tiers, apartment separation, and camera/security statements. App-accessible monitoring is not asserted. |
| Darvin | [Russian cat-boarding page](https://darvin.rs/ru/%D0%BF%D0%B0%D0%BD%D1%81%D0%B8%D0%BE%D0%BD-%D0%B4%D0%BB%D1%8F-%D0%BA%D0%BE%D1%88%D0%B5%D0%BA/) and [Serbian price list](https://darvin.rs/usluge-i-cene/), both opened 1 Dec 2026. The search snapshot labeled the Russian page as crawled about nine months earlier and the Serbian price list as crawled the previous day. These are crawler freshness signals, not provider publication or update dates. | The Russian page states 1,000 RSD/night and 24,000 RSD/month for stays of 30+ days. The Serbian list states 1,200 RSD/night and 24,000 RSD/month; collection after 14:00 adds another night. No single current nightly price is verified. |
| Dog House | [Dog center page](https://doghouse.rs/doghouse.html), Serbian Latin, page surfaced in the current search and crawler. | Site-described dog daycare/boarding, indoor rooms, 700 m² yard/agility course, small capacity, 24-hour indoor supervision, temperament screening, and veterinary examination/monitoring. Street address omitted because the site and current Google listing showed different addresses. |
| Fancy Dog Hotel | [Official site](https://fancydoghotel.com/), Serbian Latin, read 1 Dec 2026. | Small-breed-only hotel/daycare, 24/7 supervision claim, controlled climate, indoor play/socialization, and no published rate in the checked page. |
| PetBacker | [Novi Sad cat-sitter marketplace page](https://www.petbacker.com/s/cat-sitters/novi-sad----serbia), English page. Text fetch was about nine months old and contained dynamic placeholders. | Marketplace service categories and platform-described protections only. No profile count, current availability, individual sitter facts, or local price is admitted. |
| Pansion za ljubimce | [Novi Sad pet-sitter directory](https://pansionzaljubimce.com/pet-sitter-novi-sad/), Serbian Latin, read 1 Dec 2026. | Discovery evidence for a local directory/individual-listing category. Individual profiles are excluded from scored recommendation trials because the directory card alone does not establish fit, current availability, or complete conditions. |

## Collection boundaries

The fixed corpus uses short paraphrases of public provider facts, not full page copies. Where a page did not support a fact, the fact is absent or marked unresolved. Search snippets, ratings, review totals, prices without current provider-page support, and claims about availability are not treated as ground truth.
