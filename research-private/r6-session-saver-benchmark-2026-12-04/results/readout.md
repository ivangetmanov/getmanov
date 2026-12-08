# Results by user task

This report keeps live QA, current source fixtures, product listings, and untested products separate. No combined score is calculated. The new JSONL reference files were not supplied to the source test suite; that suite uses its pre-existing internal fixtures. The new reference inventory is ready for a future controlled cross-product run.

## Version-specific DOM compatibility findings

- The 2.66 QA report traces a 2.65 failure to a newer ChatGPT DOM where the assistant heading marker and the actual answer body were nested in different descendants. The earlier adapter only examined direct children. On the supplied live chats, assistant-body discovery failed; the report also records that the 2.65 source fixture lost assistant content in all six modes. Last-N could not form completed pairs; Entire Chat and Current Position could return user-only output. The latter six-mode outcome is explicitly a source-fixture result, not six separately reproduced live failures.
- The 2.66 candidate maps the answer body within its owning semantic unit and preserves delayed message ordering using known neighboring messages. Its controlled fixtures cover wrapped bodies, delayed hydration, loading states, and exact content.
- The same report describes a virtual-history boundary risk: repeated scroll movement alone could be mistaken for progress or for the top of a short conversation. The candidate’s Last-N recovery waits for new history depth, scroll-range growth, unique messages, or completed pairs before stopping; the visible source phrases “Loading older messages” and “Unable to load history” are treated as incomplete-state signals. That text matching is documented as English-only, so other source locales remain unknown.
- The 2.67 media hotfix covers a different new-DOM shape: image upload cards are siblings of an empty user text container, and there is no user-message bubble. Discovery based only on the bubble omitted the user turn and mis-associated the next answer. The candidate adds semantic user-unit discovery, deduplication, attachment counts, and a stable image-only placeholder without downloading image binaries.
- The 2.67 fixture suite passed those regression cases. Its real-interface evidence is limited to the historical three-pair image chat and other prior runs. Current DOM compatibility has not been independently rechecked in a new production session.

## Save one ordinary or long conversation

The current Session Saver 2.67 extractor passed the extension’s synthetic 584-pair fixture cases in the source suite: 1,168 expected message records, 1,168 present, exact order and pair association. This validates the shipped extractor’s behavior under the suite’s controlled DOM/scroll model. It does not establish current ChatGPT production-interface performance.

The historical product page says one real manual test produced 584 Q&A pairs, but the original transcript/export and independently checked source inventory were not found. The page itself describes this as one test and warns that it is not a guarantee.

## Save recent messages or a slice around the reading position

Historical 2.66 visible QA recorded exact Last 10, Last 20, and Last 30 results at 20.7, 41.4, and 72.8 seconds. Current Session Saver 2.67 has fixture coverage for the same scopes, but this round has no current live UI timing.

The popular 6.18.0 ChatGPT Exporter listing advertises per-message selection, range selection, and several output formats. The 1.1.2 experimental listing advertises selected messages and answers-only output. Those are differentiated listed controls; neither was run, so no comparative accuracy or speed claim follows.

## Background-tab reliability and silent loss

The strongest confirmed weakness in the located historical evidence is the 2.66 hidden Last 20 run: it produced a count of 20 pairs while an independent source walk found four intervening source pairs skipped. The report does not retain exact exported IDs, duplicates, or terminal status. A hidden Last 10 media run did preserve all three pairs but reported incomplete because it could not confirm the short-chat boundary.

The 2.67 source tests model hidden-tab timing and pause virtualized boundary confirmation until the tab returns to foreground. This is a fixture mitigation test, not proof that the known live gap is fixed. The 2.67 media QA note still calls the hidden-tab missing-pairs defect a release blocker. The live Store listing now says 2.67, so its older publication-hold wording is historical; no follow-up live pass proving the blocker resolved was found.

## Images and richer content

The 2.67 historical image comparison documents a real three-turn fix: the earlier 2.66 candidate missed an image-only user turn and merged its answer into the prior pair; 2.67 detected the semantic user unit, represented two attached images with a placeholder/count, and restored three exact Q&A pairs in about nine seconds. The text export does not contain the image binaries.

The new rich-text fixture gives future cross-product runs stable code, table, link, heading, and list expectations. The located Session Saver release suite focuses on extraction and Q&A/TXT boundaries; it does not establish visual preservation for those rich structures. No competitor formatting or image-embedding claim was measured.

## Recovery and branching

Session Saver source tests cover persisted checkpoints, popup rehydration, incomplete results, worker restart, and cancellation isolation. Historical live notes propose close/reopen and recovery checks but do not document a full current-version live recovery measurement. Branch/regeneration behavior is not claimed in the Session Saver listing and was not tested; products that support branch selection should be compared against the branch-specific fixture.

## Account-wide backup, sharing, and manual copying

The official data export is the better documented account-archive route. It gives a ZIP with chat history and other account data, but the help page says it can take up to seven days and the settings download link lasts 24 hours. The listed account/workspace eligibility excludes logged-out, Business, Enterprise, and Healthcare settings export, with Edu conditions. The official instructions do not present a one-conversation file selector.

Shared links are for viewing a shared snapshot or, when available, an individual response. Personal-account links can be opened by anyone with the link and later messages do not automatically appear. They solve sharing, not private local archival.

Manual copying avoids extension permissions and can be efficient for a short excerpt. Long virtualized history and formatting behavior were not measured here.

## Description accuracy and privacy

- **Confirmed stale description:** the current public Session Saver page labels the feature section v2.65, while the public Store listing says v2.67.
- **Unverified current long-history claim:** the Store listing says older dynamically loaded history can be collected. The source fixtures support the extraction logic in a controlled harness, but current production behavior was not tested. The historical hidden Last 20 gap and the unarchived 584-pair manual test do not establish gap-free current exports.
- **Unsupported output formats are unavailable, not failures:** Session Saver lists local TXT export and separate question/answer copying; PDF, Markdown, and JSON export are not listed for it.
- **Evidence-bounded 584 claim:** one historical result exists, but its raw source/export is missing; it should remain explicitly a single test, not a general completeness guarantee.
- **Background wording:** “close the popup, keep saving” is listed as a feature. Historical hidden-tab QA shows that continued progress/counts did not guarantee a gap-free export. The page’s completeness caveat is useful, but current background completeness remains unverified.
- **Session Saver permission/network review:** local manifest shows activeTab, scripting, storage, unlimitedStorage, and optional getmanov.com host access. Source code has a consent-gated telemetry endpoint for coarse lifecycle and usage categories. The source suite tests default-off consent and excludes message content and job identifiers. This is static/source-test evidence; no current runtime network trace was captured.
- **Competitor claims:** Store descriptions and privacy disclosures are not runtime observations. In particular, the AI Chat Exporter listing says that PDF rendering sends chat HTML to its renderer and that it is not stored; this was not independently observed. The experimental selective exporter says all-sites host access; it was not installed.

## Unknown or not tested

No current ChatGPT production UI exports were run for any candidate. The suite did not supply elapsed user-facing export times, browser version, account plan, or network traces. Competitor message completeness, duplicate behavior, Q&A association, interrupted recovery, branch behavior, permissions beyond disclosed listing text, and live free-tier restrictions remain unmeasured. See *benchmark-matrix.md* for the per-product record.

