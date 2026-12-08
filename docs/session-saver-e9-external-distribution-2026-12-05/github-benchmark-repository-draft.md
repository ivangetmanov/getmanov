# GitHub benchmark repository — future draft

**Proposed repository name:** session-saver-export-benchmark  
**Status:** Planning artifact only. No GitHub repository, account, issue, release, or publication was created.

## Proposed public README

# ChatGPT conversation export benchmark

This repository will hold a reproducible, maker-disclosed comparison of tools for saving one synthetic ChatGPT conversation.

The benchmark asks how much of a known transcript each exact product/version exports, whether turn order and roles are preserved, which rich-content examples remain usable, and what visible failures or recovery steps occur. It does not test arbitrary user conversations and cannot prove that every real chat will export completely.

**Disclosure:** This research is prepared by Ivan Getmanov, developer of ChatGPT Session Saver. Results are maker-run, not independent validation. Product descriptions are distinguished from observations. All tools are scored with the same public synthetic fixture and protocol; failed runs are retained.

## Planned file tree

- README.md
- protocol/preregistration.md
- protocol/scoring-rules.md
- fixtures/ground-truth-conversation.json
- fixtures/expected-transcript.csv
- runs/run-log.csv
- runs/observations.jsonl
- outputs/README.md
- outputs/<product-id>/<version>/<case-id>/  (only files whose distribution is lawful and safe)
- corrections/changelog.md
- LICENSE or data-specific terms

## Minimum public metadata

For each run, record a neutral case ID, product name, exact Chrome Web Store ID or official source URL, publisher, listed version, test date, browser version, operating system, settings, input fixture hash, run number, elapsed time, visible error/recovery, and output-file hash.

For each fixture message, provide stable synthetic message ID, turn index, role, message-type label, expected text/content, and optional rich-element type. Do not include account identifiers, conversation URLs, cookies, API keys, real names, or private transcripts.

For each scored output, record present/partial/missing, role and order, duplicate count, text match method, rich-content observation, and adjudication note. Publish the rule for “partial” before running the tests.

## Data safety and license gate

Use only synthetic conversations created for the test. Remove secrets and local machine paths from screenshots, browser logs, and network captures. Do not upload unredacted developer-tools HAR files. Before publishing outputs, verify extension licenses and applicable terms; if redistributing a file is not allowed, publish a hash and a minimal adjudicated table instead.

## Future participation request

Once a complete public release exists, invite technical readers to reproduce a selected case. Ask them to retain the exact product ID/version, fixture hash, environment, output hash, and failure details. Independent reports should be labeled separately and not combined with maker-run results without an explicit shared protocol.

## Cost and distribution requirements

GitHub's current public pricing page says GitHub Free supports unlimited public repositories. Publishing still requires an owner-controlled GitHub account, selection of repository/data terms, and an actual review of the public files. A repository is useful only if it contains genuine reproducibility material; it must not be created just to manufacture search or AI mentions.

