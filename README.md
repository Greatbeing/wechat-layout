# wechat-layout

> 微信公众号图文排版 — AI Agent Skill

[🎨 在线预览](https://greatbeing.github.io/wechat-layout/) · [English](#english) | [中文](#中文)

---

## 中文

### 一句话

把 Markdown/文稿变成**可直接复制粘贴进微信公众号编辑器**的内联样式 HTML。浏览器打开 → 全选复制 → 粘进编辑器，样式原样保留。

### 快速开始（30秒）

**1. 安装 skill**

```bash
git clone https://github.com/Greatbeing/wechat-layout.git
cp -r wechat-layout/skill ~/.dsh/skills/wechat-layout   # 或 ~/.claude/skills/
```

**2. 对 Agent 说话**

> 「把这篇排成公众号格式，用政务简报风格」

或调用 `/wechat-layout`。Agent 会按内容选风格、写 HTML、跑校验器，然后告诉你怎么粘贴。

**3. 粘进编辑器**

浏览器打开生成的 `.html` → `Ctrl+A` → `Ctrl+C` → 公众号编辑器 `Ctrl+V`。

---

### 核心能力

| 能力 | 说明 |
|---|---|
| **12 套预设风格** | 政务简报、极简商务、清新文艺、活力创意、高端质感、复古优雅、科技未来、温柔治愈、杂志编辑、自然生态、甜美少女、高端知识 |
| **微信官方规范白名单** | 对齐《公众平台编辑器插件开发规范》（2026-08）：`position`/`filter`/`id`/事件属性会被服务器删掉，本项目模板全部避开 |
| **零依赖校验器** | `skill/scripts/validate.py`，FAIL 清零才算完成，WARN 逐条核对 |
| **自适应画布** | 设计宽度 677px，容器 `max-width:100%`，手机/PC 都正常 |

### 效果预览

![手机端渲染示例：政务简报风格](skill/assets/preview-mobile.png)

> 这是「政务简报」风格在手机端的渲染效果：红色左竖线小节、三栏数据卡、方块列表、时间轴，全部用微信白名单标签 + 内联样式实现。

### 两种用法

1. **Agent Skill（推荐）**：LLM 直接按 `skill/references/` 的规则和组件写 HTML，写完用 `skill/scripts/validate.py` 把关。适合单篇定制、风格混搭、含表格/卡片的复杂结构。
2. **Python 渲染器**：批量把 Markdown 套进 11 套预设模板，CLI 一行出结果。适合风格固定、内容是标准 Markdown 的场景。它的解析能力有限（不支持表格、删除线、缩进代码块），输出同样应过一遍校验器。

两者共用 `styles/style_configs.py` 的色板。

---

### 安装

| 平台 | 导入方式 |
|---|---|
| **Agent Skill（DSH/Claude Code 等）** | `cp -r wechat-layout/skill ~/.dsh/skills/wechat-layout`，装好后说「把这篇排成公众号格式」或调用 `/wechat-layout` |
| **Coze** | 创建 Plugin，将 `skill/SKILL.md` + `skill/references/*.md` 填入 Prompt |
| **GPTs** | 将 `skill/SKILL.md` 粘贴到 Instructions，references 作为知识文件上传 |
| **Dify** | 创建工具，将 `skill/SKILL.md` 作为 Prompt 模板 |
| **Python 只用渲染器** | `git clone ... && cd wechat-layout && python scripts/format_article.py --list` |

### 风格速查

| 风格 | 适用场景 |
|---|---|
| 政务简报 | 体制内公文、工作动态、通知解读 |
| 极简商务 | 企业号、职场、行业分析 |
| 清新文艺 | 生活方式、读书、慢节奏 |
| 活力创意 | 年轻品牌、活动推广、娱乐 |
| 高端质感 | 奢侈品、精品内容 |
| 复古优雅 | 文化历史、怀旧主题 |
| 科技未来 | 科技、AI、互联网（深色主题） |
| 温柔治愈 | 情感心理、生活感悟 |
| 杂志编辑 | 时尚美妆、高对比排版 |
| 自然生态 | 环保户外、健康生活 |
| 甜美少女 | 美妆穿搭、少女心 |
| 高端知识 | 知识付费、人物图谱、深度内容 |

### 技术规范（精简）

- 只用内联 `style`，不依赖 `class`/`id`，不写 `position`/`filter`
- 正文图片外链会被微信过滤：粘贴后需在编辑器内重新插入图片
- 正文 `<a>` 外链在微信内不可点击：改成脚注文本，或用「阅读原文」
- 详细白名单与黑名单：`skill/references/wechat-rules.md`

### 许可证

[MIT License](LICENSE)

---

## English

### One line

Turn Markdown/drafts into inline-CSS HTML you can **copy-paste directly into the WeChat Official Account editor**. Open in browser → `Ctrl+A` → `Ctrl+C` → paste into the editor, styles preserved.

### Quick start (30 seconds)

**1. Install the skill**

```bash
git clone https://github.com/Greatbeing/wechat-layout.git
cp -r wechat-layout/skill ~/.dsh/skills/wechat-layout   # or ~/.claude/skills/
```

**2. Tell your agent**

> "Format this for WeChat, use the 政务简报 (government brief) style"

or invoke `/wechat-layout`. The agent picks a style, writes the HTML, runs the validator, and tells you how to paste.

**3. Paste into the editor**

Open the `.html` in browser → `Ctrl+A` → `Ctrl+C` → WeChat editor `Ctrl+V`.

---

### Core capabilities

| Capability | Description |
|---|---|
| **12 preset styles** | 政务简报, Minimalist Business, Fresh Literary, Vibrant Creative, Premium Luxury, Vintage Elegant, Tech Future, Warm Healing, Magazine Editorial, Nature Eco, Sweet Girly, Premium Knowledge |
| **WeChat official spec allowlist** | Tracks *Editor Plugin Development Spec* (2026-08): `position`/`filter`/`id`/event attributes are stripped server-side; our templates avoid them all |
| **Zero-dependency validator** | `skill/scripts/validate.py` — clear all FAILs before pasting, review each WARN |
| **Adaptive canvas** | 677px design width, `max-width:100%` containers, works on phone and PC |

### Preview

![Mobile rendering: 政务简报 (government brief) style](skill/assets/preview-mobile.png)

### Two ways to use

1. **Agent Skill (recommended)**: LLM writes HTML per `skill/references/` rules and components, then validates with `skill/scripts/validate.py`. Best for per-article customization, mixed styles, tables/cards.
2. **Python renderer**: Batch-applies Markdown to 11 preset templates via CLI. Best for fixed-style, standard Markdown content. Parsing is limited (no tables, strikethrough, indented code blocks); validate output too.

Both share the color palette in `styles/style_configs.py`.

### Installation

| Platform | How to import |
|---|---|
| **Agent Skill (DSH / Claude Code etc.)** | `cp -r wechat-layout/skill ~/.dsh/skills/wechat-layout`, then say "format this for WeChat" or invoke `/wechat-layout` |
| **Coze** | Create a Plugin, paste `skill/SKILL.md` + `skill/references/*.md` into the Prompt |
| **GPTs** | Paste `skill/SKILL.md` into Instructions, upload references as knowledge files |
| **Dify** | Create a Tool, use `skill/SKILL.md` as the Prompt template |
| **Python renderer only** | `git clone ... && cd wechat-layout && python scripts/format_article.py --list` |

### Style quick reference

| Style | Best for |
|---|---|
| 政务简报 | Government briefs, work dynamics, notice interpretation |
| Minimalist Business | Corporate, workplace, industry analysis |
| Fresh Literary | Lifestyle, reading, slow living |
| Vibrant Creative | Youth brands, event promotion, entertainment |
| Premium Luxury | Luxury brands, premium content |
| Vintage Elegant | Culture, history, nostalgia |
| Tech Future | Tech, AI, internet (dark theme) |
| Warm Healing | Emotional, psychology, wellness |
| Magazine Editorial | Fashion, beauty, high-contrast layout |
| Nature Eco | Environmental, outdoor, health |
| Sweet Girly | Beauty, fashion, girly content |
| Premium Knowledge | Knowledge payment, person profiles, deep content |

### Tech specs (condensed)

- Inline `style` only, no `class`/`id` dependency, no `position`/`filter`
- External image URLs are stripped by WeChat: re-insert images inside the editor after pasting
- Normal `<a>` links are not clickable inside WeChat: use footnote text or "Read Original"
- Full allowlist/blocklist: `skill/references/wechat-rules.md`

### License

[MIT License](LICENSE)
