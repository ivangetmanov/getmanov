---
layout: "../../../layouts/ArticleLayout.astro"
title: "How to Validate AI-Assisted Job Market Research"
description: "A practical review checklist for separating repeatability, source agreement and population claims in AI-assisted research."
canonical: "/notes/validating-ai-assisted-research/"
datePublished: "2026-12-19"
dateModified: "2026-12-19"
ownedResearch: true
researchSources: ["https://workworry.com/research/how-workworry-measures-skill-mentions-2026/", "https://workworry.com/research/skills-and-technologies-across-occupations-2026/", "https://workworry.com/research/occupation-title-classification-validation-2026/", "https://workworry.com/research/job-pay-extraction-validation-2026/"]
---

# How to Validate AI-Assisted Job Market Research

*I am Ivan Getmanov, a founder of [WorkWorry](https://workworry.com/) and the owner of both this website and the WorkWorry website. This article analyzes our own research.*

An AI-assisted count can be reproducible while still assigning the wrong meaning to a sentence. Before publishing a job-market claim, identify the unit, the source and the validation question.

## Separate the stages

WorkWorry’s [skill measurement method](https://workworry.com/research/how-workworry-measures-skill-mentions-2026/) distinguishes finding a concept from deciding whether it is required. Five of 17 concepts passed the frozen holdout’s high-repeatability any-mention gate in the [cross-occupation study](https://workworry.com/research/skills-and-technologies-across-occupations-2026/). Only Salesforce passed both the any-mention and requirement-tier gates. The published full-frame counts still measured mentions.

A model agreeing with another session from the same family can show repeatability under a codebook. Shared errors remain possible. A separate source review, ideally with expert adjudication, answers a different question.

## Review the denominator

The [title-group validation](https://workworry.com/research/occupation-title-classification-validation-2026/) reviewed 246 complete descriptions with a blinded AI reviewer. Exact family agreement among 185 unique candidate-group reviewer roles was 54.33% design-weighted (95% interval 47.32%–61.47%). The reviewer came from the same model family. This was agreement, not a gold-standard accuracy estimate.

For every result, record the snapshot time, eligible frame, selection method, sample size and unit. Mark partial records unknown where an absent statement cannot be established. Keep suppressed cells distinct from zero.

## Make a claim reproducible

Freeze the codebook and detector before the holdout. Preserve the sampling rules, version identifiers and aggregate outputs. Report uncertainty from the sampling design and separately discuss classification error. Document exclusions and any changes after review.

Then write the narrowest claim supported by the evidence. If you counted source postings, say so. If you measured a mention, preserve that word. The [pay extraction validation](https://workworry.com/research/job-pay-extraction-validation-2026/) illustrates why endpoint precision and complete-record exactness need separate reporting.

My publication test is whether another reader can trace the claim to a dated source and explain what would change the conclusion.

## Test a disagreement before changing the label

Suppose one reviewer labels a tool as required and another labels it as preferred. Return to the sentence and record the wording each reviewer used. If the codebook does not cover mixed language, document the ambiguity before revising it.

Keep the original labels and the revised codebook version. Evaluate the change on a fresh holdout when available. Agreement after editing the examples can reflect familiarity with those examples.

Related analysis in this series covers [the research distribution approach](/notes/building-workworry-research-distribution/).
