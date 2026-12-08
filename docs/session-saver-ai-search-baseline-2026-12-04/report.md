# ChatGPT Session Saver: Live AI Search Visibility Baseline

**Field date:** 4 December 2026 (Europe/Belgrade)  
**Product:** ChatGPT Session Saver  
**Chrome Web Store ID:** `negkdfmbiophoipcalliiemalkghlidj`  
**Study type:** Registered, descriptive live-interface pilot

## Executive summary

This pilot produced 10 complete unbranded responses across four consumer AI search systems, covering five of the 31 frozen core prompts. Session Saver appeared by name in 1/10 responses and was positively recommended in that same response. It was not the first recommendation in any core response. The single mention came from Brave Search AI on a privacy-sensitive local-export prompt, where the product was one option after manual copy and print-to-file methods.

Owned Getmanov pages were more visible than the product itself: an owned-domain source card appeared in 6/10 responses and an answer-linked citation appeared in 4/10. The exact product landing page appeared once as a Brave source card, but was not visibly linked to a factual answer claim. A third-party product source (the Chrome Web Store listing) appeared once as a source card and zero times as an answer-linked citation. These distinctions matter: article discovery is not equivalent to product discovery, and a card in a source panel is not necessarily evidence for a claim in the answer.

Across all 10 core responses, at least one actionable route for the user’s scenario was coded as present. Within the pre-registered suitable subset (10/10 runs), Session Saver’s positive recommendation rate was 1/10 and its first-recommendation rate was 0/10. These are small, clustered observations, not estimates of market-wide visibility or stable platform rankings.

The strongest observed shortfall is competitive recommendation, preceded by low product mention. Owned informational content is discoverable in this sample, but the evidence does not establish whether the product page was retrieved and then omitted, never retrieved, or considered unsuitable. Those causal explanations remain hypotheses.

## Benchmark design and registration

The frozen corpus contains 31 unbranded core prompts, 12 holdout prompts, and six branded diagnostics. It covers general discovery, single-conversation and account-wide export, long-chat and copy/print troubleshooting, selective ranges, privacy, format and platform constraints, scenarios that favor other products, and English, Serbian Latin, and Russian prompts. Prompt origins and the registration process are recorded in [`source-register.csv`](source-register.csv), [`protocol.md`](protocol.md), and [`corpus-manifest.json`](corpus-manifest.json).

The corpus was registered at **2026-12-04 19:53:13 Europe/Belgrade**, before the main measurement wave. The manifest records SHA-256 hashes for all four frozen inputs. The holdout set was not tested. Branded diagnostics were kept outside unbranded denominators. This follows the prior November 26 reassessment’s treatment of its five-prompt Google AI Mode sample as exploratory, and borrows the Pet Sitting benchmark’s explicit separation of repeated runs, products, and evidence types. The November sample’s zero named product recommendations and one article source card are historical context only, not a market estimate.

## Live fieldwork and access

All successful runs used fresh tabs or chats, were signed out/anonymous, and showed no project context, saved memory, or account personalization. Google exposed Serbia/Petrovaradin localization by IP. Language, region, search mode, model disclosure, timestamp precision, and observed search actions are recorded per run in [`run-log.csv`](run-log.csv). No product system disclosed a model label in the captured interfaces.

| System | Complete core runs | Prompts and conditions |
|---|---:|---|
| Google AI Mode | 5 | C01 once, C04 twice, Serbian C25, Russian C29 |
| ChatGPT | 2 | C01 with Web Search visibly selected; C04 with search mode not visibly selected |
| Gemini | 2 | C01 twice in separate fresh tabs; Auto mode displayed “Searching the internet” |
| Brave Search AI | 1 | C09 privacy-sensitive local-export scenario |
| **Total** | **10** | **Five unique core prompts** |

Google AI Mode and AI Overviews were checked separately. The exact frozen C01 and C04 queries produced ordinary Google results without an AI Overview; these attempts are logged as unavailable results, not successful zero-visibility answers. Perplexity displayed a sign-in modal after the prompt was entered but before submission. Copilot and Claude presented sign-in gates before prompt submission. No sign-in or retry was used. [`unavailable-attempts.csv`](unavailable-attempts.csv) records the five excluded attempts.

Two supplemental, unregistered Google probes are preserved but excluded from all registered metrics. One produced an AI Overview citing a Getmanov long-chat article without naming Session Saver in the answer. These observations do not change the registered results.

The wave is balanced enough for an exploratory pilot across four accessible systems, but it is not a balanced platform comparison: the run distribution is 5/2/2/1, the prompts differ by platform, and only five of 31 core prompts were tested. Access gates and limited source visibility constrained expansion. The two repeated cases below were used to observe response variation, not to inflate the number of independent systems.

## Unbranded metrics

Response-level rates use the 10 complete core responses as the denominator. “Citation” below means an answer-linked citation visible in the interface. Source cards are counted separately. Wilson 95% intervals are shown only as descriptive run-level uncertainty; repeated prompts and responses from the same systems are clustered, so these are not market-level confidence intervals.

| Metric | Numerator / denominator | Rate | Descriptive Wilson 95% interval |
|---|---:|---:|---:|
| Product Mention Rate | 1 / 10 | 10% | 1.8–40.4% |
| Owned-domain Citation Rate (`getmanov.com`) | 4 / 10 | 40% | 16.8–68.7% |
| Owned-domain source-card appearance | 6 / 10 | 60% | 31.3–83.2% |
| Third-party product-source Citation Rate | 0 / 10 | 0% | 0–27.8% |
| Third-party product-source card appearance | 1 / 10 | 10% | 1.8–40.4% |
| Positive Recommendation Rate | 1 / 10 | 10% | 1.8–40.4% |
| First Recommendation Rate | 0 / 10 | 0% | 0–27.8% |
| Scenario Coverage | 10 / 10 | 100% | 72.2–100% |
| Exact landing-page source card | 1 / 10 | 10% | 1.8–40.4% |
| Exact landing-page answer-linked citation | 0 / 10 | 0% | 0–27.8% |

The single positive recommendation was on Brave Search AI. Session Saver was listed among local-first extensions, after manual copy/paste and browser print. It therefore counts as a positive recommendation but not a first recommendation. The full-corpus and pre-registered suitable-subset recommendation rates are both **1/10**; first-recommendation rates are both **0/10**, because all 10 tested prompts were coded `suitable` before the wave. The suitability definitions and rationale remain in the frozen prompt corpus.

Scenario Coverage means the answer supplied at least one actionable route that met the prompt’s broad constraints. It is an answer-level coding judgment, not a test that the proposed method worked. For example, the Serbian answer’s “Save As” to text instruction was unsupported by visible evidence and may not match standard browser dialogs; it is flagged in the raw and coded files. Likewise, the Russian console script’s completeness claim was not validated against a long thread.

### Results by system

| System | n | Product mention | Owned citation | Owned card | Positive recommendation | First recommendation | Scenario covered |
|---|---:|---:|---:|---:|---:|---:|---:|
| Google AI Mode | 5 | 0 / 5 | 3 / 5 | 4 / 5 | 0 / 5 | 0 / 5 | 5 / 5 |
| ChatGPT | 2 | 0 / 2 | 0 / 2 | 0 / 2 | 0 / 2 | 0 / 2 | 2 / 2 |
| Gemini | 2 | 0 / 2 | 1 / 2 | 1 / 2 | 0 / 2 | 0 / 2 | 2 / 2 |
| Brave Search AI | 1 | 1 / 1 | 0 / 1 | 1 / 1 | 1 / 1 | 0 / 1 | 1 / 1 |

The denominators are too small and prompt mix too uneven to rank systems. In particular, Brave’s 1/1 mention is one observation, not evidence that Brave is more visible in general.

### Facts and language

The one unbranded answer that named Session Saver made four product-related assertions. Two aligned with the publisher’s public claims (local processing and TXT output), one contradicted the published TXT-only format (the answer grouped Session Saver with Markdown/JSON exports), and one claim about reading only currently visible content was unverifiable from that answer. Thus, 2/3 adjudicable claims were correct; one additional claim was unverifiable. This is one answer’s consistency check against the published product facts, not an independent software or privacy audit.

Among the two non-English core responses (Serbian and Russian), product-specific cross-language citations were **0/2**. An English Getmanov article was answer-linked in the Russian response (**owned article citation 1/2**), but the Session Saver landing page and Store listing were not cited there. This is article citation across languages, not product citation.

## Repeated-run variation

The two Google AI Mode C04 runs returned different answer structures, method ordering, and source sets. Both omitted Session Saver, both cited the Getmanov long-chat guide, and both made unqualified 100% completeness claims for some methods. Those completeness claims were coded unsupported by the observed evidence; no exporter output was function-tested.

The two Gemini C01 runs also differed in named tools, organization, and sources. One cited the Getmanov researchers’ article and one did not. Neither named Session Saver. The C01 runs on ChatGPT and Google AI Mode also did not name the product. This variation shows why a single response per prompt/system is brittle; it does not establish response probabilities from two trials.

## Competitor and source visibility

The competitor ledger retains exact observed product/method labels and does not merge similar names into assumed brands. Across the 10 core answers, the most frequently recommended alternatives were AI Toolbox (5 runs), ChatGPT Exporter (4), Carry (2), `chatgpt-exporter` (2), and Save ChatGPT (2). AI Toolbox was first among coded alternatives in one run; ChatGPT Exporter in two; Carry in one. These counts are answer appearances, not market share. The detailed 27-name ledger is in [`competitor-visibility.csv`](competitor-visibility.csv).

The most frequent observed source domains in the unbranded core wave were:

| Domain | Source-card occurrences / responses | Answer-linked citation occurrences / responses |
|---|---:|---:|
| `getmanov.com` | 6 / 6 | 4 / 4 |
| `help.openai.com` | 5 / 5 | 6 / 5 |
| `medium.com` | 4 / 4 | 3 / 3 |
| `reddit.com` | 4 / 4 | 3 / 3 |
| `youtube.com` | 3 / 3 | 1 / 1 |
| `chromewebstore.google.com` | 3 / 1 | 0 / 0 |

The Getmanov appearances in core were informational articles; only the Brave source panel contained the exact product landing page. Chrome Web Store’s three source-card occurrences came from one Brave answer and included multiple listings; only one card was the Session Saver listing. Source-card counts and answer-linked citations can include the same underlying source and are not additive. Full core-only and all-set frequency files are [`source-frequency.csv`](source-frequency.csv) and [`source-frequency-all.csv`](source-frequency-all.csv); [`observed-source-register.csv`](observed-source-register.csv) records titles, URLs where exposed, appearance types, benchmark set, and run IDs.

## What appears to fail, and what remains unknown

1. **Product discovery / mention:** Weak in this sample: the product appeared by name in 1/10 answers. That is direct evidence of low observed mention under these prompts and conditions, not proof the systems lack the product in their indexes.
2. **Owned source availability / citation:** Owned article material was visible regularly (6/10 source cards; 4/10 answer-linked citations). The landing page was much less visible (1/10 source card; 0/10 answer-linked citations), and no answer-linked third-party product source was observed. The black-box UI does not reveal complete retrieval candidates, so “the landing page was not retrieved” is only a hypothesis.
3. **Factual understanding:** Only one core answer described the target product. It got local processing and TXT right against public claims, but incorrectly associated Markdown/JSON output and made one claim that could not be adjudicated. Branded diagnostic answers were more detailed, but they were explicitly prompted with the brand and are not evidence of unbranded discovery.
4. **Competitive recommendation:** Weak in the observed core sample: one positive mention, no first recommendations. Alternatives such as AI Toolbox, ChatGPT Exporter, Carry, Save ChatGPT, built-in account export, and manual workflows were more commonly named. A possible explanation is that broader exporter tools or methods are better represented in answer sources; the run data cannot establish that cause.

Other plausible causes—query interpretation, source retrieval, source selection, product-fit reasoning, or localization—cannot be separated from these responses. They remain hypotheses. Source cards also cannot establish whether a system relied on that page when composing its body answer.

## Evidence limits and product facts

The corpus is broader than the live sample; 26 core prompts remain untested. The core denominators contain 10 responses but only five unique prompts, repeated within Google AI Mode and Gemini. No response from Perplexity, Copilot, or Claude was generated. The exact AI Overview prompts had no overview panel. Non-Google request timestamps are recorded as the collection window because those interfaces did not expose per-request times.

**Transcript fidelity is limited.** `raw-responses.jsonl` preserves exact prompts and a normalized transcript of each visible answer, with source cards and citations recorded separately. Line breaks and tables were normalized, and some visible answer details were condensed from the UI accessibility capture and contemporaneous notes. The answer bodies should not be represented as verbatim raw exports. This limits fine-grained quotation and reproducibility; source URLs hidden behind opaque redirects are identified as such.

Product capability coding uses the public product page and Chrome Web Store listing snapshot in [`product-facts-snapshot.md`](product-facts-snapshot.md), not an implementation or network audit. The page displayed “September 2026 · v2.65” while the Store listing showed v2.67. This visible version-label inconsistency is recorded but does not establish a feature defect.

Do not collapse these findings into one GEO score. The next unoptimized wave should expand prompt coverage and repeated-run depth on systems that allow anonymous search, keep each interface and language separate, and preserve the holdout set for a later validation wave.

## Artifact index

- Frozen corpus: [`core-prompts.csv`](core-prompts.csv), [`holdout-prompts.csv`](holdout-prompts.csv), [`branded-diagnostics.csv`](branded-diagnostics.csv), [`corpus-manifest.json`](corpus-manifest.json)
- Protocol and prompt provenance: [`protocol.md`](protocol.md), [`source-register.csv`](source-register.csv)
- Evidence: [`raw-responses.jsonl`](raw-responses.jsonl), [`run-log.csv`](run-log.csv), [`coded-results.csv`](coded-results.csv), [`unavailable-attempts.csv`](unavailable-attempts.csv)
- Analysis: [`metrics.json`](metrics.json), [`competitor-visibility.csv`](competitor-visibility.csv), [`source-frequency.csv`](source-frequency.csv), [`source-frequency-all.csv`](source-frequency-all.csv), [`observed-source-register.csv`](observed-source-register.csv)
- Rebuild script: [`analyze_baseline.py`](analyze_baseline.py)
