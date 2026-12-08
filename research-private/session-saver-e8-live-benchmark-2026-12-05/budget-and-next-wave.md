# No-purchase pilot budget and next experimental wave

## E8 spend to date

- Purchases: 0.
- Paid extension usage: 0.
- Paid API calls: 0.
- User ChatGPT account usage: no prompt submitted yet.

## Current free-use boundaries

- Session Saver is listed as free; its listed output is TXT.
- The selected ChatGPT Exporter listing says Markdown, TXT, JSON, and CSV are free and PDF is limited to three free exports per day; additional PDF exports may require a fee.
- The experimental ChatGPT Extensions listing says it has no subscription, paywall, ads, or daily quota, but declares all-sites host access and was not installed.
- AI Toolbox’s E3 snapshot lists free single-chat TXT and paid additional export formats. Prices captured in E3 can change and are not required for a TXT-only pilot.

No paid PDF or Pro tier is needed for the initial comparison. If a format is gated behind payment, record it as a pricing restriction and stop; do not purchase.

## Recommended next wave

### Wave A — finish the scoped Session Saver checks

After the owner signs in to ChatGPT in the isolated profile, use one synthetic temporary conversation and the installed 2.67 listing build. Grant only the requested ChatGPT-site access. Run short complete, medium complete, Last 10/20, Current Position Up/Down, rich content, foreground/background, and interruption/recovery. Repeat short/medium timing cases three times.

Estimated direct cost: $0 incremental for Session Saver TXT, no paid API, and no purchase. Existing account plan usage limits are account-specific; the test should stop if ChatGPT signals a limit rather than upgrade.

Estimated effort: about 2–4 researcher hours once the profile is signed in, depending on how much content must be seeded and how long dynamic loading takes.

### Wave B — competitor head-to-head

The high-visibility competitor is currently excluded by its install permission prompt. Before testing it, obtain explicit approval for read/change access on chatgptexporter.com and chat.openai.com as well as chatgpt.com, or select a different competitor whose install scope stays within the ChatGPT host. No payment is needed for non-PDF formats according to the listing.

For reproducible timing, use 3 repetitions of 5 shared cases (complete short, complete medium, Last 20, position slice, rich content) per installed product: 30 export runs for a two-product comparison. Record each run rather than just a mean. Add image and background cases only where the exact feature is supported.

Estimated direct cost: $0 using free TXT/Markdown routes. PDF: at most three free exports per day on the selected high-visibility listing; spread PDF runs across days or leave PDF out. Do not exceed the free limit.

Estimated effort: 3–5 researcher hours after access approval and a seeded synthetic conversation are available. Timing variance cannot be estimated before repeat runs; the three-run design is the minimum measurement plan, not a confidence interval.

### Long 584-pair case

R6’s 584-pair reference is ready, but creating a 584-turn ChatGPT conversation through the UI could require hundreds of submissions. Do not substitute one long answer for 584 distinct messages. First estimate the setup effort with a 30-pair conversation. If seeding 584 pairs requires paid API use or disproportionate manual work, defer the live 584 case and publish it only as unrun, keeping fixture results separate.
