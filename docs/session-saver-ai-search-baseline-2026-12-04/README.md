# Session Saver AI Search Baseline — 4 December 2026

Start with [`report.md`](report.md) for the substantive findings and limitations. This dedicated R3 package includes the frozen benchmark, evidence ledger, coded metrics, and reproducible aggregation script.

The corpus contains 31 unbranded core prompts, 12 reserved holdouts, and six branded diagnostics in English, Serbian Latin, and Russian. It was frozen before live measurement; hashes and registration time are in [`corpus-manifest.json`](corpus-manifest.json). The holdout set was not tested, and branded prompts are excluded from unbranded discovery metrics.

- Benchmark and protocol: [`core-prompts.csv`](core-prompts.csv), [`holdout-prompts.csv`](holdout-prompts.csv), [`branded-diagnostics.csv`](branded-diagnostics.csv), [`protocol.md`](protocol.md), [`source-register.csv`](source-register.csv)
- Product facts: [`product-facts-snapshot.md`](product-facts-snapshot.md)
- Live evidence: [`raw-responses.jsonl`](raw-responses.jsonl), [`run-log.csv`](run-log.csv), [`coded-results.csv`](coded-results.csv), [`unavailable-attempts.csv`](unavailable-attempts.csv)
- Analysis: [`metrics.json`](metrics.json), [`competitor-visibility.csv`](competitor-visibility.csv), core-only [`source-frequency.csv`](source-frequency.csv), all-set [`source-frequency-all.csv`](source-frequency-all.csv), [`observed-source-register.csv`](observed-source-register.csv)
- Rebuild: [`analyze_baseline.py`](analyze_baseline.py)

Answer bodies in the raw ledger are normalized transcripts from visible UI/accessibility captures; some details may be condensed and are not verbatim exports. Exact prompts, exposed source information, and capture conditions are retained. Public forum posts used in scenario construction are self-selected anecdotes and do not estimate demand prevalence.
