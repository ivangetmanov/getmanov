# Session Saver multilingual implementation handoff

Updated: 2026-12-05

This repository now uses the existing Astro file routes for Session Saver localization. English files stay at their existing paths. A translation is published by adding a complete counterpart file under the locale route prefix; no registry or translation platform needs to be updated.

## Locale tags and route prefixes

| Language | URL prefix | HTML lang and hreflang |
| --- | --- | --- |
| English | none | en |
| Russian | /ru/ | ru |
| Brazilian Portuguese | /pt-br/ | pt-BR |
| Spanish | /es/ | es |
| German | /de/ | de |
| French | /fr/ | fr |
| Italian | /it/ | it |
| Japanese | /ja/ | ja |
| Korean | /ko/ | ko |
| Simplified Chinese | /zh-hans/ | zh-Hans |

The lowercase URL segments follow current locale-folder conventions. The HTML language and hreflang values use valid BCP 47 spelling. English keeps the unprefixed public URL.

## Locate and add an article

The existing Session Saver articles are under src/pages/notes/{slug}/index.md. The unrelated B2B SEO postmortem at src/pages/notes/b2b-seo-guides-postmortem/index.md is outside this translation corpus.

For example, to translate src/pages/notes/export-single-chatgpt-conversation/index.md into Russian, add:

src/pages/ru/notes/export-single-chatgpt-conversation/index.md

Use the matching locale prefix and the same route slug. Start from the English frontmatter and keep all existing useful metadata. Translate the title, description, visible headings, prose, FAQ questions and answers, tables, image alt text, and internal link labels. A translated article can use this frontmatter shape:

    ---
    layout: ../../../../layouts/ArticleLayout.astro
    title: "Localized page title"
    description: "Localized search description"
    locale: ru
    canonical: "/ru/notes/export-single-chatgpt-conversation/"
    sourceModified: "2026-08-28"
    ---

Keep source citations and external URLs intact. If the English article includes datePublished, dateModified, FAQ, hero image, or other structured content, carry it forward and translate the reader-facing values. The ArticleLayout builds Article, FAQPage, and breadcrumb structured data from the translated frontmatter. It sets inLanguage from the route locale.

Future guides, references, comparisons, original research, and benchmark pages should use the same /notes/{slug}/ route family. A translated file goes under the matching locale prefix. Do not add empty index files or publish a page while it is still a partial draft.

## Translate the category reference

The English category reference is under src/pages/tools/chatgpt-export-reference/. Its overview and comparison are static Astro routes; product and method detail routes are generated from src/data/session-saver-category-reference.json.

- Add complete localized overview and comparison pages at src/pages/{route-prefix}/tools/chatgpt-export-reference/index.astro and compare/index.astro.
- For the generated product and method pages, add a locale-specific data file named src/data/session-saver-category-reference.{route-prefix}.json and locale-specific templates at products/[slug].astro and methods/[slug].astro. Keep English slugs and profile type values stable. Include only complete translated profiles in the locale data file; the matching URL and selector appear only for those profiles.
- Copy the current English dynamic templates and change their data import, user-facing labels, metadata, links, breadcrumbs, and structured data as needed. Pass localized breadcrumb labels to CategoryReferenceLayout using its optional breadcrumbs prop. Pass any localized JSON-LD via its optional structuredData prop. Its existing English defaults remain unchanged.
- Keep the evidence labels, source IDs and URLs, check dates, disclosure, unknowns, and limitations. Translate all factual fields without turning vendor statements into tested claims.

The shared route helper recognizes existing category overview/comparison routes, static translated detail pages, and data-backed dynamic product/method routes. It checks the actual locale data slug before exposing a dynamic alternate.

## Add a localized product page

The English product page is src/pages/tools/session-saver/index.astro. Its translated route is:

    src/pages/{route-prefix}/tools/session-saver/index.astro

For example, Russian uses src/pages/ru/tools/session-saver/index.astro. Copy the page structure and assets, translate visible copy and FAQ content, and keep product identity as ChatGPT Session Saver. Preserve product facts and caveats from the English page, including Chrome compatibility, local TXT output, active-chat scope, and limitations around completeness. In its BaseLayout call, set a localized title, description, and self canonical such as /ru/tools/session-saver/. Set the localized lang and inLanguage values in any hand-authored JSON-LD.

Product-page implementation facts and extension interface strings must not be changed as part of website translation. Chrome Web Store listing metadata and the extension UI are owned by a separate workstream.

## Automatic discovery and metadata

- The shared helper src/lib/session-saver-localization.mjs detects a counterpart only when an Astro, Markdown, or MDX route file exists at the mirrored URL, or when a category-reference slug exists in both its locale template and locale data.
- For existing equivalents, ArticleLayout and BaseLayout emit self-referencing canonicals and reciprocal hreflang links, including x-default to English. A localized page is never canonicalized to English.
- The header shows a language selector only for languages with a file at that exact counterpart route. It does not link to untranslated routes.
- The Astro sitemap integration already discovers file routes. Its i18n map emits sitemap alternate links only when equivalent URLs exist.
- The HTML lang, Open Graph locale, accessible navigation labels, article controls, and shared footer labels use the page locale.
- Internal article links should point to an equivalent localized route when that counterpart exists. Where it does not, keep the existing English destination instead of pointing to a missing page.
- No central content registry is edited as translations are added. Keep work in your assigned locale folders so E5, E6, and E7 can proceed independently.

## Translation completeness guidance

Translate the resource, not just its summary. Preserve its factual depth and page structure:

- Keep examples, workflows, code or technical explanations, tables, and FAQs.
- Retain numerical evidence, dates, denominators, caveats, and study limitations without rounding them away.
- Preserve source references and distinguish documented behavior from tested behavior.
- Keep product capabilities, browser support, privacy statements, and completeness limitations aligned with the current English source.
- Translate diagrams and image alt text when the image itself supports a localized version; do not change factual labels inside an image without updating the asset.
- Use natural target-language terminology, but do not shorten the page into a summary.

Record the source page's dateModified value in sourceModified when present. For pages without a dateModified field, use the source revision or date agreed by the content owner. Recheck sourceModified when E1, E2, or E3 updates the English page.

## Build and verify

The site is static Astro. A completed counterpart appears in the build and sitemap automatically. The foundation was verified with a temporary complete English/Korean article pair: both routes rendered, HTML lang and self canonicals were correct, hreflang links were reciprocal, the translated header and FAQ schema rendered, and the sitemap contained both URLs and a Korean alternate. The fixture files were removed after that isolated build.

The final repository build completed with 122 pages. npm run check:links checked 123 pages with all internal links, anchors, and images resolving. npm run check:pet-articles passed for 8 localized guides and 6 service pages; npm run check:pet-seo passed for 8 money pages and 24 discovered localized support articles.

Before a translation handoff, run npm run build, then inspect the generated page for the expected HTML lang, self canonical, existing hreflang links, translated metadata, and localized navigation. Confirm the URL is present in dist/sitemap-index.xml or its sitemap child. Avoid creating draft routes just to reserve a URL.

The shared route helper and sitemap locale map provide the route support. Adding an article or product page does not require editing them when it stays under /notes/, /tools/session-saver/, or /tools/chatgpt-export-reference/. Category reference translations use one data file and route templates per locale; adding another profile to a locale only changes that locale's data file.
