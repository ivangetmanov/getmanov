# Session Saver Category Knowledge Center

**Implementation date:** 5 December 2026  
**Status:** Local Astro implementation and research handoff; not published or deployed.

## Purpose

This package turns the completed R2, R3, R5, R6, and R7 work into a public category reference. It adds product- and method-specific information that is distinct from the existing A06 export-method guide, A11 format guide, A12 share-link guide, A20 privacy guide, and long-chat troubleshooting articles.

The directory is useful when a different product or native method is the better fit. It identifies competing extensions by publisher and exact Chrome Web Store ID, describes documented scope and formats, separates privacy statements from Store disclosures, and keeps unverified behavior explicit.

## Implemented site resources

- `/tools/chatgpt-export-reference/` — category hub, task routes, entity directory, native/browser alternatives, links to existing guides, and source register.
- `/tools/chatgpt-export-reference/compare/` — task-selection table, product scope and selection comparison, format/content matrix, long-chat evidence table, and privacy/permissions matrix.
- `/tools/chatgpt-export-reference/products/{slug}/` — 12 standalone product references generated from structured evidence records.
- `/tools/chatgpt-export-reference/methods/{slug}/` — native account export and open-source bulk-export method references.
- `/tools/chatgpt-export-reference/methodology/` — evidence labels, identity rules, experiment limits, privacy interpretation, and freshness policy.
- `/tools/` — one new card links to the category hub.

## Structured records and supporting files

- `src/data/session-saver-category-reference.json` is the page-data source for product profiles, method profiles, source records, and directory-only identities.
- `fact-records.jsonl` is a frozen export of the 15 profile records used by the templates.
- `entity-inventory.csv` unions the named products/methods in R2, R3, R5, R6, and R7. Identity status and public-profile decisions are explicit; unresolved search labels are not given invented capabilities.
- `source-register.csv` records current primary sources and inherited research artifacts with provenance and evidence limits.
- `integration-handoff-e2.md` provides paste-ready additions and link placements for existing A06 and A11. Those pages were not edited by E3.
- `coverage-and-retrieval-map.md` maps user needs to new and existing pages.
- `maintenance.md` explains how to update version-sensitive records and incorporate E8 test data.
- `implementation-report.md` summarizes the new coverage, stage diagnosis, and evidence limits.
- `manifest.json` records profile/source counts, verification results, and SHA-256 hashes for the packaged files.
- `session-saver-category-knowledge-center-2026-12-05.zip` bundles the dedicated research records and all new Astro source files for review.

## Evidence boundary

Product capabilities and privacy statements are attributed to official documentation, a vendor site, a Store listing, or a repository README. They are not represented as independently verified behavior. The current implementation contains no new comparative extension test.

R3's live AI-search observations are a small exploratory sample and discovery input, not market-wide visibility or popularity. R5 tests documented scenario fit in controlled post-retrieval experiments; it does not measure live extension performance. R6 does not establish live comparative extension performance. The Session Saver synthetic fixture and the single vendor-reported 584-pair example are not general completeness guarantees.

## Research and publication boundaries

This work changes local website source and adds a documentation package only. It did not publish, deploy, submit listings, pay for APIs or placements, alter production, change shared settings, or edit E1/E2/E4/E8-owned content. E8 owns future live comparative testing. E2 owns edits to existing article content and the product page.

## Relevant inherited research

- R2 — `../session-saver-r2-research-2026-12-04/`
- R3 — `../session-saver-ai-search-baseline-2026-12-04/`
- R5 — `../session-saver-competitive-rag-lab-r5-2026-12-04/`
- R6 — `../../research-private/r6-session-saver-benchmark-2026-12-04/`
- R7 — `../session-saver-external-source-research-2026-12-04/`

The inherited packages retain their original authorship, dates, and evidence status.
