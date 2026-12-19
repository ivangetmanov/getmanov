# Live answer baseline

## Results

On December 19, 2026, ChatGPT Search returned completed answers for 12 non-branded distribution-topic prompts and two topic-adjacent comparison prompts. Each prompt was run once in a fresh temporary, nonpersonalized session with web search selected. The UI displayed Instant. The underlying model version and geographic location were not exposed. Prompts were in English and the UI was in Russian.

- Distribution topics included a direct WorkWorry link in 0 of 12 answers and a getmanov.com link in 0 of 12.
- Comparison topics included a direct WorkWorry link in 1 of 2 answers and a getmanov.com link in 0 of 2.
- The country comparison cited the [country-name study](https://workworry.com/research/country-name-mentions-by-occupation-2026/). No additional unlinked WorkWorry mentions were observed in the captured text and visible source labels.

These are answer-level observations for the exact prompts. The new getmanov.com pages have not been published. A zero for the new pages is expected at baseline and says nothing about future visibility. The small, non-random sample cannot estimate general citation share or a causal effect.

## Comparison limits

The country pair compares candidate-access wording with literal country-name mentions. The experience pair compares entry-worded descriptions with numeric experience wording in selected role groups. These are related research programs with different measures and frames. Their prompts differ and the studies may share source records. Other topics are unmatched. WorkWorry’s own internal linking and other distribution can affect both groups.

## Evidence

The [capture directory](answer-baseline/) contains one JSON file per completed prompt and a [summary](answer-baseline/summary.csv). Each file preserves the exact prompt, rendered answer text, visible source labels and link targets. The completion timestamp is recorded for every run. The start timestamp was unavailable for the remote run. Temporary chat identifiers were omitted.

The capture is the visible rendered answer, not the provider’s internal response payload. Grouped citation badges may hide additional sources. The prompt requested full source URLs, and visible link targets and badge labels were retained. A linked citation is counted only when a WorkWorry or getmanov.com URL appears among the captured links or visible URL labels.

A public Perplexity attempt reached a sign-in requirement and returned no answer. No Perplexity result is included in the denominator. No API credentials or additional answer-engine sessions were available. Search Console, referral traffic and independent indexing status remain unmeasured.

## Replay

After an authorized release, use the same prompts, provider, search setting and nonpersonalized mode where available. Record changes in model label or environment. Repeat at the intervals in the measurement plan and retain each answer separately. Review direct citations, indirect attribution, unlinked mentions and cross-domain retrieval. Keep blocked attempts separate from completed answers.
