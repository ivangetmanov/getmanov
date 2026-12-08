# Outline for a future public category benchmark

**Not published.** This outline is for planning only.

## 1. Research question

For a clearly defined user task, which current export methods preserve the requested conversation messages, order, association, text, formatting, and media with the least time and recovery effort?

## 2. Preregister the scope

- Freeze exact product names, Store IDs, versions, Store update dates, subscription/free-tier limits, browser version, operating system, ChatGPT plan/workspace, language, and test date.
- Select products from live Store search visibility, direct feature fit, and independent user recommendations. Include native account export, share links, and manual copy where relevant.
- State which capabilities are unsupported, unavailable, not tested, and tested-and-failed.
- Do not use a composite winner score. Present task-specific results and tradeoffs.

## 3. Use independent synthetic conversations

- Publish a deterministic generator and stable reference inventory for short, medium, and 584-pair long chats.
- Add separate fixtures for virtualization/delayed loading, code/tables/links, text-plus-image, image-only turns, recent-message selection, middle position, interruption/recovery, background tabs, and regenerated branches.
- Keep unique message IDs and exact expected content outside every product under test.
- Do not use real customer or personal conversations. Publicly release only synthetic data.

## 4. Isolated execution

- Use a fresh browser profile and a dedicated test account containing only the synthetic conversations.
- Review each extension’s exact permissions, publisher disclosure, and network destinations before installation.
- Obtain explicit approval before granting sensitive permissions or paying for a product.
- Keep the conversation tab and each product run isolated; do not change shared browser, account, or analytics settings.
- Randomize product order and run supported cases at least five times. Report every run and timing distribution, not just an average.
- Repeat foreground/background separately. Test interruption and recovery as a two-part sequence.

## 5. Measurement and normalization

- Preserve untouched raw exports and source screenshots/logs privately; publish sanitized, synthetic examples only.
- Match unique message IDs and exact content; count missing and duplicate messages, order changes, Q&A mis-pairing, wrong branch, and silent loss.
- Treat an explicit incomplete notice as safer reporting, but still measure the data loss.
- Normalize document wrappers for semantic comparison. Report formatting retention separately for code fences, tables, headings, lists, links, equations, and images.
- Record media as text placeholder, filename/link, metadata, downloaded bytes, or embedded bytes.
- Measure start-to-download time, manual interactions, background behavior, interruption outcome, and completion status.
- Capture network destinations and permission prompts without exposing real conversation text.

## 6. Reporting structure

- Results by task: one current conversation, one excerpt, whole-account archive, shareable view, and selective reuse.
- Side-by-side evidence tables with exact versions and per-run counts.
- A section distinguishing live production-interface tests from DOM fixtures, source inspection, and publisher claims.
- A section for stale claims, unknown conditions, and reproducibility gaps.
- A plain-language privacy/network description based on actual permission declarations and observed traffic.
- An appendix with the fixture generator, expected inventories, anonymized logs, raw-output hashes, and exact test instructions.

## 7. Limitations and maintenance

ChatGPT’s interface and extension Store versions change. Results apply only to the listed versions, browser and account configuration, and run dates. Re-run after substantial interface or extension changes. A single synthetic fixture cannot represent every language, content type, account plan, workspace policy, or unusually large chat. User reviews are context, not controlled measurements.

