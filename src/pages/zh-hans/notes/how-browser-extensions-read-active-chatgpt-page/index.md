---
layout: ../../../../layouts/ArticleLayout.astro
locale: zh-Hans
title: "浏览器扩展如何读取当前 ChatGPT 页面"
description: "了解浏览器扩展如何通过内容脚本、DOM、权限、activeTab 和本地处理读取当前 ChatGPT 页面。面向 ChatGPT 导出工具的实用说明。"
canonical: "/zh-hans/notes/how-browser-extensions-read-active-chatgpt-page/"
heroImage: "/images/notes/how-browser-extensions-read-active-chatgpt-page/how-browser-extensions-read-active-chatgpt-page.webp"
datePublished: "2026-06-13"
dateModified: "2026-06-13"
sourceModified: "2026-06-13"
faq:
  - question: "浏览器扩展如何读取 ChatGPT 页面？"
    answer: "浏览器扩展可以在页面上运行内容脚本来读取当前 ChatGPT 页面。如果扩展拥有所需权限，内容脚本就能检查页面的 DOM 并提取可见对话内容。"
  - question: "什么是内容脚本？"
    answer: "内容脚本是扩展在网页上下文中运行的 JavaScript。它可以读取或修改页面 DOM，同时与网页自身的 JavaScript 环境隔离。"
  - question: "什么是 DOM？"
    answer: "DOM，即文档对象模型，是浏览器对网页的结构化表示。聊天消息、按钮、标题和其他页面元素都以 DOM 节点的形式存在。"
  - question: "ChatGPT 导出扩展会读取我的整个账户吗？"
    answer: "不一定。单个聊天导出扩展通常只关注浏览器当前打开的对话。这与账户级导出不同。"
  - question: "为什么 ChatGPT 导出扩展需要权限？"
    answer: "扩展需要权限，以便浏览器知道它可以访问哪些页面或 API。权限应与扩展用途相符，并且应有清楚说明。"
  - question: "什么是 activeTab 权限？"
    answer: "用户启用扩展后，例如点击工具栏按钮，activeTab 权限会让扩展临时访问当前活动标签页。"
  - question: "为什么本地处理很重要？"
    answer: "本地处理很重要，因为扩展可以直接在浏览器中提取并整理对话，而不必把聊天上传到后端服务器。"
  - question: "为什么 ChatGPT 导出扩展有时会失效？"
    answer: "当 ChatGPT 界面发生变化时，扩展可能失效。如果消息结构、DOM 属性、滚动行为或渲染方式改变，扩展可能需要更新，才能正确找到并导出消息。"
---

# 浏览器扩展如何读取当前 ChatGPT 页面

## 简要回答

浏览器扩展可以通过在当前浏览器标签页中运行脚本来读取当前 ChatGPT 页面。

脚本可以检查页面结构、查找消息元素、提取可见对话文本，并将其整理成 TXT 或 Markdown 等可导出格式。

ChatGPT 导出工具的基本流程是：

<pre><code>当前 ChatGPT 页面
→ 浏览器扩展运行内容脚本
→ 内容脚本读取页面 DOM
→ 扩展提取对话内容
→ 生成导出文件</code></pre>

这并不自动意味着扩展可以读取你的完整账户历史记录，也不意味着它会上传对话。安全与隐私模式取决于权限、数据处理方式，以及工具是在本地处理导出内容还是将内容发送到后端。

> **一句话说明：**ChatGPT 导出扩展通常通过内容脚本和 DOM 读取当前页面，而不是神奇地访问你账户中的每段对话。

<figure class="article-visual">
  <img src="/images/notes/how-browser-extensions-read-active-chatgpt-page/how-browser-extensions-read-active-chatgpt-page.webp" alt="插图展示浏览器扩展通过内容脚本和 DOM 结构读取当前 ChatGPT 页面" width="1600" height="900" loading="eager" fetchpriority="high" />
  <figcaption>获得权限后，浏览器扩展可以在当前页面运行内容脚本并检查页面结构。</figcaption>
</figure>

## “读取当前 ChatGPT 页面”是什么意思

听到扩展可以“读取页面”时，这种说法可能显得含糊或令人担心。

实际情况通常更具体：

* 用户在浏览器中打开一段 ChatGPT 对话；
* 用户点击或启用扩展；
* 扩展在当前页面运行代码；
* 代码检查页面结构；
* 代码从可见或已加载的对话中提取消息内容；
* 扩展将内容整理为可导出的格式。

这不同于：

* 登录用户的 ChatGPT 账户；
* 下载全部账户历史记录；
* 自动访问所有以前的聊天；
* 读取无关网站；
* 把所有消息上传到服务器。

权限范围合理的导出扩展应清楚说明这些区别。

## 简单架构

浏览器扩展通常由若干部分组成。

对于 ChatGPT 导出扩展，重要部分如下：

| 扩展部分 | 作用 |
| --- | --- |
| 弹出窗口或工具栏界面 | 让用户启动导出 |
| 后台脚本或 service worker | 协调扩展操作 |
| 内容脚本 | 在页面运行并读取 DOM |
| 权限 | 告诉浏览器扩展可以访问什么 |
| 导出逻辑 | 将提取出的消息整理为文件 |

简化后的流程如下：

<pre><code>用户点击扩展
→ 扩展获得当前标签页访问权限
→ 内容脚本在 ChatGPT 页面运行
→ 脚本找到对话消息
→ 导出逻辑整理输出
→ 用户下载或复制结果</code></pre>

真正与页面交互的是内容脚本。

<figure class="article-visual">
  <img src="/images/notes/how-browser-extensions-read-active-chatgpt-page/browser-extension-architecture.webp" alt="浏览器扩展架构图：展示弹出窗口界面、后台 service worker、内容脚本、页面 DOM 和导出文件" width="1600" height="900" loading="lazy" />
  <figcaption>浏览器扩展通常由用户界面、后台逻辑、内容脚本、权限和导出逻辑组成。</figcaption>
</figure>

## 什么是内容脚本？

**内容脚本**是浏览器扩展在网页上运行的 JavaScript。

在 ChatGPT 导出工作流中，内容脚本可以：

* 检查页面；
* 读取消息元素中的文本；
* 查找用户和助手消息；
* 在页面加载时观察变化；
* 提取代码块或表格；
* 将提取内容发送回扩展；
* 帮助创建本地导出文件。

内容脚本很有用，因为它可以直接接触页面内容。

网站不必提供专用导出 API。内容脚本可以读取浏览器已经渲染的页面。

官方参考：[Chrome 扩展：内容脚本](https://developer.chrome.com/docs/extensions/develop/concepts/content-scripts)

## 内容脚本与隔离环境

Chrome 内容脚本在隔离环境中运行。

也就是说，扩展脚本与网页自身的 JavaScript 分开。

这样可以减少冲突。

扩展可以检查页面 DOM，但扩展 JavaScript 的变量不会自动与网页 JavaScript 的变量混在一起。

通俗来说：

> 内容脚本可以看到页面结构，但它并不会因此直接变成网站代码的一部分。

这也是浏览器扩展采用权限系统的原因之一。

官方参考：[Chrome 扩展：内容脚本](https://developer.chrome.com/docs/extensions/develop/concepts/content-scripts)

## 什么是 DOM？

**DOM** 是文档对象模型（Document Object Model）的缩写。

它是浏览器对网页的结构化表示。

浏览器中显示的页面包含以下 DOM 元素：

* 标题；
* 段落；
* 按钮；
* 链接；
* 表单；
* 聊天消息；
* 代码块；
* 表格；
* 容器；
* 隐藏或可见部分。

ChatGPT 对话页面也有 DOM。

具体结构会随着时间变化，但概念上它包含：

* 消息容器；
* 用户提示；
* 助手回答；
* 代码块；
* 表格；
* 按钮；
* 输入区域；
* 侧边栏元素；
* 界面标签。

内容脚本可以检查这些元素，并决定哪些部分适合导出。

## 扩展如何找到对话消息

ChatGPT 导出扩展通常需要区分页面中的对话内容和界面杂项。

它可能会查找以下模式：

* 消息容器；
* 用户消息块；
* 助手消息块；
* 文本节点；
* 代码块；
* 表格；
* 消息顺序；
* 当前对话中的可见内容。

之后还需要忽略：

* 侧边栏项目；
* 按钮；
* 导航；
* 空元素；
* 重复标签；
* 无关界面文本；
* 隐藏或重复的节点。

这比听起来更难。

有用的导出内容不等于“页面上的所有文本”。

有用的导出应保留对话结构。

<figure class="article-visual">
  <img src="/images/notes/how-browser-extensions-read-active-chatgpt-page/dom-content-vs-interface-noise.webp" alt="示意图展示浏览器扩展如何在导出前区分 ChatGPT 对话内容与界面杂项" width="1600" height="900" loading="lazy" />
  <figcaption>有用的导出应保留提示、回答、代码、表格和顺序，同时忽略无关界面杂项。</figcaption>
</figure>

## 一个简单的概念示例

下面是一个用于说明 DOM 读取思路的简化示例。

它不是生产代码，也不针对当前 ChatGPT 界面。

<pre><code>const messageNodes = document.querySelectorAll("[data-message-author-role]");

const messages = Array.from(messageNodes).map((node) =&gt; {
  return {
    role: node.getAttribute("data-message-author-role"),
    text: node.innerText.trim()
  };
});

console.log(messages);</code></pre>

核心思路很简单：

1. 查找看起来像消息的元素。
2. 读取它们的角色或位置。
3. 提取文本。
4. 保留顺序。
5. 整理输出格式。

真正的导出工具通常需要更多逻辑，尤其要处理较长对话、代码块、表格、延迟加载和界面变化。

## 读取可见页面内容与账户导出不同

读取当前页面的浏览器扩展通常处理的是浏览器当前打开的内容。

这不同于账户导出。

| 工作流 | 通常处理的内容 |
| --- | --- |
| 当前页面导出 | 浏览器当前打开的一段对话 |
| 官方账户导出 | 更广泛的账户级数据 |
| 分享链接 | 向别人展示一段对话 |
| 云端备份工具 | 远程存储或同步导出内容 |

这一区别对隐私和使用预期很重要。

单个聊天导出扩展不应声称自己能备份完整账户。

完整账户导出工作流也不等于把一个当前对话保存为可复用笔记。

相关文章：[如何导出单个 ChatGPT 对话](/zh-hans/notes/export-single-chatgpt-conversation/)

## 为什么需要浏览器权限

浏览器扩展需要权限，因为浏览器会控制它们可以访问什么。

权限有助于回答以下问题：

* 扩展能否在这个页面运行？
* 能否注入脚本？
* 能否访问当前活动标签页？
* 能否保存设置？
* 能否与指定网站交互？
* 能否使用浏览器 API？

ChatGPT 导出扩展可能需要权限，才能在当前 ChatGPT 页面运行内容脚本并提取对话。

权限本身并不自动有害。

但它应与用途相符。

官方参考：[Chrome 扩展：声明权限](https://developer.chrome.com/docs/extensions/develop/concepts/declare-permissions)

## 什么是 activeTab？

<code>activeTab</code> 权限会在用户启用扩展后，临时授予它访问当前活动标签页的能力。

例如，用户在打开 ChatGPT 对话时点击扩展按钮。

接着，扩展可能会获得该标签页的临时访问权，以便运行导出逻辑。

与请求访问许多网站的广泛权限相比，如果扩展的构建方式适当，这种方式可能更注重隐私。

官方参考：[Chrome 扩展：activeTab 权限](https://developer.chrome.com/docs/extensions/develop/concepts/activeTab)

## 简化的 manifest 示例

浏览器扩展会在 manifest（清单）中声明权限。

简化的 Manifest V3 示例可能如下：

<pre><code>{
  "manifest_version": 3,
  "name": "Example Chat Export Tool",
  "version": "1.0.0",
  "permissions": ["activeTab", "scripting"],
  "background": {
    "service_worker": "background.js"
  },
  "action": {
    "default_popup": "popup.html"
  }
}</code></pre>

这个示例刻意保持简单。

它展示了扩展可以请求与当前标签页交互并注入脚本的权限。

实际扩展可能会根据功能需要不同权限。

## activeTab 与主机权限

扩展可以通过不同方式获得页面访问权限。

两个常见概念是：

| 权限类型 | 通俗解释 |
| --- | --- |
| <code>activeTab</code> | 用户操作后临时访问当前标签页 |
| 主机权限 | 访问指定网站或网址模式 |

对于简单的当前页面导出工具，<code>activeTab</code> 可以是范围更窄的权限模式。

对于需要在指定网站自动运行的工具，可能会使用主机权限。

合适的模式取决于产品本身。

关键是权限模式应该容易解释。

<figure class="article-visual">
  <img src="/images/notes/how-browser-extensions-read-active-chatgpt-page/activetab-vs-host-permissions.webp" alt="比较浏览器扩展中的 activeTab 与主机权限" width="1600" height="900" loading="lazy" />
  <figcaption>合适的权限模式取决于任务。对于当前页面导出，由用户触发的较窄访问范围更容易说明。</figcaption>
</figure>

## <code>scripting</code> 权限有什么作用？

<code>scripting</code> 权限允许扩展注入或执行脚本。

导出工具可以在用户启动导出后使用它，在当前页面运行内容脚本。

简化的后台脚本可能会执行类似操作：

<pre><code>chrome.action.onClicked.addListener(async (tab) =&gt; {
  await chrome.scripting.executeScript({
    target: { tabId: tab.id },
    files: ["content-script.js"]
  });
});</code></pre>

这不是完整的导出系统。

它只展示基本思路：

> 用户操作 → 脚本在当前活动标签页运行。

官方参考：[Chrome 扩展：chrome.scripting](https://developer.chrome.com/docs/extensions/reference/api/scripting)

## 扩展能读取什么

只要页面内容存在于 DOM 中，且脚本有权访问，内容脚本就能读取这些内容。

对于 ChatGPT 导出工具，这可能包括：

* 可见消息文本；
* 已加载的较早消息；
* 助手回答；
* 用户提示；
* 代码块；
* 表格；
* 消息顺序；
* 页面中的标题或标签。

但扩展不会自动获得完美访问能力。

它可能受以下因素限制：

* 当前加载的内容；
* 页面渲染消息的方式；
* 延迟加载；
* 虚拟滚动；
* Shadow DOM 或动态界面模式；
* 浏览器权限；
* 扩展自身逻辑；
* ChatGPT 界面变化。

这就是长对话导出在技术上有难度的原因。

## 为什么长聊天更难

从页面读取简短对话可能很容易。

较长的 ChatGPT 对话则更难，因为：

* 早期消息可能不会一次全部加载；
* 页面可能采用动态渲染；
* 滚动位置会产生影响；
* 消息元素可能出现或消失；
* 代码块和表格需要特殊处理；
* 重新生成的回答可能产生重复内容；
* 页面结构可能随时间变化。

因此，可靠的长对话导出并不只是一个简单的“复制所有文本”按钮。

相关文章：[为什么较长的 ChatGPT 对话日后难以复用](/zh-hans/notes/why-long-chatgpt-chats-are-hard-to-reuse-later/)

## 为什么界面变化后 ChatGPT 导出扩展会失效

读取页面的浏览器扩展依赖对页面结构的一些假设。

如果网站界面改变，这些假设就可能失效。

例如：

* 消息容器可能改变；
* 角色标记可能改变；
* 代码块的渲染方式可能改变；
* 滚动行为可能改变；
* 延迟加载方式可能改变；
* 按钮或标签可能移动；
* 旧选择器可能不再匹配。

这并不总是说明扩展构建得不好。

也可能只是页面发生了变化。

由于网页界面并非永远固定，好的导出工具需要维护。

关于这些故障原因的具体说明，请阅读[为什么 OpenAI 更新界面后 ChatGPT 导出扩展会失效](/zh-hans/notes/why-chatgpt-export-extensions-break-interface-updates/)。

## 本地处理很重要

本地处理是指扩展在浏览器中提取并整理对话，不需要把聊天上传到后端服务器。

这一点很重要，因为 ChatGPT 对话可能包含敏感信息。

如果用户只需要在自己的设备上获得一个文件，本地工作流可以减少数据暴露。

本地处理适用于：

* 私人笔记；
* 一个当前对话；
* 简单 TXT 导出；
* 问答形式结构；
* 避免不必要的云端存储；
* 让工作流易于理解。

本地处理并不能自动证明工具安全。

但如果产品不需要云同步、服务器端处理或团队功能，本地优先是一种有用的隐私模式。

相关文章：[使用 ChatGPT 导出扩展安全吗？](/zh-hans/notes/is-chatgpt-export-extension-safe/)

## 本地处理与后端上传

| 模式 | 工作方式 | 信任问题 |
| --- | --- | --- |
| 本地处理 | 在浏览器中提取并整理对话 | 工具是否让数据留在本地？ |
| 后端上传 | 将对话发送到服务器处理或存储 | 谁接收、保存并掌控数据？ |

后端上传并非自动错误。

它可能用于：

* 同步；
* 云端备份；
* AI 摘要；
* 团队协作；
* 跨设备访问；
* 服务器端搜索。

但如果工具的用途只是导出一个当前聊天，后端上传就应得到清楚说明和合理解释。

<figure class="article-visual">
  <img src="/images/notes/how-browser-extensions-read-active-chatgpt-page/local-processing-vs-backend-upload.webp" alt="数据流示意图比较 ChatGPT 导出扩展的本地处理和后端上传方式" width="1600" height="900" loading="lazy" />
  <figcaption>本地处理会让导出流程留在浏览器内；后端上传则要求用户信任服务器端的数据流。</figcaption>
</figure>

## 注重隐私的当前页面导出工具应说明什么

注重隐私的 ChatGPT 导出扩展应清楚说明：

* 会读取哪个页面；
* 何时读取页面；
* 是否需要用户操作；
* 是否只读取当前对话；
* 是否上传对话内容；
* 请求哪些权限；
* 导出什么格式；
* 是否要求登录；
* 是否会保存任何内容；
* 导出文件会保存在哪里。

数据流越容易理解，用户就越容易信任工具。

## 开发者应考虑什么

构建 ChatGPT 导出扩展时，技术问题不只有提取。

还要考虑信任。

开发者应思考：

* 扩展能否使用更窄的权限？
* 能否由明确的用户操作触发？
* 能否在本地完成导出？
* 输出能否避免界面杂项？
* 工具能否保留问答结构？
* 能否处理较长的对话？
* DOM 改变时能否妥善处理失败？
* 隐私政策能否准确说明数据流？

好的导出工具既要实用，也要易于理解。

## 用户应考虑什么

使用 ChatGPT 导出扩展时，你不必了解所有实现细节。

但应理解基本情况：

* 扩展可能需要读取当前页面；
* 读取当前页面通常通过内容脚本完成；
* 权限应与导出任务相符；
* 本地处理让用户拥有更直接的掌控；
* 云端处理需要更多信任；
* 长聊天在技术上更难可靠导出。

如果扩展无法用通俗语言解释其访问模式，请谨慎使用。

## ChatGPT Session Saver 适合什么场景

[ChatGPT Session Saver](/zh-hans/tools/session-saver/) 是一款本地优先的浏览器工具，可将当前打开的 ChatGPT 对话保存为清晰的问答式 TXT 笔记。

它专注于当前对话，而不是完整账户导出。

它围绕以下用途设计：

* 一个当前 ChatGPT 页面；
* 本地优先导出；
* 清晰的问答形式文本笔记；
* TXT 输出；
* 可复用笔记；
* 避免手动复制后再清理。

它不是：

* 完整账户导出工具；
* 云端备份产品；
* PDF 优先的导出工具；
* JSON 自动化工具；
* 历史聊天批量归档工具。

这个范围很重要。

保存一个当前对话的工具，可以采用与云端账户中存储所有对话的工具不同的隐私和权限模式。

安装前请查看产品当前的[隐私政策](/tools/session-saver/privacy-policy/)和扩展权限。

试用 [ChatGPT Session Saver](/zh-hans/tools/session-saver/)。

## 常见误解

### “如果扩展可以读取一个页面，它就能读取我账户中的所有内容。”

不一定。

当前页面导出工具通常只处理浏览器中打开的对话。这与访问完整账户不同。

### “权限总是不好的。”

不是。权限是浏览器控制扩展访问能力的方式。

问题不在于权限本身，而在于权限是否不必要或未作解释。

### “本地导出意味着没有风险。”

不一定。

本地导出是一种有用的隐私模式，但用户仍应检查权限、隐私政策和产品行为。

### “内容脚本和网站脚本是一回事。”

不完全一样。

内容脚本会在页面上运行，但在 Chrome 中，它会处于与页面自身 JavaScript 环境隔离的环境中。

### “导出聊天就是复制文本。”

对于简短聊天，也许如此。

对于较长对话，可靠导出还需要保留顺序、角色、消息边界、代码块、表格和上下文。

## ChatGPT 导出指南系列

本指南属于一个实用系列，介绍如何保存、导出、整理和复用 ChatGPT 对话。

* [比较分享链接与本地导出](/zh-hans/notes/chatgpt-shared-links-vs-local-export/)
* [将 ChatGPT 对话导出为适合长期保存的 TXT 笔记](/zh-hans/notes/export-chatgpt-chats-as-txt/)

* [比较所有长对话导出方法](/zh-hans/notes/export-long-chatgpt-chats/)
* [导出一个指定的 ChatGPT 对话](/zh-hans/notes/export-single-chatgpt-conversation/)
* [了解为什么复制粘贴会失败](/zh-hans/notes/why-copy-paste-fails-long-chatgpt-conversations/)
* [保存较长对话，而不必一直滚动](/zh-hans/notes/save-long-chatgpt-conversation-without-scrolling/)
* [将杂乱的线程整理成清晰的问答笔记](/zh-hans/notes/chatgpt-thread-to-qa-notes/)
* [将 ChatGPT 对话导出为问答对](/zh-hans/notes/export-chatgpt-question-answer-pairs/)
* [了解为什么长对话日后难以复用](/zh-hans/notes/why-long-chatgpt-chats-are-hard-to-reuse-later/)
* [比较 TXT、Markdown、PDF 与 JSON 导出格式](/zh-hans/notes/chatgpt-export-formats-txt-markdown-pdf-json/)
* [阅读 ChatGPT 导出术语表](/zh-hans/notes/chatgpt-export-glossary/)
* [将研究对话保存为结构化笔记](/zh-hans/notes/researchers-save-chatgpt-conversations-structured-notes/)
* [将 ChatGPT 对话整理成学习笔记](/zh-hans/notes/students-turn-chatgpt-chats-into-study-notes/)
* [归档开发者的调试对话](/zh-hans/notes/developers-save-chatgpt-debugging-conversations/)
* [归档写作头脑风暴与编辑过程](/zh-hans/notes/writers-archive-chatgpt-brainstorming-sessions/)
* [了解为什么界面更新后导出扩展会失效](/zh-hans/notes/why-chatgpt-export-extensions-break-interface-updates/)
* [检查 ChatGPT 导出扩展安全性](/zh-hans/notes/is-chatgpt-export-extension-safe/)
* [安装 ChatGPT Session Saver](/zh-hans/tools/session-saver/)
* [阅读 Session Saver 隐私政策](/tools/session-saver/privacy-policy/)

## 常见问题

### 浏览器扩展如何读取 ChatGPT 页面？

浏览器扩展可以在页面上运行内容脚本来读取当前 ChatGPT 页面。如果扩展拥有所需权限，内容脚本就能检查页面的 DOM 并提取可见对话内容。

### 什么是内容脚本？

内容脚本是扩展在网页上下文中运行的 JavaScript。它可以读取或修改页面 DOM，同时与网页自身的 JavaScript 环境隔离。

### 什么是 DOM？

DOM，即文档对象模型，是浏览器对网页的结构化表示。聊天消息、按钮、标题和其他页面元素都以 DOM 节点的形式存在。

### ChatGPT 导出扩展会读取我的整个账户吗？

不一定。单个聊天导出扩展通常只关注浏览器当前打开的对话。这与账户级导出不同。

### 为什么 ChatGPT 导出扩展需要权限？

扩展需要权限，以便浏览器知道它可以访问哪些页面或 API。权限应与扩展用途相符，并且应有清楚说明。

### 什么是 activeTab 权限？

用户启用扩展后，例如点击工具栏按钮，activeTab 权限会让扩展临时访问当前活动标签页。

### 为什么本地处理很重要？

本地处理很重要，因为扩展可以直接在浏览器中提取并整理对话，而不必把聊天上传到后端服务器。

### 为什么 ChatGPT 导出扩展有时会失效？

当 ChatGPT 界面发生变化时，扩展可能失效。如果消息结构、DOM 属性、滚动行为或渲染方式改变，扩展可能需要更新，才能正确找到并导出消息。

## 最后一点

浏览器扩展无需神奇地访问所有内容，也能导出 ChatGPT 对话。

它通常通过内容脚本读取当前页面、检查 DOM，并将对话整理成文件。

关键问题不只是技术层面的。

它们也关乎信任：

* 扩展可以访问什么？
* 它何时运行？
* 会提取什么？
* 会上传任何内容吗？
* 权限模式是否与功能相符？

好的 ChatGPT 导出工具应让这些问题的答案易于理解。
