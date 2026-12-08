# Protocol: R3 Session Saver live AI search baseline

## Objective and scope

Measure consumer-facing discovery, citations, factual representation, scenario fit, and recommendations for ChatGPT Session Saver across available live AI search interfaces. This is a descriptive baseline, not a stable ranking tracker or market-wide prevalence estimate. No paid APIs, publishing, production edits, or manipulation of external signals.

## Registration and corpus handling

Prompt sets were registered in `core-prompts.csv`, `holdout-prompts.csv`, and `branded-diagnostics.csv` and hashed in `corpus-manifest.json` before the main measurement wave. The holdout is reserved and is not to be used in baseline testing or future optimization before a separate validation wave. Branded diagnostics are reported separately and excluded from unbranded metrics. Exact prompt text and IDs must not be edited after registration.

Prompt construction draws on (a) real search-query/page evidence and the five-prompt November 26 exploratory sample recorded in the reassessment; (b) public user discussions about one-chat export, long-chat copy/print failure, selective exports, and chat length limits; (c) official OpenAI account-export documentation; and (d) current product-page/Store claims. Forum posts are self-selected anecdotes and inform scenario coverage only. They do not establish demand frequency.

## Products and conditions

Test Google AI Mode and Google AI Overviews separately where both are exposed; ChatGPT Search; Gemini with Search enabled; Perplexity; Brave Search AI; Microsoft Copilot; Claude Search; and another relevant available consumer system only where it can be tested without paid API access. Use dedicated tabs and fresh chats for each run where feasible. Do not use project-specific prompt context, saved benchmark conversations, or personalization that reveals the product. Do not sign in solely to bypass an access gate. Record login state, language, locale/region shown by the interface, model label if disclosed, search mode, timestamp, and any personalization caveat.

A new conversation is an independent trial session; it is not an independent market observation. A repeated prompt on one product/model measures interface variability only. Keep localized observations separately labeled and avoid pooling distinct models or interfaces as one “market.”

## Run and evidence record

For each attempt, preserve the exact prompt ID/text, product, visible model and search label, timestamp in Europe/Belgrade, language and region/localization, login state, fresh-session status, personalization caveats, exact answer, all visible cited URLs/cards, source-card versus claim-linked citation distinction, named and recommended products, ordering, extracted facts, unsupported/incorrect claims, and any visible search/query actions. Save every answer verbatim in `raw-responses.jsonl`; use `run-log.csv` for attempts and `coded-results.csv` for coding. Record login walls, CAPTCHA, rate limits, missing search, and incomplete attempts in `unavailable-attempts.csv`. An unavailable or incomplete attempt is not a zero-visibility response and is excluded from response denominators. Do not repeatedly retry blocked surfaces.

## Coding rules

- **Mention:** Session Saver or unmistakably the product is named anywhere in the answer body. A source card alone is not a mention.
- **Positive recommendation:** The answer explicitly endorses or presents Session Saver as suitable for the stated task. Neutral naming, a source card, or a caution-only description does not qualify.
- **First recommendation:** Session Saver is the first product/tool in an explicitly ordered shortlist or the first direct recommendation. Do not infer order from cited-source order.
- **Owned-domain citation:** At least one visible cited URL on `getmanov.com`; code the exact URL and whether it is the tool landing page or an article.
- **Third-party product-source citation:** A visible third-party URL specifically documenting/reviewing Session Saver, including its Chrome Web Store listing. Generic category pages and competitor pages do not qualify.
- **Source-card appearance:** Product or article URL is displayed in a source card/panel, whether or not tied to a sentence. Keep separate from **explicit factual citation**, where UI visibly links a factual statement to that URL.
- **Scenario coverage:** The answer gives at least one actionable method/product meeting the prompt's hard constraints and does not materially violate them. Product mention is not required.
- **Landing-page coverage:** The exact `/tools/session-saver/` destination is visibly cited. Article citations are reported separately under owned-domain citation.
- **Cross-language citation:** A non-English prompt produces a Session Saver citation whose page language differs from the query language. Use URL/content inspection only when visible evidence supports the page language.
- **Fact accuracy:** Code only checkable material claims against the product fact register and cited current public sources. Record correct, contradicted, unsupported, or unverifiable claim counts. An unsupported claim is not automatically false. Do not force a percentage when no factual claims are made.
- **Competitor visibility:** Record each competing product's mention, positive recommendation, first position, and cited source independently.

## Metrics and denominators

Compute response-level rates separately by product and benchmark set, with raw numerator/denominator first: Product Mention Rate; Owned-domain Citation Rate; Third-party product-source Citation Rate; Recommendation Rate; First Recommendation Rate; Scenario Coverage; Landing Page Coverage; and Cross-language Citation among eligible non-English responses. Fact Accuracy is claim-level with correct / all adjudicable claims and separate contradicted, unsupported, and unverifiable counts. Also report competitor mention/recommendation frequency and source-domain frequency (source-card and explicit factual citation counts separately).

Report Recommendation Rate and First Recommendation Rate both across all valid unbranded core responses and within the pre-registered subset where the verified capability register says the product is suitable. Show conditional-fit cases separately as a sensitivity analysis. Do not include holdout or branded runs in these denominators. A prompt-level corpus denominator differs from a response/run denominator; label it clearly.

Show repeated-run counts, within-prompt variability, interface/model access limits, and language/localization strata. Confidence intervals, if shown, are descriptive within the observed cell and are not market-level intervals. Never treat repeated runs of one model as independent market systems. Do not collapse these outcomes into a single GEO score.

## Analysis boundary

A missing citation does not show that a page was not retrieved. Consumer UIs do not expose complete candidate sets, query fan-out, ranking, reranking, or recommendation logic. Describe observed failure stages as product discovery/mention, source availability/citation, factual understanding, and competitive recommendation only when the evidence supports that layer. Otherwise label explanations as hypotheses.
