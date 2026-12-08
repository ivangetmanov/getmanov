# Session Saver E7 localization package

This package contains the complete current Session Saver website corpus localized into Japanese (ja), Korean (ko), and Simplified Chinese (zh-Hans). It reuses the existing E4 Astro file-route and locale-data architecture.

## Corpus coverage

Each language includes 44 resources: 25 informational articles, one product landing page, three category knowledge-center pages, 13 product profiles, and two method profiles. Profiles render from the locale-specific category-reference JSON file and existing locale route templates. The implementation includes 96 files: 31 page/route files and one category data file per locale.

## Review and mapping reports

- linguistic-review-report.md — provenance, method, review summary, examples, and quality limits.
- linguistic-review-inventory.csv — resource-level review outcome and correction notes for all 132 localized resources.
- linguistic-issue-category-frequency.csv — distinct-resource tag frequencies; categories overlap and counts are not individual error occurrences.
- english-source-map.csv — English source URL, file/revision, and localized URL counterparts.
- source-revision-mapping.csv — source SHA-256/date mapped to every locale resource and implementation file.
- translation-completeness.csv — completion, technical verification, and E7 linguistic-review fields for 132 locale resources.
- verification-report.md — build, structural, link, metadata, sitemap, and source revision results.
- file-manifest.json — implementation file list, counts, and verification summary.

Paths inside the archive are relative to the project root; extract at the repository root to restore the localized files and reports.

Website localization does not mean that the Chrome extension interface is localized. Exact current extension controls remain in English where needed for instruction fidelity. No Chrome Web Store metadata, extension functionality, or production content was changed. Nothing was deployed or published.
