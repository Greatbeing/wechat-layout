---
name: wechat-layout
description: 把 Markdown/文稿排成可直接复制粘贴进微信公众号编辑器的内联样式 HTML，内置 12 套风格、微信兼容白名单和零依赖校验器。USE WHEN 用户提到「公众号排版」「公众号文章」「微信推文」「公众号图文」「排成公众号格式」「公众号 HTML」「md 转公众号」「wechat article HTML」，或要求把文章/报告/脚本做成能贴进 mp.weixin.qq.com 编辑器的格式。NOT FOR 小红书/知乎/微博等非微信平台排版，也不是文章写作本身。
user_invocable: true
version: "1.0.0"
---

# wechat-layout：公众号排版

把文稿变成**微信编辑器吃得住**的 HTML。产物是一个 `.html` 文件：浏览器打开 → 全选复制 → 粘进公众号编辑器，样式原样保留。

## 核心模型：四道关

HTML 到读者手机要过四道处理，每道都会删东西，规则按**最严的一道**写就对了：

1. **编辑器**（粘贴时）改写标签、删属性
2. **服务器**（保存时）按固定规则过滤 CSS/HTML/SVG
3. **页面**（读者打开）清 class、深色模式改色
4. **手机** iOS/Android/鸿蒙渲染差异

所以：**只用内联 `style`，只用白名单属性，不依赖 id/class/position**。详细白名单与黑名单在 `references/wechat-rules.md`。

## 流程

1. **定风格**：用户没说就按内容选（规则见下表），说清选了哪套、为什么。
2. **写 HTML**：先取 `references/components.md` §0 的文件骨架，再按 `references/styles.md` 取色板与字号，按 `components.md` 取标题/引用/列表/卡片/分割线的现成写法。每个元素都带完整内联样式——`<p>` 不继承 `<section>` 的样式，正文字号/颜色/行高必须写在每个 `<p>` 上。
3. **图片**：用户给了本地路径 → 读图，输出 `<img>` 并在交付说明里提示「图片需在编辑器里重新插入，外链会被过滤」；用户没给图 → 留占位注释 `<!-- 图片：xxx -->`，不编造 URL。
4. **校验**：写完必跑校验器，路径相对本 skill 基目录：`python <skill目录>/scripts/validate.py <文件.html>`。有 FAIL 必修到 0；WARN 逐条看，修不掉的在交付时说明。校验器说明见 `references/validate.md`。
5. **交付**：告诉用户三件事——风格名、怎么用（浏览器打开→全选→复制→粘贴）、校验结果摘要和任何遗留 WARN。

完成标准：校验器 FAIL=0，产物在浏览器里打开是一篇完整的文章（不是模板骨架）。

## 风格速选

| 内容类型 | 风格 |
|---|---|
| 政务/机构/报告/分析 | 政务简报、极简商务 |
| 知识/教程/深度 | 高端知识 |
| 生活方式/读书/情感 | 清新文艺、温柔治愈 |
| 科技/AI/互联网 | 科技未来 |
| 年轻品牌/活动 | 活力创意、甜美少女 |
| 文化/历史 | 复古优雅 |
| 时尚/杂志 | 杂志编辑 |
| 环保/户外/健康 | 自然生态 |
| 奢侈品/精品 | 高端质感 |

完整 12 套色板、字号、分割线样式在 `references/styles.md`。

## 硬规则（每条都是实测会被删/坏的）

- 标签只用 `section p span h1-h6 strong em ul ol li blockquote table br img hr sup sub`；其余（`script style link iframe video audio input form`）连同内容删除
- `position` 整条删 → `top/left/z-index` 写了无效；`filter` 删；`id` 删；`on*` 删
- `url()` 只认 `mmbiz.qpic.cn mmecoa.qpic.cn wx.qlogo.cn res.wx.qq.com`，外链图片删元素
- 正文 `<a>` 外链在微信内**不可点击**（只显示文字）→ 链接改成脚注文本「（链接：xxx，见文末）」或提示用户用「阅读原文」
- `text-align` 不用 `start/end`；`line-height` 不小于 `font-size`（多行叠字）；`<pre>` 不包正文
- 固定 `width` 不超过 677px，容器不写 `width`，用 `max-width:100%` 自适应
- 嵌套：同名标签同样式单子节点链 ≤10 层；`<span>` 内不包块级

更多细节（单位、渐变、深色模式、SVG）见 `references/wechat-rules.md`。

## 组件库路由

| 需要 | 去哪 |
|---|---|
| 文件骨架 / 正文段落 | `references/components.md` §0 |
| 标题（居中/左竖线/装饰线/emoji） | §1 |
| 引用块 / 金句 | §2 |
| 列表（圆点/序号/菱形） | §3 |
| 卡片（信息/人物/数据） | §4 |
| 分割线 | §5 |
| 表格 | §6 |
| 代码块 | §7 |
| 页脚/引导关注 | §8 |

## 本仓库的两种用法

- **Skill（本文档）**：LLM 直接按 `references/` 的规则和组件写 HTML，再用 `scripts/validate.py` 把关。适合单篇定制、风格混搭、含表格/卡片等复杂结构。
- **Python 渲染器**（`scripts/format_article.py`）：批量把 Markdown 套进 11 套预设模板，CLI 一行出结果。适合风格固定、内容是标准 Markdown、不需要定制的场景。它的解析能力有限（不支持表格、删除线、缩进代码块），输出同样应过一遍 `scripts/validate.py`。

两者共用 `styles/style_configs.py` 的色板。`pdfs/style-NN.html` 是完整预览页而非可粘贴片段，不要直接复制。
