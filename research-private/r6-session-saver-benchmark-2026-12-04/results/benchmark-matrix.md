# Evidence matrix

No combined score is calculated. “Not measured” is distinct from failure.

## Session Saver: current source fixtures

| Task | Version and evidence | Expected → exported | Missing / duplicates | Order / Q&A association / text | Media and result reporting | Time | Manual actions / recovery |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| Entire Chat, synthetic long case | 2.67 source suite; internal generated fixture | 1,168 → 1,168 messages / 584 pairs | 0 / 0 | Exact order, pair association, and fixture text | Completed in controlled harness | In-memory harness time is not a UI export timing | Not a user workflow; separate recovery cases pass in suite |
| Mixed media and image-only turns | 2.67 source suite; internal DOM fixtures | 6 → 6 messages / 3 pairs | 0 / 0 | Exact order, association, and expected placeholders | Two-image-only question remains a distinct turn; no image bytes in fixture | Not a UI export timing | Not measured as a user workflow |

These cases use the source suite’s own generated fixtures. The new JSONL reference inventory in this folder was not passed into that suite.

## Session Saver: historical live QA

| Task | Version and evidence | Expected → exported | Missing / duplicates | Order / Q&A association / text | Media and result reporting | Time | Manual actions / recovery |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| Entire Chat, 584 Q&A statement | Historical product-page statement | 584 pairs claimed | Original source inventory/export not found | Not independently rechecked | Page calls it one real manual test and says it is not a guarantee | Not recorded | Not recorded |
| Entire Chat, three-pair image conversation | 2.67 live QA report | 6 → 6 messages / 3 pairs | 0 / 0 reported | Exact question order, answer association, and TXT against per-turn reference | Two-image-only user turn retained as a placeholder/count; image binaries not reported in TXT | About 9 seconds | Manual actions/recovery not recorded |
| Same image conversation, earlier baseline | 2.66 candidate live QA report | 6 → 5 messages / 2 pairs | 1 user turn missing; duplicates unknown | Exact question, order, and answer alignment failed; middle response merged into prior answer | Image-only middle question missing | About 9 seconds | Manual actions/recovery not recorded |
| Visible Last 10 | 2.66 candidate live QA report | 20 → 20 messages / 10 pairs | 0 / 0 reported | Exact source text, order, and boundaries | No media in report | 20.7 seconds | Manual actions/recovery not recorded |
| Visible Last 20 | 2.66 candidate live QA report | 40 → 40 messages / 20 pairs | 0 / 0 reported | Exact source text, order, and boundaries | No media in report | 41.4 seconds | Manual actions/recovery not recorded |
| Visible Last 30 | 2.66 candidate live QA report | 60 → 60 messages / 30 pairs | 0 / 0 reported | Exact source text, order, and boundaries | No media in report | 72.8 seconds | Manual actions/recovery not recorded |
| Current Position Down | 2.66 candidate live QA report | 13 → 13 messages | 0 / 0 reported | Exact source text, order, and boundaries | Seven user and six assistant messages; tail includes an unanswered question | 1.8 seconds | Manual actions/recovery not recorded |
| Hidden Last 20 | 2.66 candidate live QA report | 20 pairs returned; exact expected IDs not retained | Four intervening source pairs missed; duplicate count unknown | Source walk exposed a gap; count did not establish completeness | Terminal status not recorded; the report says the defect was not isolated or repaired | Not recorded | Manual actions/recovery not recorded |
| Hidden Last 10, short media chat | 2.67 live QA report | 3 → 3 pairs | 0 / 0 | Exact content retained | Explicitly reported incomplete because the short-chat boundary was not confirmed | Not recorded | Recovery not recorded |

The 2.66 timings are not current 2.67 measurements. Historical browser and operating-system versions were not preserved.

## Competitors

| Product and exact ID | Current listing evidence | Product result | Why no actual result is reported |
| --- | --- | --- | --- |
| ChatGPT Exporter, ilmdofdhpnhffldihboadndccenlnfll | Featured; 200,000 users; 6.18.0; selected messages/ranges and multiple formats; PDF has a free daily quota | Not tested | No extension was installed or granted access to a test ChatGPT conversation |
| ChatGPT Exporter, ioddojinokkfofhfcmenbodonlbkagii | 6 users; 1.1.2; selected messages, all captured messages, or answers only; all-sites host access disclosed | Not tested | All-sites host access requires a permission review/approval gate |
| ChatGPT Exporter, pfmeamhecfkghkikmedeebkihehfbkbi | 656 users; 1.5.1; whole-history and Projects archive to Markdown/JSON; optional files/images | Not tested | Account-wide task; no extension installed or runtime observed |
| AI Chat Exporter, dhjbkabkopajddjinfdlooppcajoclag | Featured; 3,000 users; 1.1.7; current-chat and batch export; listing says PDF HTML goes to a renderer server | Not tested | No extension installed; network and output claims remain publisher disclosures |

Store metrics, capabilities, privacy disclosures, and free-tier statements are recorded in *../product-candidates.md*. They are not benchmark measurements.

## Native alternatives

| Method | Task supported by documentation | Measured export result | Timing/actions and restrictions |
| --- | --- | --- | --- |
| ChatGPT account data export | Account archive ZIP with conversation history and other account data | Not tested | Official help gives six web steps to request; email/SMS delivery can take up to seven days; settings link expires after 24 hours; some managed workspaces cannot self-serve |
| Shared link | Viewable conversation snapshot or, where available, individual response | Not tested | Five desktop web steps to share; personal-account link is viewable by anyone with it; not a local file |
| Manual copy | A selected answer or visible excerpt | Not tested | No extension permission; long virtualized history and formatting not evaluated |

