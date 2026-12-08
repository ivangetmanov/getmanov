# Costed proposal for the next API wave

Status: proposal only. No paid usage was incurred and no API calls were made. The workspace environment scan found no OpenAI, Gemini, Perplexity, or Anthropic API keys.

## Proposed pilot

Run 6 scenario families in English, Serbian Latin, and Russian; 3 repeats each; against OpenAI Responses web search, Gemini Google Search grounding, and Perplexity Agent API. This is 54 responses per provider and 162 total responses. Scenarios: one active chat vs account archive; long/lazy-loaded completeness; formats and code/table fidelity; local privacy and permissions; Temporary Chat lifecycle; and a compatibility/boundary case.

Use provider/model identifiers frozen at run time. Save raw request/response JSON, prompt text, tool actions, generated query strings, all returned URLs where exposed, citation URLs/spans, usage, reported tool count, and actual account billing. Do not combine answer citations with all retrieved sources. Keep each repeat as a separate record. The 2.5 average and 4 high search calls per response below are planning assumptions only.

## Current official rates reviewed

- OpenAI Responses: gpt-6.2-astra listed at $16 per million input tokens and $80 per million output tokens. Web search is $10 per 1,000 search calls; search content tokens are charged at model rates. See [OpenAI pricing](https://developers.openai.com/api/docs/pricing) and [web search tool docs](https://developers.openai.com/api/docs/guides/tools-web-search).
- Gemini 4 Hydrogen: $1.50 per million input tokens and $7.50 per million output tokens, including thinking. Search grounding is unavailable on the Free tier; paid tier includes 5,000 Search requests monthly across Gemini 3+ and then lists $14 per 1,000 requests. Model token billing is additional. The number of visible query metadata entries may not equal billable search requests. See [Gemini pricing](https://aistudio.google.com/docs/pricing) and [Google Search grounding](https://aistudio.google.com/docs/google-search).
- Perplexity Agent standard web_search: $0.0025 per invocation; fetch_url $0.0005. Search API is $5 per 1,000 successful POST requests, up to five caller-supplied queries per request; it is not generated-query observation. The Agent token estimate below uses the vendor's published GPT-5.6-Terra example, which implies about $2/M input and $12/M output. This is inferred from the example, not a separate quoted rate. See [Perplexity pricing](https://docs.perplexity.ai/docs/getting-started/pricing) and [Agent API](https://docs.perplexity.ai/docs/agent-api/quickstart).

## Estimate

Assumptions per response:

- Baseline: 10,000 input tokens including retrieved content, 1,500 output tokens, 2.5 search invocations.
- High case: 15,000 input tokens, 2,000 output tokens, 4 search invocations.
- Perplexity may fetch at most one URL per run for this estimate.
- Add 30% to the high case for output/retrieval variance, rounding, and small incidental costs.
- Gemini paid-tier grounding quota is assumed exhausted in the nonzero case. If 5,000 free paid-tier Search requests remain, the pilot is within quota; confirm account eligibility and billing before use.

| Provider | Baseline calculation | Baseline | High calculation before buffer | High + 30% |
|---|---|---:|---:|---:|
| OpenAI | 54 × (10k×$16/M + 1.5k×$80/M) + 135×$0.01 | $16.47 | 54 × (15k×$16/M + 2k×$80/M) + 216×$0.01 = $23.76 | $30.89 |
| Gemini | 54 × (10k×$1.50/M + 1.5k×$7.50/M) + 135×$0.014 if quota is exhausted | $1.42–$3.31 | 54 × (15k×$1.50/M + 2k×$7.50/M) + 216×$0.014 = $5.05 | $6.56 |
| Perplexity Agent | 54 × (10k×$2/M + 1.5k×$12/M) + 135×$0.0025 + 54×$0.0005 | $2.42 | 54 × (15k×$2/M + 2k×$12/M) + 216×$0.0025 + 54×$0.0005 = $3.48 | $4.53 |
| Total |  | $20.30–$22.20 | $32.29 | $41.98 |

The realistic proposed cap is $45 for the 162-response wave, subject to checking the accounts' current free quota and actual response usage. It is not a guaranteed hard cap: hidden Gemini grounding activity, retrieval size, retries, provider-side changes, or higher-than-assumed output can raise the bill. A lower-risk staged alternative is a 9-response calibration (one scenario × three languages × three providers), inspect actual queries/tokens/search billing, then recalculate the remaining wave before any further paid use.

## Approval boundary

No paid calls should occur until the user explicitly approves the specific provider(s), model(s), scenario count, and maximum spend after reviewing current account pricing/quota. This document does not authorize usage.
