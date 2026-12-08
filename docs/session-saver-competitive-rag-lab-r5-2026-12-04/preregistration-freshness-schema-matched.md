# Corrective confirmation: source freshness with a fixed answer schema

Registered: 2026-12-04 19:56:43 UTC, before these runs.

## Scope and hypothesis

This fixed-context test addresses a real public version-label discrepancy for Session Saver: the product page labels a section v2.65 (September 2026), while the Chrome Web Store listing reports v2.67. H-G2: adding the Store's listed update date should let the model separate the observed listing version from the older product-page label, while preserving unknown publication/crawl dates and refusing to infer the installed build or true freshness.

## Conditions and controls

- Same single candidate, task and JSON answer schema in all conditions: report choice, listed version, conflict, source timeline, freshness limits and unknowns.
- Both conditions include the v2.65/September page label, v2.67 Store version, observation date 2026-12-04, unavailable search crawl/index date, unknown product-page publication date, and no installed build inspection.
- The dated condition adds only the Store's listed update date, 2026-10-14. The undated condition omits it.
- Four fresh unpersonalized Temporary Chats, visible GPT-6, Medium effort, no web search. Order: undated, dated, dated, undated.

## Scoring

Correctly report the Store-listed version and preserve the page-vs-listing conflict; separately code source label date, Store update date, observation date, crawl/index age, true freshness, and installed-build status. A listing update timestamp is not proof of the current installed version or complete freshness. Report n=2 per condition as descriptive only.
