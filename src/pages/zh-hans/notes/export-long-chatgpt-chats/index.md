---
layout: ../../../../layouts/ArticleLayout.astro
locale: zh-Hans
title: "如何导出较长的 ChatGPT 对话，同时保留上下文"
description: "了解如何通过本地 TXT 导出、PDF、分享链接或官方账户数据导出，保存较长或完整的 ChatGPT 对话。"
canonical: "/zh-hans/notes/export-long-chatgpt-chats/"
heroImage: "/images/notes/export-long-chatgpt-chats/hero-chat-to-qa-txt.webp"
datePublished: "2026-06-10"
dateModified: "2026-12-05"
sourceModified: "2026-12-05"
faq:
  - question: "我可以导出单个 ChatGPT 对话吗？"
    answer: "可以。你可以手动保存一个对话、将它分享为链接、打印为 PDF，或使用浏览器导出工具把当前对话保存为文件。"
  - question: "ChatGPT 数据导出和导出一个对话是一回事吗？"
    answer: "不是。ChatGPT 数据导出用于导出账户级数据。导出一个对话通常是将当前某个对话保存为 TXT、PDF、Markdown 或 JSON 等格式。"
  - question: "导出较长的 ChatGPT 对话，哪种方式最好？"
    answer: "较长对话通常适合结构化文本导出。与保留版式的 PDF 或杂乱的复制粘贴相比，它更容易搜索、编辑、复用和归档。"
  - question: "可以把 ChatGPT 对话保存为 TXT 吗？"
    answer: "可以。TXT 是保存 ChatGPT 对话最简单的格式之一。将对话整理成用户问题和助手回答后，尤其适合使用 TXT。"
  - question: "PDF 适合保存 ChatGPT 对话吗？"
    answer: "PDF 适合阅读和分享。如果之后还要编辑、搜索、重新整理或复用对话，PDF 就不那么方便。"
  - question: "为什么复制粘贴在较长的 ChatGPT 对话中容易出问题？"
    answer: "较长对话包含很多消息、代码块、表格和格式变化，复制粘贴容易变得不可靠。你可能会漏掉部分内容，或丢失问答结构。"
  - question: "使用 ChatGPT 导出扩展安全吗？"
    answer: "这取决于具体扩展。检查它请求哪些权限、是否会把数据上传到服务器、是否要求登录，以及是否说明数据处理方式。处理敏感对话时，通常更适合优先考虑本地处理的工具。"
  - question: "哪种格式最适合复用 ChatGPT 笔记？"
    answer: "TXT 或 Markdown 通常最适合复用笔记。TXT 最简单；需要标题、列表和代码格式时，Markdown 更合适。"
  - question: "可以搜索导出的 ChatGPT 对话吗？"
    answer: "可以，只要对话导出为干净文本或结构化笔记。几乎任何编辑器或知识库工具都能搜索 TXT 和 Markdown 文件。"
  - question: "如何把 ChatGPT 对话保存到知识库？"
    answer: "使用能保留问答结构的格式。采用问答形式的 TXT 或 Markdown 更便于整理、搜索和日后复用。"
  - question: "ChatGPT 数据导出和单个对话导出有什么区别？"
    answer: "ChatGPT 数据导出用于下载账户级数据。单个对话导出则是把某个指定对话保存为 TXT、Markdown、PDF 或 JSON 等实用格式。"
  - question: "什么是问答导出？"
    answer: "问答导出会把对话保存为用户问题与助手回答的配对内容，让较长对话更容易搜索、回顾和复用。"
  - question: "应该用分享链接作为备份吗？"
    answer: "不应该。分享链接方便向别人展示对话，但它不是私密的本地备份。如果你需要长期掌控副本，请把对话保存为本地文件。"
---

# 如何导出较长的 ChatGPT 对话，同时保留上下文

<figure class="article-visual">
  <img src="/images/notes/export-long-chatgpt-chats/hero-chat-to-qa-txt.webp" alt="将杂乱的长对话整理成结构化问答笔记并保存为本地 TXT 文件" width="1672" height="941" loading="eager" fetchpriority="high" />
  <figcaption>把较长的对话线程整理成结构化问答笔记，并保存在本地。</figcaption>
</figure>

较长的 ChatGPT 对话很有用，直到你需要保存、搜索、复用或分享它们。

简短对话可以手动复制；长对话则不同。当一个对话积累到数十条甚至数百条消息时，复制粘贴会很慢，格式容易损坏，上下文也会变得混乱，而且很难分清哪些是你的问题、哪些是 ChatGPT 的回答。

本指南介绍导出较长 ChatGPT 对话的实用方式、各方法适用的情形、格式选择，以及如何保存对话而不丢失有用上下文。

## 简要回答

如果你现在打开着一个较长的 ChatGPT 对话，请在失去当前上下文之前先保存。需要可搜索、可复用的笔记时，使用本地 TXT 导出；需要易读的快照时，使用 PDF；需要让别人查看对话时，使用分享链接；只有在需要账户级备份时，才使用官方数据导出。

## 如何保存当前 ChatGPT 对话

1. 在副本保存完成前，保持当前对话打开。
2. 按用途选择：搜索和复用选本地 TXT；保留版式选 PDF；让别人查看选分享链接；归档账户数据选数据导出。
3. 使用 [ChatGPT Session Saver](/zh-hans/tools/session-saver/)，将当前打开的长对话保存为结构化的本地 TXT/问答笔记。
4. 关闭对话前，检查导出文件开头、中间和结尾附近是否都有容易识别的问答。

对于长线程，不要只检查问答总数。在导出文件中分别搜索这三个位置的独特交流内容，并确认内容仍按原对话顺序排列，且每个问题都和对应回答放在一起。即使总数看起来合理，中间仍可能缺失一段。

一次历史 Session Saver v2.66 后台标签页 QA 测试得到 20 组问答，但与源对话比较后发现中间缺少了 4 组。v2.67 源样本测试套件加入了后台标签页时序场景，但 12 月的研究没有发现新的真实长对话测试，能够证明当前 ChatGPT 界面中的后台捕获是完整的。这是一次历史测试结果，不能据此断言所有导出都由同一原因导致，也不能证明该问题在每次当前测试中都持续存在。

<blockquote>
  <p><strong>将当前对话保存为本地笔记：</strong></p>
  <p><strong><a href="https://chromewebstore.google.com/detail/chatgpt-session-saver/negkdfmbiophoipcalliiemalkghlidj" target="_blank" rel="noopener noreferrer" data-cta-location="article_direct_install">免费安装 Chrome 扩展 →</a></strong></p>
  <p><a href="/zh-hans/tools/session-saver/" data-cta-location="article_learn_more">了解 Session Saver →</a></p>
</blockquote>

## 从这里开始

| 如果你想…… | 可以先看 |
| --- | --- |
| 保存当前打开的长对话 | [如何导出单个 ChatGPT 对话](/zh-hans/notes/export-single-chatgpt-conversation/) |
| 下载一份完整对话 | [如何下载完整的 ChatGPT 对话](/zh-hans/notes/download-full-chatgpt-conversation/) |
| 避免手动复制失败 | [为什么复制粘贴会在较长的 ChatGPT 对话中失败](/zh-hans/notes/why-copy-paste-fails-long-chatgpt-conversations/) |
| 让已保存的对话便于复用 | [如何将 ChatGPT 对话导出为问答对](/zh-hans/notes/chatgpt-thread-to-qa-notes/) |
| 保存临时对话 | [如何在 ChatGPT 中保存或导出临时对话](/zh-hans/notes/save-export-chatgpt-temporary-chat/) |
| 比较不同导出格式 | [ChatGPT 导出格式比较：TXT、Markdown、PDF 与 JSON](/zh-hans/notes/chatgpt-export-formats-txt-markdown-pdf-json/) |

<!-- 后续指南可以在这个导航页中添加更多导出工作流。 -->

## 为什么较长的 ChatGPT 对话难以导出

导出简短的 ChatGPT 对话很容易：选中文本、复制，再粘贴到其他地方。

长对话会带来不同的问题。

<figure class="article-visual">
  <img src="/images/notes/export-long-chatgpt-chats/long-chat-export-problem.webp" alt="示意图说明手动复制粘贴会遗漏消息、破坏格式和丢失上下文，使较长的 ChatGPT 对话难以复用" width="1448" height="1086" loading="lazy" />
  <figcaption>问题不只是下载对话，还要保留足够的结构，以便日后复用。</figcaption>
</figure>

### 1. 手动复制粘贴会变得很费力

较长的对话可能包含几十个提示、追问、重新生成的回答、代码片段、表格和未完成的想法。手动复制全部内容意味着要反复滚动、选择、核对、粘贴并清理结果。

对话越长，就越容易漏掉消息或破坏结构。

### 2. 对话结构会丢失

ChatGPT 对话天然是来回交流的结构：

* 用户提问；
* 助手回答；
* 用户追问；
* 助手完善回答；
* 更正；
* 最终结果。

把所有内容复制到文档后，这种结构往往会变得混乱。你可能无法确定一个问题在哪里结束、回答从哪里开始。

如果之后还要复用对话，这一点很重要。

### 3. PDF 易读，但未必方便复用

将对话打印为 PDF 可以保留可视版式，适合保存静态记录。

但如果你想要以下操作，PDF 未必是最佳格式：

* 快速搜索；
* 提取回答；
* 复用笔记；
* 将内容交给另一个工具；
* 清楚地区分问题和回答。

要复用内容时，纯文本或 Markdown 往往更合适。

### 4. 官方账户数据导出不等于导出单个对话

如果你想备份账户数据，ChatGPT 官方数据导出很有用。但如果你的目标是立即把当前某个对话保存为清晰易读的格式，完整账户归档可能超出所需范围。

以下几种做法有所不同：

* 导出所有账户数据；
* 分享一个对话链接；
* 把当前打开的长对话保存为本地文件。

每种方式解决的问题都不同。

### 5. 较长的对话以后更难复用

真正的问题不只是“如何下载这个对话？”

更有用的问题是：

> 如何把较长的对话变成以后可以搜索、阅读和复用的内容？

这就是导出格式与结构重要的原因。

如需了解一种常见的失败情形，请阅读[为什么复制粘贴会在较长的 ChatGPT 对话中失败](/zh-hans/notes/why-copy-paste-fails-long-chatgpt-conversations/)。如果主要问题是浏览特别长的当前线程，请看[如何在不一直滚动的情况下保存较长的 ChatGPT 对话](/zh-hans/notes/save-long-chatgpt-conversation-without-scrolling/)。

## 我们如何比较 ChatGPT 导出方法

为了公平比较导出方法，本指南采用以下实用标准：

- 能否保存当前打开的对话？
- 是否适合较长的对话？
- 能否保留问答结构？
- 输出是否易于搜索？
- 输出是否容易复用于笔记、文档或其他 AI 工具？
- 是否在本地运行？
- 是否适合分享？
- 是否适合完整账户备份？
- 是否需要信任第三方服务器？

最佳方法取决于导出后的用途。完整账户归档、分享链接、PDF 和本地 TXT 导出，是解决不同任务的工具。

本比较围绕导出后的用途展开：备份、分享、阅读、复用、隐私或结构化笔记。

## 保存较长 ChatGPT 对话的实用方法

选择方法时，应考虑导出后的用途，而不只是方便程度。

| 方法 | 最适合 | 主要限制 |
| --- | --- | --- |
| 官方数据导出 | 完整账户归档 | 之后还需要在归档中找到目标对话 |
| 分享链接 | 让他人查看对话 | 不是私密的本地备份 |
| 复制粘贴 | 简短片段 | 用于长线程时不可靠 |
| 打印为 PDF | 易读的静态副本 | 不便编辑和复用 |
| 本地 TXT/问答导出 | 当前打开的长对话 | 不是完整账户归档 |

如果你想把当前线程保存成可搜索的笔记，[ChatGPT Session Saver](/zh-hans/tools/session-saver/) 会将可见对话整理为本地问答形式的 TXT。要归档整个账户，请改用 ChatGPT 官方数据导出。如果线程并不特别长，请阅读[如何导出单个 ChatGPT 对话](/zh-hans/notes/export-single-chatgpt-conversation/)。

## 选择格式

导出格式会影响已保存对话日后的用途。

| 格式 | 最适合 | 弱点 |
| --- | --- | --- |
| TXT | 干净文本、搜索、复用和简单归档 | 不包含丰富格式 |
| Markdown | 笔记、文档、Obsidian 和开发者工作流 | 需要更整洁的格式 |
| PDF | 阅读、分享和保留视觉样式 | 编辑和复用较困难 |
| JSON | 开发、数据处理和自动化 | 不适合日常阅读 |

如果目标是复用，大多数较长的 ChatGPT 对话适合保存为 TXT 或 Markdown；目标是阅读或分享时，PDF 更合适；目标是自动化时，JSON 更合适。

<figure class="article-visual">
  <img src="/images/notes/export-long-chatgpt-chats/export-formats-by-use-case.webp" alt="四张卡片比较 TXT、Markdown、PDF 和 JSON 导出格式的适用场景" width="1448" height="1086" loading="lazy" />
  <figcaption>选择格式时应考虑导出后的用途，而不只是现在的外观。</figcaption>
</figure>

## 下文使用的关键术语

比较导出方法之前，先区分几个相关概念会更有帮助。

**ChatGPT 对话导出**是指将 ChatGPT 对话保存到界面之外，可以保存为文件、链接、归档或结构化笔记。

**单个对话导出**是保存一个指定的当前对话，而不是下载完整账户历史记录。

**问答导出**是保留用户问题与助手回答的配对关系，让之后查看时仍能理解上下文。

**本地导出**是指在你的设备上处理并保存对话，不把对话内容发送到其他后端或云存储服务。

如果对话是临时对话，请趁它仍打开时保存或导出：[如何在 ChatGPT 中保存或导出临时对话](/zh-hans/notes/save-export-chatgpt-temporary-chat/)。

这些术语很重要，因为不同导出方法解决的问题不同。

## 本指南涵盖和不涵盖的内容

本指南介绍保存、导出、整理和复用较长 ChatGPT 对话的实用方式。

内容包括：

* 官方账户数据导出；
* 分享链接；
* 手动复制粘贴；
* PDF；
* 基于浏览器的本地导出；
* 问答形式的 TXT 笔记；
* 格式取舍；
* 基本隐私事项。

本指南不会试图把某一种方法说成适用于所有情况。官方数据导出更适合账户备份；分享链接更适合快速分享；PDF 更适合阅读；本地问答 TXT 导出更适合将当前打开的长对话复用为笔记。

## 隐私注意事项

ChatGPT 对话可能包含敏感信息，例如商业构想、个人笔记、代码、客户详情、研究、草稿或私人决策。

导出对话之前，先考虑数据会流向哪里。

### 可以先问这些问题

使用任何导出方法或浏览器扩展之前，可以先问：

1. 这个工具会把我的对话上传到其他地方吗？
2. 是否需要登录？
3. 是否会使用后端服务器？
4. 需要哪些浏览器权限？
5. 我能否在本地保存文件？
6. 输出文件是否容易删除？
7. 我是否正在导出不应存储或分享的信息？

### 浏览器扩展权限很重要

对浏览器扩展来说，权限是信任模型的一部分。

重视隐私的 ChatGPT 导出扩展应避免请求超出所需范围的访问权限。通常，只在 ChatGPT 上工作的工具不应要求广泛访问你访问的每个网站。

安装导出扩展前，请检查：

- 它是否只请求访问相关 ChatGPT 页面；
- 是否解释每项权限的用途；
- 是否会将导出的对话上传到任何地方；
- 是否无需单独创建账户即可使用；
- 是否提供清楚的隐私政策。

权限本身不代表工具不安全，但不必要的权限值得谨慎对待。Chrome 在其官方[权限文档](https://developer.chrome.com/docs/extensions/develop/concepts/declare-permissions)中解释了扩展权限和网站访问权限。你也可以使用[ChatGPT 导出扩展安全检查清单](/zh-hans/notes/is-chatgpt-export-extension-safe/)，一起核对权限、本地与云端处理、后端上传和隐私政策。

### 本地导出与云端导出

本地导出是指在你的设备上处理并保存对话，不把内容上传到其他服务器。

云端导出或云端备份可能更方便，但也意味着对话可能离开浏览器或电脑。

处理敏感对话时，本地优先的工具通常更安全，也更容易评估。ChatGPT Session Saver 的数据处理方式见其[隐私政策](/tools/session-saver/privacy-policy/)。

<figure class="article-visual">
  <img src="/images/notes/export-long-chatgpt-chats/privacy-local-vs-cloud.webp" alt="隐私示意图比较从浏览器直接保存到设备的本地 TXT 导出，以及经过外部服务器的云端导出" width="1448" height="1086" loading="lazy" />
  <figcaption>本地优先的工作流会把对话保留在浏览器中，并直接将导出文件写入设备。</figcaption>
</figure>

### 分享链接不是备份

分享链接很有用，但它不等同于拥有一个本地副本。

根据 OpenAI 的[分享链接常见问题](https://help.openai.com/en/articles/7925741-chatgpt-shared-links-faq)，任何能访问分享链接的人都可以查看链接中的对话。不要用分享链接传递敏感信息，也不要把它当作私密备份。

如果需要长期掌控副本，请将对话保存为你可以自行存储、移动、搜索和删除的文件。

## 适合问答笔记的方法

如果你想日后复用 ChatGPT 对话，问答形式通常是更好的格式。

问题本身也是上下文的一部分。

如果缺少原始问题，ChatGPT 的回答以后可能会令人困惑。你可能会忘记自己问了什么、包含了哪些假设，或这个回答为什么有用。

问答结构可以保留推理过程。

<div class="qa-example" aria-label="结构化问答导出示例">
  <p><span class="qa-example__label">问题</span>如何导出较长的 ChatGPT 对话？</p>
  <p><span class="qa-example__label">回答</span>完整账户历史可以使用官方数据导出；分享可以使用分享链接；阅读可以保存为 PDF；保存一个当前对话供日后复用则可以使用本地导出工具。</p>
</div>

<figure class="article-visual">
  <img src="/images/tools/session-saver/workflow/03-review-qa-pairs.webp" alt="导出前，ChatGPT Session Saver 将对话显示为可分别搜索的问题栏和回答栏" width="1280" height="768" loading="lazy" />
  <figcaption>保存之前，原始对话会显示为可分别搜索的问题栏和回答栏。</figcaption>
</figure>

这种格式更便于：

* 回顾；
* 搜索；
* 整理成笔记；
* 在后续提示中复用；
* 按主题分类；
* 导入个人知识库。

对于较长的 ChatGPT 对话，问答导出通常比一大段平铺的复制文本更实用。

## 保存较长 ChatGPT 对话的建议流程

保存重要的长对话时，可以采用以下实用流程：

1. 让当前 ChatGPT 线程围绕一个主题或项目展开。
2. 在对话长到无法手动回顾之前导出。
3. 保留原始问答结构。
4. 计划复用时，将导出内容保存为 TXT 或 Markdown。
5. 将文件存放在清晰的本地文件夹、笔记应用或知识库中。
6. 用简短文件名注明主题和日期。
7. 不要用分享链接传递敏感对话。

这样，ChatGPT 就不只是临时聊天界面，也可以成为可复用的研究与思考档案。

## 何时使用 ChatGPT Session Saver

[ChatGPT Session Saver](/zh-hans/tools/session-saver/) 是一款本地优先的浏览器工具，可将当前打开的 ChatGPT 对话保存为清晰的问答式 TXT 笔记。

以下情况可以使用：

* 导出较长的 ChatGPT 对话；
* 避免手动复制粘贴；
* 在本地保存对话；
* 将对话拆分成问答对；
* 搜索提取的会话；
* 将结果下载为 TXT；
* 为重要 AI 对话保存清晰档案。

它并非用于取代 ChatGPT 官方账户数据导出，而是解决另一个问题：将当前某个对话保存为清晰实用的格式。

如果你在研究、写作、策略、编程、学习或规划中使用较长的 ChatGPT 线程，结构化的本地导出可以节省不少时间。

## 何时不应使用 ChatGPT Session Saver

ChatGPT Session Saver 并不适合所有导出任务。

以下需求可以使用其他方法：

- 归档整个 ChatGPT 账户的完整历史记录；
- 生成用于正式分享、排版精美的 PDF；
- 使用 JSON 进行自动化或数据处理；
- 批量导出所有历史对话；
- 自动跨设备同步的云端备份。

Session Saver 专注于一项具体任务：将当前打开的长 ChatGPT 对话保存为清晰、本地、可复用的问答式 TXT 笔记。

## 推荐继续阅读

如果你不确定接下来读什么，可以先从最常见的失败方式开始：[手动复制粘贴](/zh-hans/notes/why-copy-paste-fails-long-chatgpt-conversations/)。该文解释了为什么较长的 ChatGPT 对话在手动保存时经常丢失上下文。之后可以阅读[已保存的长对话为何难以复用](/zh-hans/notes/why-long-chatgpt-chats-are-hard-to-reuse-later/)；若目标是复用而不是单纯存储，也可以阅读[问答笔记指南](/zh-hans/notes/chatgpt-thread-to-qa-notes/)。

## 常见问题

### 我可以导出单个 ChatGPT 对话吗？

可以。你可以手动保存一个对话、将它分享为链接、打印为 PDF，或使用浏览器导出工具把当前对话保存为文件。

### ChatGPT 数据导出和导出一个对话是一回事吗？

不是。ChatGPT 数据导出用于导出账户级数据。导出一个对话通常是将当前某个对话保存为 TXT、PDF、Markdown 或 JSON 等格式。

### 导出较长的 ChatGPT 对话，哪种方式最好？

较长对话通常适合结构化文本导出。与保留版式的 PDF 或杂乱的复制粘贴相比，它更容易搜索、编辑、复用和归档。

### 可以把 ChatGPT 对话保存为 TXT 吗？

可以。TXT 是保存 ChatGPT 对话最简单的格式之一。将对话整理成用户问题和助手回答后，尤其适合使用 TXT。

### PDF 适合保存 ChatGPT 对话吗？

PDF 适合阅读和分享。如果之后还要编辑、搜索、重新整理或复用对话，PDF 就不那么方便。

### 为什么复制粘贴在较长的 ChatGPT 对话中容易出问题？

较长对话包含很多消息、代码块、表格和格式变化，复制粘贴容易变得不可靠。你可能会漏掉部分内容，或丢失问答结构。

### 使用 ChatGPT 导出扩展安全吗？

这取决于具体扩展。检查它请求哪些权限、是否会把数据上传到服务器、是否要求登录，以及是否说明数据处理方式。处理敏感对话时，通常更适合优先考虑本地处理的工具。

### 哪种格式最适合复用 ChatGPT 笔记？

TXT 或 Markdown 通常最适合复用笔记。TXT 最简单；需要标题、列表和代码格式时，Markdown 更合适。

### 可以搜索导出的 ChatGPT 对话吗？

可以，只要对话导出为干净文本或结构化笔记。几乎任何编辑器或知识库工具都能搜索 TXT 和 Markdown 文件。

### 如何把 ChatGPT 对话保存到知识库？

使用能保留问答结构的格式。采用问答形式的 TXT 或 Markdown 更便于整理、搜索和日后复用。

### ChatGPT 数据导出和单个对话导出有什么区别？

ChatGPT 数据导出用于下载账户级数据。单个对话导出则是把某个指定对话保存为 TXT、Markdown、PDF 或 JSON 等实用格式。

### 什么是问答导出？

问答导出会把对话保存为用户问题与助手回答的配对内容，让较长对话更容易搜索、回顾和复用。

### 应该用分享链接作为备份吗？

不应该。分享链接方便向别人展示对话，但它不是私密的本地备份。如果你需要长期掌控副本，请把对话保存为本地文件。

## 相关文章

* [如何导出单个 ChatGPT 对话](/zh-hans/notes/export-single-chatgpt-conversation/)
* [如何下载完整的 ChatGPT 对话](/zh-hans/notes/download-full-chatgpt-conversation/)
* [如何将 ChatGPT 对话保存为 PDF](/zh-hans/notes/save-chatgpt-conversation-as-pdf/)
* [如何复制完整的 ChatGPT 对话](/zh-hans/notes/copy-entire-chatgpt-conversation/)
* [如何在 ChatGPT 中保存或导出临时对话](/zh-hans/notes/save-export-chatgpt-temporary-chat/)
* [如何将 ChatGPT 对话导出为问答对](/zh-hans/notes/chatgpt-thread-to-qa-notes/)
* [ChatGPT Session Saver](/zh-hans/tools/session-saver/)

## 最后一点

较长的 ChatGPT 对话不只是聊天内容。它们往往包含研究、决策、草稿、计划、代码、想法和有用的推理过程。

如果只手动复制或保存截图，就会失去其中许多价值。

更好的做法是把重要的 ChatGPT 对话视为可复用知识：清晰导出、保留问答结构，并存放在自己掌控的位置。

> **保存当前对话：**使用 [ChatGPT Session Saver](/zh-hans/tools/session-saver/) 将当前打开的长对话整理成可搜索的问答笔记，并导出为 TXT。
