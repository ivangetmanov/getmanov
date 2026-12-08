---
layout: ../../../../layouts/ArticleLayout.astro
locale: zh-Hans
title: "如何将 ChatGPT 对话导出为问答对"
description: "将 ChatGPT 对话导出为可搜索的问答对，保留提示词和回答，并将结果复用为结构化笔记。"
canonical: "/zh-hans/notes/chatgpt-thread-to-qa-notes/"
heroImage: "/images/notes/chatgpt-thread-to-qa-notes/messy-chatgpt-thread-to-clean-qa-notes.webp"
datePublished: "2026-06-12"
dateModified: "2026-08-28"
sourceModified: "2026-08-28"
faq:
  - question: "什么是 ChatGPT 问答笔记？"
    answer: "ChatGPT 问答笔记是以问答配对形式保留用户问题和助手回答的导出笔记。这样每个回答的上下文都会清楚。"
  - question: "为什么不直接总结 ChatGPT 对话？"
    answer: "只需要结论时，摘要很有用。如果你想保留回答背后的提示词、追问、决策和上下文，问答笔记更合适。"
  - question: "可以手动把 ChatGPT 对话整理成笔记吗？"
    answer: "可以。你可以复制对话，将用户问题与助手回答分开、添加标签，再保存为 TXT 或 Markdown。这个方法最适合较短的对话。"
  - question: "ChatGPT 问答笔记最好用什么格式？"
    answer: "TXT 和 Markdown 通常最合适，因为容易搜索、编辑和复用。PDF 更适合阅读或分享，但不便于编辑。"
  - question: "问答笔记比对话记录好吗？"
    answer: "如果要复用，是的。对话记录保留交流内容，而问答笔记让提示词与回答的结构更容易浏览和理解。"
  - question: "问答笔记能用于个人知识库吗？"
    answer: "可以。清晰的问答笔记可以存入笔记应用、项目文件夹或知识库，以后用于写作、研究、学习、编程或规划。"
  - question: "ChatGPT Session Saver 会总结对话吗？"
    answer: "不会。ChatGPT Session Saver 专注于将当前对话保存为清晰的问答式 TXT 笔记。如果需要摘要，可以在导出后另外创建。"
  - question: "什么时候适合使用 ChatGPT Session Saver？"
    answer: "如果你想把当前打开的 ChatGPT 对话保存到本地，并整理为清晰、可搜索、可复用的问答式 TXT 笔记，可以使用 ChatGPT Session Saver。"
---

# 如何将 ChatGPT 对话导出为问答对

## 简要回答

要将 ChatGPT 对话导出为问答对，应把每个用户问题与后续对应的助手回答配在一起。这样即使对话很长，也能保留每个回答的上下文，并方便搜索和复用。

杂乱的 ChatGPT 对话通常包含追问、改写、更正、示例、决策和被放弃的方向。如果把它保存成一大段文本，日后就很难理解。

清晰的问答格式保留原始结构：

**问题：**用户问了什么？  
**回答：**ChatGPT 回答了什么？

这样，对话就更容易搜索、回顾、引用、总结，并复用于笔记、文档、研究或个人知识库。

> **一句话说明：**问答笔记保留每个提示词与回答之间的联系；原始对话记录只保留消息顺序。

## 如何将 ChatGPT 对话整理为问答对

1. 趁当前对话仍打开时捕获内容。
2. 将每条用户提示词与其对应的回答放在一起。
3. 去掉界面杂项，而不是改写对话本身。
4. 将结果保存为可搜索文本，并用清楚的文件名供日后复用。

| 格式 | 保留内容 | 最适合 |
| --- | --- | --- |
| 直接复制粘贴 | 消息顺序，但可能不完整 | 简短聊天 |
| 摘要 | 主要结论 | 快速回顾 |
| 问答对 | 提示词与回答之间的关系 | 复用和搜索 |
| 完整对话记录 | 所有可见消息 | 审查或阅读 |

[ChatGPT Session Saver](/zh-hans/tools/session-saver/) 会将当前聊天提取为清晰的本地问答式 TXT 笔记。

> **将当前聊天导出为问答笔记：**[试用 ChatGPT Session Saver](/zh-hans/tools/session-saver/)。

<figure class="article-visual">
  <img src="/images/notes/chatgpt-thread-to-qa-notes/messy-chatgpt-thread-to-clean-qa-notes.webp" alt="将杂乱的 ChatGPT 对话整理为清晰的问答笔记" width="1600" height="900" loading="eager" fetchpriority="high" />
  <figcaption>目标不只是保存 ChatGPT 对话，而是以日后能复用的结构保留它。</figcaption>
</figure>

## 什么会让 ChatGPT 对话变得杂乱？

当 ChatGPT 对话不再只是一个问题和一个回答时，它就会变得杂乱。

这种情况很快就会发生。

一段有用的对话可能包含：

* 最初的粗略提示词；
* 多个追问；
* 不完整的回答；
* 改写版本；
* 更正；
* 示例；
* 表格；
* 代码块；
* 决策；
* 被否决的想法；
* 最终摘要。

这是正常的。ChatGPT 的实用之处往往就在于这种来回交流。

当你尝试保存对话时，问题才会出现。

在 ChatGPT 中工作时看起来很清楚的长对话，之后可能令人困惑。复制到文档后，你可能不记得某条回答为何写下、是哪条提示词产生了它，或不同版本之间发生了什么变化。

因此，保留结构很重要。

## 为什么原始对话记录往往不够

原始对话记录会按顺序保存交流内容。听起来不错，但并不总是足够。

对话越长，就越难浏览。

原始对话记录可能让你难以看出：

* 一个主题在哪里结束、另一个主题从哪里开始；
* 哪条回答对应哪个问题；
* 哪个版本是最终版本；
* 哪些想法被否决；
* 哪部分值得复用；
* 原始上下文是什么。

这一点很重要，因为 ChatGPT 的回答依赖上下文。

如果不知道两个选项是什么，“使用第二个选项”就没有意义。如果不知道原始任务是什么，改写后的段落就难以理解。看到产生编程说明的确切问题，也更容易判断说明是否可信。

对话记录保留了交流内容；问答笔记让这些内容变得可用。

## 什么是问答笔记？

问答笔记是一种结构化对话形式，每条用户消息都与后续的助手回答配对。

你不再看到这样一段内容：

> 冗长的聊天记录，其中混杂了许多消息、追问、更正和回答。

而是看到这样的内容：

**问题 1：**  
用户想解决什么问题？

**回答 1：**  
ChatGPT 回答了什么？

**问题 2：**  
用户接下来澄清了什么或问了什么？

**回答 2：**  
ChatGPT 如何更新回答？

这种结构保留了每个提示词与回答之间的联系。

这就是它的主要价值。

问答笔记并非只是外观更整齐的对话记录，而是保留对话的逻辑。

配套指南介绍了这种格式本身：[如何将 ChatGPT 对话导出为问答对](/zh-hans/notes/export-chatgpt-question-answer-pairs/)。

## 一个例子说明区别

整理前：

<pre><code>用户：请把这段内容写得更简短。
助手：可以，下面是更简短的版本……
用户：请改成更专业的语气。
助手：下面是语气更专业的版本……</code></pre>

如果没有用户提示词，保存下来的回答就很难理解，因为你看不出不同版本之间改了什么。

整理后：

<pre><code>问题 1：请把这段内容写得更简短。
A1: ...

问题 2：请改成更专业的语气。
A2: ...</code></pre>

问答版本能清楚展示修改过程。

## 整理前后：杂乱对话与清晰问答笔记

| 杂乱对话 | 清晰问答笔记 |
| --- | --- |
| 连续不断的长对话 | 分开的问答对 |
| 难以浏览 | 易于回顾 |
| 上下文可能不清楚 | 每个回答都与其提示词关联 |
| 最终版本可能埋在中间 | 更容易找到有用回答 |
| 难以复用 | 更容易引用、总结或移入笔记 |
| 适合作为记录 | 可作为知识资料使用 |

目标不是缩短对话，而是让它日后更容易使用。

<figure class="article-visual">
  <img src="/images/notes/chatgpt-thread-to-qa-notes/raw-transcript-vs-qa-notes.webp" alt="比较原始 ChatGPT 对话记录与结构化问答笔记" width="1600" height="900" loading="lazy" />
  <figcaption>对话记录保留了交流内容，问答笔记则更方便浏览和复用。</figcaption>
</figure>

## 什么时候问答笔记比摘要更好

摘要可能有用，但它和问答笔记并不相同。

摘要会压缩对话；问答笔记保留对话结构。

| 格式 | 最适合 | 主要风险 |
| --- | --- | --- |
| 摘要 | 快速了解大意 | 可能删掉重要上下文 |
| 原始对话记录 | 完整记录 | 难以浏览和复用 |
| 问答笔记 | 可复用的结构化档案 | 比摘要更长 |
| 只保留最终回答 | 快速复制 | 丢失推理过程 |

只需要结论时，使用摘要。

提示词、决策、替代方案和中间回答仍然重要时，使用问答笔记。

在研究、写作、策略、编程、学习和规划中，问答笔记通常比摘要更有用，因为它保留了回答形成的过程。

## 问答笔记的常见用途

当 ChatGPT 对话不只是一个简单回答时，问答笔记会很有用。

### 研究

你可以把研究问题、来源想法、比较、解释和追问保存为结构化研究日志。

### 写作

你可以保留草稿、改写、标题选项、反馈和最终版本，同时让原始指示保持可见。

如需写作专用流程，请参阅如何[将 ChatGPT 头脑风暴整理为编辑过程记录](/zh-hans/notes/writers-archive-chatgpt-brainstorming-sessions/)。

### 编程

你可以把调试问题、解释、代码建议和修复结果与产生它们的确切提示词放在一起。

### 学习

你可以把辅导式对话整理成学习笔记，让每条解释都对应一个问题。

### 工作与策略

你可以保存规划讨论、被否决的选项、决策和后续步骤，不丢失背后的上下文。

### 个人知识库

你可以把重要的 ChatGPT 对话移入 Obsidian、Notion、本地文件夹或其他笔记系统，作为可复用的参考资料。

## 清晰的问答笔记应包含什么

好的问答笔记应便于浏览和复用。

至少应包含：

* 用户问题；
* 助手回答；
* 问答对之间清楚的分隔；
* 对话的原始顺序；
* 易读的间距；
* 足以让你日后理解回答的上下文。

还可以添加：

* 日期；
* 对话标题；
* 来源网址；
* 标签；
* 章节标题；
* 简短摘要；
* 包含主题和日期的文件名。

简单结构通常比复杂结构更好。

<figure class="article-visual">
  <img src="/images/notes/chatgpt-thread-to-qa-notes/anatomy-of-chatgpt-qa-note.webp" alt="清晰 ChatGPT 问答笔记的组成部分，包括标题、日期、问题、回答和标签" width="1600" height="900" loading="lazy" />
  <figcaption>通常只需简单结构：标题、日期、问题、回答，以及可选的标签或来源链接。</figcaption>
</figure>

## 问答笔记不需要包含什么

清晰的问答笔记不必保留所有界面杂项。

通常不需要包括：

* 侧边栏文本；
* 按钮；
* 除非有用，否则不保留时间戳；
* 除非重要，否则不保留重复生成的回答；
* 无关的界面标签；
* 空消息；
* 重复的套话；
* 复制后损坏的格式。

目标是保留有用的对话，而不是整个视觉界面。

## 简单的问答笔记模板

手动保存 ChatGPT 对话时，可以使用以下模板：

<pre><code># 对话标题
日期：YYYY-MM-DD
主题：简短主题名称

&#35;&#35; 问题 1
用户问题：
...

助手回答：
...

&#35;&#35; 问题 2
用户问题：
...

助手回答：
...

&#35;&#35; 问题 3
用户问题：
...

助手回答：
...</code></pre>

这种格式既能保持对话易读，也不会增加太多结构。

对大多数人来说，清晰的 TXT 或 Markdown 文件已经足够。

## 如何手动把 ChatGPT 对话整理成问答笔记

如果对话较短，你可以手动清理 ChatGPT 对话。

简单的手动流程如下：

1. 将对话复制到纯文本编辑器。
2. 删除重复或无关的界面文本。
3. 分开用户提示词和助手回答。
4. 添加“问题”和“回答”等标签。
5. 保留原始顺序。
6. 只有在已放弃的部分没有用处时，才删除它们。
7. 添加标题和日期。
8. 将文件保存为 TXT 或 Markdown。

对于较短或中等长度的对话，这个方法有效。

但长对话中，手动清理会变得缓慢。你可能漏掉消息、混淆提示词与回答，或花在整理对话上的时间比使用对话的时间还多。

更多内容请阅读[为什么复制粘贴不适合较长的 ChatGPT 对话](/zh-hans/notes/why-copy-paste-fails-long-chatgpt-conversations/)。

## 更快地将长 ChatGPT 对话整理成问答笔记

对于长对话，更好的工作流是一开始就以结构化格式导出当前对话。

实用流程：

1. 让 ChatGPT 对话围绕一个主题或项目展开。
2. 在对话变得太长、无法手动回顾之前导出。
3. 保留原始问答顺序。
4. 将导出内容保存为 TXT 或 Markdown。
5. 用包含主题和日期的清晰文件名命名。
6. 将文件放入笔记应用、项目文件夹或本地档案。
7. 之后如有需要，再添加自己的摘要。

这样你既保留了原始对话，也获得了可用的笔记结构。

关键是不要把长对话变成一整段文本。相关指南介绍了如何[导出较长的 ChatGPT 对话](/zh-hans/notes/export-long-chatgpt-chats/)、[保存长对话而不必一直滚动](/zh-hans/notes/save-long-chatgpt-conversation-without-scrolling/)，或按需[导出单个 ChatGPT 对话](/zh-hans/notes/export-single-chatgpt-conversation/)。

<figure class="article-visual">
  <img src="/images/notes/chatgpt-thread-to-qa-notes/chatgpt-thread-to-reusable-knowledge-workflow.webp" alt="工作流展示将 ChatGPT 对话导出为可复用的问答笔记并保存到知识库" width="1600" height="900" loading="lazy" />
  <figcaption>结构化导出可以把临时聊天变成可复用的知识资料。</figcaption>
</figure>

## 问答笔记的最佳格式

| 格式 | 适合问答笔记吗？ | 原因 |
| --- | --- | --- |
| TXT | 是 | 简单、可搜索、易于保存 |
| Markdown | 是 | 适合笔记应用和文档 |
| PDF | 有时适合 | 适合阅读，不便于编辑 |
| JSON | 适合开发者 | 便于自动化处理，不适合日常阅读 |
| 分享链接 | 不适合 | 适合分享，不适合本地结构化笔记 |

TXT 和 Markdown 通常是问答笔记的最佳格式，因为它们便于搜索、编辑，也容易在工具之间移动。

如果只想阅读或分享对话，PDF 很有用；如果要复用内容，PDF 就没那么方便。

## 问答笔记与只保存最终回答

| 保存方式 | 保留什么 | 丢失什么 |
| --- | --- | --- |
| 只保存最终回答 | 润色后的结果 | 原始提示词、限制条件、被否决的选项 |
| 原始对话记录 | 按顺序排列的全部内容 | 便于浏览和复用的结构 |
| 摘要 | 主要结论 | 详细上下文和确切提示词 |
| 问答笔记 | 提示词与回答结构 | 一些视觉格式 |

对于重要对话，问答笔记通常能在完整性和实用性之间取得最佳平衡。

## 为什么问答笔记有助于复用 AI 内容

如果你想在新的 AI 对话中重新使用以前的 ChatGPT 内容，问答笔记也很有用。

清晰的问答导出让你更容易：

* 只粘贴相关部分；
* 展示原始提示词；
* 保留限制条件；
* 在有上下文的情况下复用回答；
* 让另一个 AI 模型继续工作；
* 将旧对话整理为结构化知识。

这一点很重要，因为较长的 ChatGPT 对话往往包含有用的思考过程，却被困在界面中。

清晰的导出文件能让这些思考变得可携带。

## ChatGPT Session Saver 能提供什么帮助

[ChatGPT Session Saver](/zh-hans/tools/session-saver/) 是一款本地优先的浏览器工具，可将当前打开的 ChatGPT 对话保存为清晰的问答式 TXT 笔记。

如果你想把杂乱或较长的 ChatGPT 对话变成可复用笔记，又不想手动复制并逐条清理消息，它就很有用。

它专注于：

* 当前打开的 ChatGPT 对话；
* 清晰的 TXT 导出；
* 问答结构；
* 本地保存；
* 搜索提取的会话；
* 可复用笔记。

它并不取代所有导出方法。

需要备份完整 ChatGPT 历史记录时，使用官方账户导出。  
想让别人查看对话时，使用分享链接。  
想保存可视化阅读副本时，使用 PDF。  
想把一个对话保存为清晰的本地问答笔记时，使用 ChatGPT Session Saver。

[试用 ChatGPT Session Saver](/zh-hans/tools/session-saver/)

## 何时不需要问答笔记

问答笔记很有用，但并非总是必要。

以下情况可能不需要问答结构：

* 对话只有一个回答；
* 只需要最终的一段文字；
* 聊天是临时的；
* 已经有润色好的最终文档；
* 需要一份用于分享的用于阅读和分享的 PDF；
* 需要 JSON 自动化。

当对话本身有价值时，问答笔记最合适。

如果来回交流很重要，就把它保留下来；如果只需要最终输出，简单复制也许就够了。

## 常见错误

将 ChatGPT 对话整理成笔记时，避免以下错误：

* 只保存最终回答，丢掉提示词；
* 把几个无关主题混在一个笔记中；
* 删除太多上下文；
* 即使已放弃的方向只会增加干扰，也仍全部保留；
* 需要可编辑笔记时却使用 PDF；
* 把分享链接当作私密档案；
* 忘记添加清晰的标题和日期；
* 创建一份没有问答分隔的超长文本文件。

目标不是完美保存每个字，而是让对话日后仍然有用。

## 已保存问答笔记的推荐结构

一份清晰的已保存笔记可以非常简单：

<pre><code>标题：ChatGPT 导出策略构想
日期：2026-06-12
来源：ChatGPT 对话

问题 1：最初的问题是什么？
回答 1：后续给出的回答。

问题 2：哪些内容改变了或得到澄清？
回答 2：更新后的回答。

问题 3：最终有用的输出是什么？
回答 3：最终回答或建议。</code></pre>

对于大多数工作流来说，这已经足够。

以后随时可以再添加摘要、标签或链接。

## 常见问题

### 什么是 ChatGPT 问答笔记？

ChatGPT 问答笔记是以问答配对形式保留用户问题和助手回答的导出笔记。这样每个回答的上下文都会清楚。

### 为什么不直接总结 ChatGPT 对话？

只需要结论时，摘要很有用。如果你想保留回答背后的提示词、追问、决策和上下文，问答笔记更合适。

### 可以手动把 ChatGPT 对话整理成笔记吗？

可以。你可以复制对话，将用户问题与助手回答分开、添加标签，再保存为 TXT 或 Markdown。这个方法最适合较短的对话。

### ChatGPT 问答笔记最好用什么格式？

TXT 和 Markdown 通常最合适，因为容易搜索、编辑和复用。PDF 更适合阅读或分享，但不便于编辑。

### 问答笔记比对话记录好吗？

如果要复用，是的。对话记录保留交流内容，而问答笔记让提示词与回答的结构更容易浏览和理解。

### 问答笔记能用于个人知识库吗？

可以。清晰的问答笔记可以存入笔记应用、项目文件夹或知识库，以后用于写作、研究、学习、编程或规划。

### ChatGPT Session Saver 会总结对话吗？

不会。ChatGPT Session Saver 专注于将当前对话保存为清晰的问答式 TXT 笔记。如果需要摘要，可以在导出后另外创建。

### 什么时候适合使用 ChatGPT Session Saver？

如果你想把当前打开的 ChatGPT 对话保存到本地，并整理为清晰、可搜索、可复用的问答式 TXT 笔记，可以使用 ChatGPT Session Saver。

## 相关文章

* [如何导出较长的 ChatGPT 对话，同时保留上下文](/zh-hans/notes/export-long-chatgpt-chats/)
* [如何在保留上下文的同时复用较长的 ChatGPT 对话](/zh-hans/notes/why-long-chatgpt-chats-are-hard-to-reuse-later/)
* [如何导出单个 ChatGPT 对话](/zh-hans/notes/export-single-chatgpt-conversation/)
* [如何复制完整的 ChatGPT 对话](/zh-hans/notes/copy-entire-chatgpt-conversation/)
* [如何下载完整的 ChatGPT 对话](/zh-hans/notes/download-full-chatgpt-conversation/)
* [ChatGPT Session Saver](/zh-hans/tools/session-saver/)

## 常见问题

### 什么是 ChatGPT 问答笔记？

ChatGPT 问答笔记是以问答配对形式保留用户问题和助手回答的导出笔记。这样每个回答的上下文都会清楚。

### 为什么不直接总结 ChatGPT 对话？

只需要结论时，摘要很有用。如果你想保留回答背后的提示词、追问、决策和上下文，问答笔记更合适。

### 可以手动把 ChatGPT 对话整理成笔记吗？

可以。你可以复制对话，将用户问题与助手回答分开、添加标签，再保存为 TXT 或 Markdown。这个方法最适合较短的对话。

### ChatGPT 问答笔记最好用什么格式？

TXT 和 Markdown 通常最合适，因为容易搜索、编辑和复用。PDF 更适合阅读或分享，但不便于编辑。

### 问答笔记比对话记录好吗？

如果要复用，是的。对话记录保留交流内容，而问答笔记让提示词与回答的结构更容易浏览和理解。

### 问答笔记能用于个人知识库吗？

可以。清晰的问答笔记可以存入笔记应用、项目文件夹或知识库，以后用于写作、研究、学习、编程或规划。

### ChatGPT Session Saver 会总结对话吗？

不会。ChatGPT Session Saver 专注于将当前对话保存为清晰的问答式 TXT 笔记。如果需要摘要，可以在导出后另外创建。

### 什么时候适合使用 ChatGPT Session Saver？

如果你想把当前打开的 ChatGPT 对话保存到本地，并整理为清晰、可搜索、可复用的问答式 TXT 笔记，可以使用 ChatGPT Session Saver。

## 相关文章

本指南属于一个实用系列，介绍如何保存、导出、整理和复用 ChatGPT 对话。

* [比较分享链接与本地导出](/zh-hans/notes/chatgpt-shared-links-vs-local-export/)
* [将 ChatGPT 对话导出为耐久的 TXT 笔记](/zh-hans/notes/export-chatgpt-chats-as-txt/)

* [比较所有长对话导出方法](/zh-hans/notes/export-long-chatgpt-chats/)
* [了解为什么复制粘贴会生成杂乱记录](/zh-hans/notes/why-copy-paste-fails-long-chatgpt-conversations/)
* [保存较长对话，而不必一直滚动](/zh-hans/notes/save-long-chatgpt-conversation-without-scrolling/)
* [导出一个指定的 ChatGPT 对话](/zh-hans/notes/export-single-chatgpt-conversation/)
* [将对话导出为问答对](/zh-hans/notes/export-chatgpt-question-answer-pairs/)
* [归档写作头脑风暴与编辑过程](/zh-hans/notes/writers-archive-chatgpt-brainstorming-sessions/)
* [比较 TXT、Markdown、PDF 与 JSON](/zh-hans/notes/chatgpt-export-formats-txt-markdown-pdf-json/)
* [查看 ChatGPT 导出术语表](/zh-hans/notes/chatgpt-export-glossary/)
* [了解已保存的长对话为何难以复用](/zh-hans/notes/why-long-chatgpt-chats-are-hard-to-reuse-later/)
* [将研究对话保存为结构化笔记](/zh-hans/notes/researchers-save-chatgpt-conversations-structured-notes/)
* [将 ChatGPT 对话整理成学习笔记](/zh-hans/notes/students-turn-chatgpt-chats-into-study-notes/)
* [归档开发者的调试对话](/zh-hans/notes/developers-save-chatgpt-debugging-conversations/)
* [了解浏览器扩展如何读取当前页面](/zh-hans/notes/how-browser-extensions-read-active-chatgpt-page/)
* [了解为什么导出扩展会在界面更新后失效](/zh-hans/notes/why-chatgpt-export-extensions-break-interface-updates/)
* [检查 ChatGPT 导出扩展安全性](/zh-hans/notes/is-chatgpt-export-extension-safe/)
* [安装 ChatGPT Session Saver](/zh-hans/tools/session-saver/)
* [阅读 Session Saver 隐私政策](/tools/session-saver/privacy-policy/)

## 最后一点

杂乱的 ChatGPT 对话并非毫无价值，只是缺少结构。

其中往往已经包含有价值的内容：问题、回答、修改、示例、决策和有用解释。问题在于，如果对话一直困在较长的聊天界面或杂乱记录中，就很难复用。

清晰的问答笔记可以解决这个问题。

它们保留了让对话有价值的来回交流，同时让内容更容易搜索、回顾和日后使用。
