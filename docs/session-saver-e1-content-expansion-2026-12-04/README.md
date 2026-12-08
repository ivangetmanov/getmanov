# Session Saver E1: Knowledge and Scenario Coverage Expansion

**Prepared:** December 5, 2026  
**Evidence cut:** December 4, 2026  
**Scope:** New English informational resources and supporting research only. No production release or deployment.

## Outcome

Two complete, source-linked guides were added as new Astro article routes:

1. [How to Find One Chat in a ChatGPT Data Export](/Users/ivangetmanov/PycharmProjects/plagins/getmanov/src/pages/notes/find-chatgpt-conversation-in-data-export/index.md) explains the current OpenAI export viewer, how to search the local archive for one conversation, how older exports differ, and where the viewer stops short of producing a one-chat file. It serves the independent post-download task in R2 scenario S18 and the export-viewer topic K15.
2. [How to Find a Missing ChatGPT Conversation](/Users/ivangetmanov/PycharmProjects/plagins/getmanov/src/pages/notes/find-missing-chatgpt-conversation/index.md) distinguishes account/workspace mismatch, Search, locked chats, archived chats, unsaved Temporary Chats, service incidents, and deletion. It serves S25 directly and S24/S26/S28 as adjacent states.

These are focused task guides, not a new export-method comparison or a claim that Session Saver supports account archives or chat recovery. The existing R2 matrix and page coverage are carried forward into the E1 reconciliation artifact; they were not recreated from scratch.

During implementation, E1 read the shared E2 edits to A06 and A22. A06 now includes updated export-viewer, eligibility, account-transfer, and missing-chat context; A22 now contains the reusable handoff template. The E1 handoff requests only the remaining cross-links and a small alignment to the viewer-search task, and E1 did not edit those shared files.

## Editorial decisions

- **Standalone resource:** Finding one conversation in an already downloaded account ZIP is a post-export task with its own entry query, steps, privacy boundaries, and expected output. A06 currently compares account export with one-chat methods but does not teach the current viewer workflow. The December 4 autocomplete and SERP observations show “export viewer” and “open export ZIP” as distinct refinements; those observations establish query phrasing, not search volume.
- **Standalone resource:** Diagnosing a missing conversation is a state-identification task, not an export-format choice. The official help article now gives a multi-step checklist, and R2 G04 observed users asking how to find archived chats and recover deleted chats. The guide answers those distinct questions without implying a recovery capability.
- **Existing-page addition for E2:** Cross-provider handoff and new-chat continuation belong in A22 first. R2 recommends adding a reusable handoff template there; K22 is a medium-priority hypothesis with no measured query volume, and the observed A22 task already includes reuse as context for another AI prompt. No separate cross-provider URL was created.
- **Existing-page addition for E2:** Account transfer, workspace eligibility, broad export choice, temporary-chat saving, privacy, and extension permissions are routed to A06, A05, A20, and other existing owners. No near-duplicate URLs were created.
- **Evidence required before a new public claim or utility:** A completeness checker or “complete export” guide needs a repeatable first/middle/final and rich-content benchmark. R2 and R4 do not establish a neutral completeness oracle. Current product hotfix notes record a hidden-tab missing-pair defect; a nonzero pair count is not proof of completeness.
- **E3 scope:** Multi-format, competitor, bulk conversion, organization, and category-level comparisons remain with E3. These two guides are service-specific how-to resources rather than category references.

## Deliverables

- [Reconciled scenario-to-content coverage matrix](scenario-content-coverage.csv) — all 48 R2 scenarios with their original profile and evidence references, current mapped pages, coverage assessment, owner, decision, destination, and rationale.
- [Source register](source-register.csv) — internal research inputs and primary sources used for the new guides and ownership decisions.
- [New URL and internal-link inventory](new-url-link-inventory.csv) — route purpose, scenario mapping, contextual outbound links, and requested inbound integrations.
- [Integration handoff](integration-handoff.md) — concrete actions for E2, E3, and E4, with file ownership preserved.
- [Coverage matrix generator](build_coverage.py) — reads the unchanged R2 inputs and regenerates the derived CSV without editing those inputs.

## Evidence and date discipline

The report and public page copy use a December 4, 2026 evidence cut. The files were prepared on December 5. Official support pages are volatile; the relevant facts are linked in each guide and marked as checked December 4 in the source register. Search interfaces were observed from Serbia and at least one session was personalized. SERP and autocomplete observations are not volume data. R4 observed user-authored prompts and visible answer sources; any inferred or hypothetical query fan-out remains explicitly separate.

R1’s November metrics remain historical context, not December results. They were not used to claim current traffic or conversion lift from these new routes.

## Coverage gained and next opportunities

- **Topic coverage:** The site now has a practical guide for searching the official account-export viewer and a state-based guide for chats missing from the sidebar. The articles distinguish the current viewer from older export files, account archive search from selected-chat extraction, and account/search/archive/locked/temporary/service/deleted states.
- **Scenario coverage:** S18 now has its own post-download workflow. S25 has a focused missing-chat decision path; S24, S26, and S28 are covered as adjacent archive/deletion/closed-temporary states, not as four separate URLs.
- **Factual coverage:** The new pages document the current OpenAI viewer steps and local-processing statement, older chat.html exports, export eligibility/timing/link expiry, Search and locked-chat visibility, archive reversibility, unsaved Temporary Chat behavior, deletion non-recovery, and support escalation boundaries.
- **Retrieval coverage:** R2 observed refinements included “export viewer” and “open export ZIP”; its archive/deletion SERP asked how to find archived chats and recover deleted chats. Those observations support distinct user tasks and page phrasing, but do not establish query volume, ranking, or AI citation lift.

Highest-value next work is (1) the first/middle/final and rich-content export benchmark, because completeness is a trust-critical product boundary and existing hotfix evidence includes a hidden-tab omission; (2) maintain A22’s newly added handoff brief through E2 integration and cite destination-provider limits only after source checks; and (3) consider a local archive inspector only after defining safe parsing, current export fixtures, and result-validation behavior. The latter two are not part of this E1 implementation. Measure discovery after the new routes are integrated and indexed; no performance impact is claimed here.

## Verification status

The final Astro build passed and generated 121 pages, including both new routes. The repository link checker passed after the build completed: 122 pages checked, with all internal links, anchors, and images resolving; the only page without an incoming content link was the existing /404 route. The first link-check attempt overlapped the clean build and read an incomplete dist; it was rerun sequentially and passed. The Notes index is shared E4-owned architecture; the new routes still need category-list entries during coordinated integration. Astro routes and sitemap generation are automatic from the new page files.
