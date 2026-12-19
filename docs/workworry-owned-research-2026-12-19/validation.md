# Technical validation

The following checks passed on December 19, 2026.

- `npm run build` generated 531 pages and the sitemap.
- `node --test tests/owned-research.test.mjs` checked all 12 new pages for rendered content, English language, self-canonical, description, sitemap inclusion, notes index links, disclosure and structured attribution.
- `npm run check:links` checked 532 pages. Internal links, anchors and images resolved. The existing 404 page was the only page without an incoming content link.
- `npm run check:analytics` passed for 127 requested public pages.
- All 30 distinct WorkWorry research URLs in the citation map returned HTTP 200 during the live check.
- The live sitemap comparison reported no new or missing English research URLs relative to the saved snapshot.

The existing layout supplies responsive styling and the viewport declaration. Mobile rendering was checked at the markup and stylesheet level. A device or browser visual test was not performed. Search indexing and answer-engine citations remain unverified. The proposed article dates reflect the drafting date and should be updated if the authorized publication date differs.

## Final readiness pass

The rendered build, article checks, link checks and analytics checks passed again after the editorial revisions. The [publication review](publication-review.md) records the source comparisons and standalone value checks. The [live answer baseline](baseline-report.md) records the available provider and its limitations.

The baseline capture test passed with `node --test tests/owned-research-baseline.test.mjs`. A visual mobile device test and independent search indexing verification remain outstanding. The draft is suitable for Owner review. Release remains subject to Owner authorization.
