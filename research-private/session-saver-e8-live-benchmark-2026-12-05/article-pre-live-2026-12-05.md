# What we know—and still do not know—about ChatGPT export extensions

**Research date: 5 December 2026**  
**Disclosure:** This research was conducted by the developer of ChatGPT Session Saver. It is maker-run research, not independent third-party validation.

People choose a ChatGPT export tool based on a practical promise: the file should contain the messages they asked for, in the right order, with enough context and formatting to use later. Store listings describe many capabilities, but those descriptions do not establish that an extension captures every message in a long, dynamically loaded conversation.

This benchmark wave was designed to compare export results against a message-by-message reference inventory. It did not produce a new product export. In the isolated profile, the user had signed in to a blank temporary chat and Session Saver showed “Has access to this site.” The initial synthetic prompt attempt was interrupted when Chrome focus returned to the personal profile, leaving submission status unknown. The selected high-visibility competitor requested access to additional domains beyond ChatGPT, so its install was canceled. The setup record and test matrix are included so that no listing claim or synthetic fixture is mistaken for a new live result.

## What was tested in this wave

I created a clean Chrome profile called “Session Saver E8 Benchmark,” left Chrome sync signed out, and recorded Chrome 158.0.8127.89 on macOS 26.3. I installed ChatGPT Session Saver from the Chrome Web Store; the listed and installed version is 2.67. The extension had not been granted access to a ChatGPT page when this report was prepared.

I also opened the Chrome Web Store page for ChatGPT Exporter by ChatGPTExporter.com, Store ID ilmdofdhpnhffldihboadndccenlnfll. Chrome displayed a permission prompt asking to read and change data on chatgptexporter.com, chat.openai.com, and chatgpt.com. Because the approved test scope was chatgpt.com only, I canceled the install. No competitor permission was granted.

The user signed in directly after the temporary-chat URL reached ChatGPT’s login page. No credentials were entered by the researcher. The blank temporary chat is open, the sidebar is hidden, and the user’s account plan was not recorded. No synthetic prompt or export has been run. Therefore, the completed live work in this wave is limited to browser setup, product version verification, sign-in, and permission gates. There are zero new extension export runs.

## Evidence available before the new live comparison

R6, completed on 4 December, separates three types of prior evidence:

- **Synthetic source fixtures:** Session Saver 2.67 passed 215 of 215 source-suite tests. R6 reports exact extraction of 1,168 expected messages from an internal 584-pair synthetic fixture, with exact order and Q&A association. These tests used controlled DOM and scroll fixtures. The separately generated R6 JSONL references were not loaded into the suite, and the current ChatGPT production interface was not involved.
- **Historical live QA:** A developer-maintained report says Session Saver 2.67 exported a three-pair image conversation as six aligned messages in about nine seconds, representing an image-only user turn with a placeholder/count. The original export and transcript were not located, so this result is not independently reproducible from the files retained.
- **A historical weakness:** A 2.66 hidden-tab Last 20 run returned 20 pairs while an independent walk through the source conversation found four intervening pairs missing. The report does not preserve exact expected and exported IDs or duplicate counts. R6 found no later live run proving that the current 2.67 build closes this gap.

The product page still labels a feature section “v2.65,” while the Chrome Web Store listed v2.67, updated 14 October 2026. The page’s 584-pair statement describes one manual test and warns that it is not a guarantee. The R6 files did not contain that test’s original export or an independent expected-message inventory. The 2.67 source release note still identifies the hidden-tab missing-pairs issue as a release blocker and requires further live background and long-chat checks.

These results support a narrow conclusion: the current Session Saver extractor passed its own synthetic tests, and earlier developer-run live QA reported both a 2.67 image-only success and a 2.66 background-tab loss. They do not establish current long-chat completeness in today’s interface.

## Competitor capability claims are not performance results

The Chrome Web Store listing for ChatGPT Exporter by ChatGPTExporter.com, version 6.18.0, advertises selected responses, range selection, PDF, Markdown, TXT, CSV, JSON, and preservation of rich content. It says PDF exports have a free daily limit of three, with additional use available for a fee. These are listing statements, not measured export results. Since the extension was not installed, its output completeness, formatting fidelity, and duration remain unknown.

A separate selective-export listing, ChatGPT Exporter by ChatGPT Extensions, version 1.1.2, advertises individual message selection and several formats. Its listing says it declares all-sites host access; it was not installed. Similar product names refer to different extensions, so a benchmark must retain each Store ID.

The R3 live AI-search pilot observed “ChatGPT Exporter” in four of ten answers and “AI Toolbox” in five of ten. Those small response counts describe that prompt sample, not market share or product quality. R3 did not uniquely resolve every name to a Store ID and did not operate any extension. R5 also did not install extensions; it measured product choice after product facts were supplied to the model. Neither study is used here as performance evidence.

## How the benchmark will judge an export

The R6 references provide fixed message IDs and expected text. For each future run, the export will be compared against the entire expected ordered sequence. The review will count missing and duplicate messages, verify beginning/middle/end coverage and Q&A association, and check rich content and message boundaries. A progress indicator, success message, or matching pair count will not be treated as proof of completeness.

Planned cases include 6- and 30-pair complete exports, a 584-pair dynamically loaded fixture if it can be seeded feasibly, exact recent 10/20/30 scopes, Up/Down reading-position slices, code/tables/links, image-only user turns, foreground and background behavior, and interruption/recovery. Each run will record browser and OS versions, exact Store ID and extension version, account/workspace conditions, manual actions, duration, terminal status, raw output, and artifact hash.

## What this report does not establish

No new product passed or failed an export test in this wave. “Not run” is distinct from failed. Session Saver’s arbitrary non-adjacent message selection is not advertised in its listing; the listing instead describes whole-chat, recent-pair, and current-position scopes. That scope difference is not a test failure. The competing exporters’ selection and formatting claims remain untested.

This report does not compare extension privacy at runtime. Chrome’s Store disclosures, vendor privacy statements, source review, and observed installation permissions are different evidence types. The E8 setup did not capture network traffic. No account-wide OpenAI export was requested because it would include data outside the synthetic test and is not comparable to a one-chat extension.

## Next step

The isolated profile had a blank temporary chat and Session Saver showed “Has access to this site.” The first synthetic prompt attempt was interrupted when Chrome focus returned to the personal profile. Because the isolated chat could not be checked afterward, submission status is unknown; no export action was observed. Resume by rechecking the isolated profile before sending any further test input. The selected high-visibility competitor remains excluded because its requested origins exceeded the approved scope. Any subsequent live result should be appended to the machine-readable ledger with its raw export and explicit evidence class.

The complete setup record, 72-row scenario-by-product ledger, R6 reference inventories, content comparison, and no-purchase next-wave budget are in the accompanying E8 research package.
