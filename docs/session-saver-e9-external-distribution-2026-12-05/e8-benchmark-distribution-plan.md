# E8 comparative benchmark — distribution plan

**Status:** Planning only. E8 experiments and findings are not present in this package. Do not quote predicted winners, completeness percentages, safety conclusions, or performance outcomes.

## What to make public after the experiment

1. **Preregistered method:** tested question, products included, exact Store IDs, browser and operating system, inclusion rules, fixture design, expected message sequence, repeat count, scoring rules, exclusions, and failure handling.
2. **Non-sensitive fixture:** wholly synthetic conversations with stable message IDs, clearly labeled expected content, and no copied user chat. Include plain text, repeated phrases, code, tables, links, and rich elements only when the expected output can be adjudicated.
3. **Versioned observations:** actual saved outputs, run date, extension ID and version, product settings, visible errors/recovery, elapsed time, and exact platform/browser. Preserve failed and partial outputs instead of dropping them.
4. **Reproducibility material:** a script or manual steps to generate the same fixture, scoring sheet, raw structured observations, and a plain-language method. Explain which product behaviors come from vendor pages and which were observed during testing.
5. **Correction log:** date corrections, retain the original observations, and explain any reruns. Never silently replace failed data.

## Destination sequence

### A. GitHub public repository — primary method and dataset home

**Audience:** extension developers, technical users, security researchers, and independent replicators.  
**Why this is relevant:** R3 observed GitHub as a source in one unbranded response for a privacy-sensitive/local-export prompt. R7 also observed an open-source exporter repository in an answer source set. This is evidence of technical-source eligibility in a small sample, not a promise of discovery.  
**Proposed content:** repository README, preregistration, synthetic fixture, expected-output files, scoring code or spreadsheet, observed result CSV/JSON, captured failures, license/usage terms, and dated changelog.  
**Cost/requirements:** GitHub Free currently allows unlimited public repositories. An owner-controlled account, a public repository, and deliberate file/license review are required. Do not include real chats, credentials, session cookies, customer data, or unredacted network captures. No repository is created in this task.

### B. Medium technical article — method first, results only after E8

**Audience:** people comparing ChatGPT exporters and practical AI workflow tools.  
**Evidence:** Medium sources appeared in 4/10 R3 unbranded answers; one exact Medium exporter comparison was observed in R-003.  
**Proposed article:** explain the test question, fixture, expected transcript, scoring method, observed limits and how readers can reproduce it. Link the GitHub materials. Put the maker disclosure near the top.  
**Cost/requirements:** Medium says a paid membership is not required to write. It requires an account. Current rules prohibit stories primarily written to drive external traffic or rankings; do not copy the owned E3 comparison or treat a product CTA as the article's purpose. A paywalled story is not ready: Medium's current paywall policy excludes work that is mostly AI-generated with little human editing, fact-checking, or original contribution. This draft is AI-assisted and requires substantial human review and original additions before any publication.

### C. YouTube demonstration — show procedure and output, not unsupported results

**Audience:** viewers seeking a visual guide to saving or comparing one long ChatGPT conversation.  
**Evidence:** YouTube source cards appeared in 3/10 R3 unbranded answers, with one explicit citation. R7 observed a Tech is Easy ChatGPT-to-PDF tutorial in a Google AI source card.  
**Proposed content:** use a synthetic fixture, show one workflow end-to-end, then open the output and show the anchors used to check it. A separate E8 comparison video can show test configuration and observed results after those results exist.  
**Cost/requirements:** No publishing fee or owner channel was verified in this review. YouTube requires an owner Google/YouTube channel and adherence to Community Guidelines. Paid brand placement or sponsorship requires the platform's paid-promotion declaration. No upload or creator contact is part of this package.

### D. Independent replication — open, low-pressure invitation

**Audience:** extension users, researchers, and developers who want to repeat a result or test another exact tool version.  
**Proposed route:** once the GitHub repo exists and the data is scrubbed, invite comments/issues and independent forks through the repository's normal public mechanisms. Ask for the product ID/version, environment, expected file, raw output, and failures. Ask for a replication, not a positive endorsement. Do not pay for favorable outcomes or preselect only successful results.
**Cost:** no fee displayed for public GitHub participation. Time to review and respond is not estimated.

### E. Editors and creators — only after the result is complete

**Evidence of a specific audience:** the exact Tech is Easy video observed by R7 teaches a PDF workflow, while Session Saver is TXT-only. This is adjacent coverage, not a perfect fit. R3's YouTube citations confirm video as a possible answer source, but do not establish a particular creator's interest or commercial terms.

**Approach:** use the prepared creator brief only if the channel has a current video on long-chat export or viewers ask for a TXT alternative. Offer the same public fixture and results to any reviewer. Give the reviewer editorial control, include the maker relationship, and never request a favorable verdict. No contact route, fee, or acceptance was verified; no message was sent.

### F. Exact competitor comparison pages — do not seek a favorable insertion

Backrun and BackupMyAIChat publish vendor-controlled comparison articles; Clarishot publishes an openly maker-disclosed methodology. These pages establish that concrete comparisons are useful, but they are not open editorial submission venues. Publish E8 independently, cite exact sources only when relevant, and do not describe any result as independent validation.

## Sequence and approval gates

1. **Before results:** approve the preregistration and synthetic-only fixture; do not market an outcome.
2. **After raw runs:** owner reviews files, product IDs/versions, privacy redactions, and score calculations.
3. **Before publication:** disclose maker authorship, separate claims from observations, publish the failures and limits, and verify all current platform rules and fees.
4. **Distribution:** release GitHub method/data first, then the Medium explanation and YouTube demo with reciprocal links. Offer the same package for independent replication.
5. **Measurement:** use existing GA4 referral/session reports and existing Store Dashboard reports where they expose relevant sources. AI citations, website sessions, Store listing visits, and installations remain separate outcomes. Do not add analytics events or new tracking to this plan.

## What must remain unpublished until measured

- Comparative completeness or accuracy percentages.
- A winning or “best” product conclusion.
- A claim that a product works across arbitrary long chats, hidden branches, or browsers.
- A privacy/security verdict inferred from a Store declaration or one network observation.
- Any recommendation to install based on the existence of a product profile alone.

