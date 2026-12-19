# Website and content audit

## Scope

Reviewed the public homepages, robots files, sitemaps and all 54 English research article URLs listed in the WorkWorry sitemap on December 19, 2026. The research hub is an additional URL. The [inventory](research-inventory.csv) records live canonicals, robots directives, source paths and editorial disposition. The production deployment SHA was not independently established.

## getmanov.com

The homepage presents Ivan Getmanov’s growth portfolio, with a three-part self-service and revenue diagnostics series, a B2B SEO case, notes and tools. The canonical repository is [ivangetmanov/getmanov](https://github.com/ivangetmanov/getmanov). Astro renders Markdown notes through ArticleLayout and BaseLayout. The sitemap integration includes static routes. The production sitemap contained 519 URLs at review time, including localized sections and tools.

The site has English and Russian material, with additional localized sections. The Astro sitemap configuration recognizes English, Russian, Brazilian Portuguese, Spanish, German, French, Italian, Japanese, Korean, Simplified Chinese, Serbian Latin, Hungarian and Ukrainian. Availability varies by section. These new notes are English only.

The production robots file permits ordinary page crawling and disallows specified Tilda paths. The homepage did not expose a WorkWorry relationship in the reviewed HTML. Existing portfolio positioning makes product, growth and evidence interpretation a natural fit for founder analysis.

## WorkWorry

The [canonical repository](https://github.com/workworry/workworry) contains Astro research routes, source Markdown, localized research, product documentation and SEO configuration. The live research hub combines original studies with practical guides, methods and focused title snapshots. The English sitemap also lists selected translations in Serbian Latin, German, Spanish, French, Brazilian Portuguese and Polish. Translations are not independent studies.

The live homepage describes job discovery and authorized application automation, with explicit distinctions between attempts and receipts. It shows Ivan and Anya as founders testing the product. The owner supplied the founder and ownership relationship. The reviewed homepage did not establish a link to Ivan’s full-name profile. WorkWorry’s robots file permits crawling except for API and Netlify function paths. Its research pages supplied self-referencing canonicals and indexable robots metadata in the retrieved HTML. Indexing by an individual search engine remains unverified.

## Implementation decisions

The personal homepage now identifies the founder relationship and links to the research analysis. Each new note discloses ownership, attributes findings to WorkWorry and links to the relevant live source. The Article schema identifies the author and cites the source URLs. The homepage and new articles use a consistent person identifier and identify WorkWorry’s founder relationship. Each distinct note has a self-referencing canonical and appears in the notes index and sitemap.

WorkWorry production and its repository were inspected read-only. No changes to WorkWorry or mycharm.today are included. A future WorkWorry-side full-name link could clarify the relationship if the owner chooses to publish it. No reciprocal link is required for this initiative.
