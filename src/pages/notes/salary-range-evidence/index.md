---
layout: "../../../layouts/ArticleLayout.astro"
title: "How to Compare Salary Ranges When the Data Is Messy"
description: "A practical framework for comparing advertised compensation and interpreting automated salary summaries."
canonical: "/notes/salary-range-evidence/"
datePublished: "2026-12-19"
dateModified: "2026-12-19"
ownedResearch: true
researchSources: ["https://workworry.com/research/how-to-compare-job-salary-ranges/", "https://workworry.com/research/pay-disclosure-in-job-descriptions-2026/", "https://workworry.com/research/how-job-posting-weighting-changes-salary-summaries/", "https://workworry.com/research/job-pay-extraction-validation-2026/"]
---

# How to Compare Salary Ranges When the Data Is Messy

*I am Ivan Getmanov, a founder of [WorkWorry](https://workworry.com/) and the owner of both this website and the WorkWorry website. This article analyzes our own research.*

A salary range is useful only after you know what the numbers include. When a comparison uses aggregated job ads, you also need to know how the postings were counted.

## Normalize the offer first

Record currency, pay period, location, base pay, variable pay and whether the range is for your level. Leave an unknown component blank. A bonus target is not guaranteed base pay. Use the [WorkWorry salary range guide](https://workworry.com/research/how-to-compare-job-salary-ranges/) for the individual listing checks.

WorkWorry’s [pay disclosure study](https://workworry.com/research/pay-disclosure-in-job-descriptions-2026/) estimated clear numeric compensation in 45.1% of a 241,537-posting eligible frame (approximate 95% interval 39.8%–50.4%). The design-weighted review used 1,800 unique templates and accounted for posting multiplicity. Earlier parser-development fingerprints were excluded. The estimate does not cover every active description or measure pay actually received.

## Check the unit behind the median

In a [weighting sensitivity analysis](https://workworry.com/research/how-job-posting-weighting-changes-salary-summaries/), WorkWorry compared parser-derived range-midpoint medians across 31 common-support groups. Relative to posting weights, the median absolute change across groups was 2.00% after exact normalized-template deduplication and 10.53% with employer balancing. Each group had equal weight in that summary and met the study’s minimum of 30 postings, templates and employer fingerprints.

The groups can overlap and were selected for support. These shifts have no reported confidence intervals and do not identify the most accurate salary level. The employer-balanced inputs could not be independently recreated from the public aggregate.

## Treat extraction as another uncertainty

The [v6 extraction validation](https://workworry.com/research/job-pay-extraction-validation-2026/) reported numeric endpoint precision of 89.4% (approximate 95% interval 85.8%–93.0%) and recall of 73.8% (68.0%–79.7%), while complete compensation-record exactness was 69.8% (65.6%–74.0%). These are overall validation measures, not accuracy estimates for your occupation or the 31 groups. A correctly extracted endpoint can still be assigned to the wrong pay component.

For a decision, compare like-for-like written ranges and ask the employer which components are guaranteed. For a market summary, check the population, weighting and validation before treating a median as a negotiation target.

## Compare the same compensation components

Consider a hypothetical offer with a base range and a separate target commission. Compare its base range with another offer’s base range for the same location and period. Record commission conditions separately. If the second offer gives only total compensation, ask for its base component before comparing.

For an aggregate, decide which question matters. Posting weights describe the mix of ads in the dataset. Employer balancing gives less influence to employers with many ads. Neither weighting choice repairs an incorrectly classified pay component.

Related analysis in this series covers [validating extracted evidence](/notes/validating-ai-assisted-research/).
