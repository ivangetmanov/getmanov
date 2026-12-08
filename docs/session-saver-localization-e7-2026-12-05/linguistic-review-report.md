# E7 Linguistic and Semantic Quality Review

**Prepared:** 5 December 2026  
**Languages:** Japanese (ja), Korean (ko), Simplified Chinese (zh-Hans)  
**Scope:** 132 localized resources, compared directly with the current integrated English corpus.

## Translation provenance and review method

The initial translations were produced by language-specific LLM agents in the shared Codex session. I also directly authored or edited Japanese category-reference copy and data fields and made integration repairs. Generation was assigned by complete page/resource; category-reference records were localized field by field.

No Argos Translate, external translation service, local machine-translation model, or automated translation pipeline was used. The generation workflow was LLM-based, not a machine-translation model. Before E7, the implementation received structural and technical checks, but those checks did not constitute a substantive linguistic proofread of the whole corpus.

For E7, I read each localized resource alongside its English source, reviewed the whole resource for meaning and completeness, then corrected wording at sentence and phrase level. Profile facts and caveats were checked field by field against the English source. All new linguistic corrections were written directly with my own LLM language capabilities; no translation model was introduced. The corrections preserve the English source's claims, qualifiers, numbers, technical boundaries, competitor identities, and unknowns.

No native-language human editor participated. This report does not claim native-speaker validation. Search terminology was checked against localized Chrome help, localized Chrome Web Store listings, and local-language project terminology.

## Review outcome

Every assigned resource has a row in the resource-level inventory. The disposition counts are:

| Disposition | Resources |
| --- | ---: |
| Corrected | 116 |
| Preserved after review | 15 |
| Substantially rewritten from the English source | 1 |
| **Total** | **132** |

The substantially rewritten item is the Japanese Session Saver landing page. Its page template had rendered English copy, so its visible content, accessibility text, image descriptions, and calls to action were rewritten in Japanese. The Korean and Chinese landing-page copy was reviewed and corrected in place.

Each language covers the same 44 resource types: 25 informational articles, one product landing page, three category knowledge-center pages, 13 product profiles, and two method profiles. The detailed resource-to-source mapping and each decision are in linguistic-review-inventory.csv.

## Tagged issue frequency

The table counts distinct locale-resource rows tagged for an issue family. A resource may appear in more than one family. These are review-tag frequencies, not counts of individual errors or proof of ranking effects.

| Issue family | Total resources | Japanese | Korean | Simplified Chinese |
| --- | ---: | ---: | ---: | ---: |
| Naturalness and grammar | 86 | 30 | 30 | 26 |
| Calques and literal translation | 72 | 16 | 29 | 27 |
| Local search and technical terminology | 99 | 34 | 30 | 35 |
| Semantic fidelity and precision | 25 | 11 | 7 | 7 |
| Localization or code/editorial defects | 7 | 2 | 1 | 4 |

See linguistic-issue-category-frequency.csv for the counting basis and per-language figures. The resource inventory retains the more specific tags, such as semantic reversal, false friend, active-chat calque, mixed-language fragment, source-filter logic, and untranslated template copy.

## Representative corrections

| Language | Before review | Corrected wording | What changed |
| --- | --- | --- | --- |
| Japanese | Literal rendering of “evidence stream” | 証拠の種類 | Replaced the English-shaped research phrase with a natural label for the evidence categories in the methodology table. |
| Korean | 활성 대화 하나 | 현재 열려 있는 대화 하나 | Replaced a literal “active conversation” calque with wording for the conversation currently open in ChatGPT. |
| Simplified Chinese | 一个当前打开的对话 | 当前打开的对话 | Removed an unnecessary classifier that made a repeated product description sound translated; the correction was applied consistently in 18 resources. |
| Simplified Chinese | 单聊天导出 | 单条对话导出 | Standardized the local term for exporting one conversation. A duplicated 目前 in the comparison copy was also reduced to one instance. |

These examples illustrate changes made in the corpus; they do not imply human native-speaker validation.

## Terminology evidence consulted

These references informed local terminology and search phrasing, not Session Saver product facts:

- Japanese Chrome help uses 拡張機能 and Chrome ウェブストア. Local product pages use phrases such as ChatGPTの会話をエクスポート and 会話を保存・検索・閲覧. [Chrome Help in Japanese](https://support.google.com/chrome/answer/2664769?hl=ja-us), [ExportGPT Japanese Chrome Web Store listing](https://chromewebstore.google.com/detail/exportgpt-export-chatgpt/jamcijfplmgbngnppdhmbbogjebgfimn?hl=ja), [ChatAttic project page](https://morhirc.github.io/chatattic/).
- Korean Chrome help uses 확장 프로그램 and Chrome 웹 스토어. Localized listings use ChatGPT 대화 내보내기, 대화 저장, and 백업. [Chrome Help in Korean](https://support.google.com/chrome/answer/2664769?hl=ko-CH), [ExportGPT Korean Chrome Web Store listing](https://chromewebstore.google.com/detail/exportgpt-export-chatgpt/jamcijfplmgbngnppdhmbbogjebgfimn?hl=ko_KR), [XWX Korean listing](https://chromewebstore.google.com/detail/chatgpt-exporter-ai-chat/bcmgnjfiehfjbjdgdfadppbojjfhpjac?hl=ko).
- Simplified Chinese Chrome help uses 扩展程序 and Chrome 应用商店. Localized listings use ChatGPT 对话导出, 保存, and 备份. [Chrome Help in Simplified Chinese](https://support.google.com/chrome/answer/2664769?hl=zh-Hans), [ChatGPT Exporter Chinese Chrome Web Store listing](https://chromewebstore.google.com/detail/chatgpt-exporter-%E2%80%94-save-t/pngbiapjbepdbenkeoikigfljckagfma?hl=zh-CN), [ChatGPT 对话归档 listing](https://chromewebstore.google.com/detail/chatgpt-%E5%AF%B9%E8%AF%9D%E5%BD%92%E6%A1%A3/jdcjodaekbhjpiionangfdjnefdanokc).

## Content and entity safeguards

The review compared the full articles, including tables, examples, FAQs, source links, technical explanations, and numeric evidence. Category profiles retain exact product names, Store IDs, publishers, evidence IDs, source URLs, checked dates, fact/limitation counts, and the distinction between vendor claims, observed facts, and untested or unknown behavior.

Exact English control labels remain where they identify controls in the current extension. This is website localization; it does not mean the extension interface supports Japanese, Korean, or Simplified Chinese.

## Verification and limits

The final isolated Astro build completed successfully at 432 generated pages. All 132 target pages passed the rendered locale metadata, self-canonical, reciprocal hreflang, Open Graph locale, JSON-LD language, sitemap, and locale-scoped link/anchor/image checks. The 75 articles passed the source comparison for heading structure outside examples, table rows, fenced and preformatted code examples, figures, details/FAQ markup, external URL sets, and English numeric tokens. All source revision hashes matched.

The localized category data passed the entity and source-reference checks: 15 profiles, 32 sources, and 10 directory entries per language. Known literal-calque regression checks for the issues listed above returned zero remaining occurrences in the reviewed files.

Build and automated comparisons verify implementation and source-preservation signals. They cannot establish human native-speaker quality, search ranking gains, or citation gains. The other concurrently localized language folders were outside this review.
