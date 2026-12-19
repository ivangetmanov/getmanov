# Continuous research distribution

1. Run `node scripts/check-workworry-distribution.mjs` from the repository root to compare the live English research sitemap with the December 19 snapshot. An optional local sitemap path supports offline checks. The command only reports changes.
2. Review new URLs and existing relevant pages that changed in place. Compare publication and evidence dates, sample frames, research IDs, limitations and canonical URLs. Sitemap comparison detects URL changes only. Check updated sources manually during each review.
3. Ask what decision the original study leaves unanswered. Choose a standalone analysis only when it adds interpretation, synthesis or a practical decision. Update an existing note when the question already has a home. Skip thin summaries and overlapping translations.
4. Write in the existing Markdown note format with a self-canonical, accurate dates, ownership disclosure and direct source links. Set `ownedResearch: true` and list the same source URLs in `researchSources` for the article schema. Add the note to the existing notes index and relevant contextual links.
5. Preserve units, dates, uncertainty and exclusions. Treat shared research IDs as related evidence. Verify live source URLs and check any changed product claims against the current product guide.
6. Update the citation map and opportunity assessment. Maintain the original baseline as a dated snapshot. Save subsequent observations in separate dated files. Record exposure changes in the measurement ledger.
7. Run `npm run build`, `npm run check:links` and `node --test tests/owned-research.test.mjs`. Review the diff and submit through the existing pull-request workflow. Release remains subject to owner authorization.

This process uses public research and existing site infrastructure. It requires no database access or new research collection.
