<h1 align="center">wechat-layout</h1>

<p align="center"><strong>微信公众号图文排版 · AI Agent Skill</strong></p>

<p align="center">把 Markdown 或文稿变成一份 HTML —— 在浏览器里打开、全选、复制，粘进公众号编辑器，样式原样保留。</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-1a1a2e.svg" alt="MIT"></a>
  <img src="https://img.shields.io/badge/styles-11-b8272d.svg" alt="11 styles">
  <img src="https://img.shields.io/badge/dependencies-0-2e7d32.svg" alt="zero deps">
  <a href="https://greatbeing.github.io/wechat-layout/"><img src="https://img.shields.io/badge/在线预览-greatbeing.github.io-c4a35a.svg" alt="online preview"></a>
</p>

<p align="center">
  <a href="https://greatbeing.github.io/wechat-layout/">在线预览</a> ·
  <a href="#11-套风格">11 套风格</a> ·
  <a href="#快速开始">快速开始</a> ·
  <a href="#为什么这些样式能活下来">技术规则</a> ·
  <a href="#english">English</a>
</p>

---

## 11 套风格

每张图都是真实 HTML 渲染结果，不是设计稿。

<table>
<tr>
<td align="center" width="33%"><img src="docs/previews/01-business-minimal.png" width="240"><br><b>极简商务</b><br><sub>企业号 · 职场 · 行业分析</sub></td>
<td align="center" width="33%"><img src="docs/previews/02-fresh-literary.png" width="240"><br><b>清新文艺</b><br><sub>生活方式 · 读书 · 慢节奏</sub></td>
<td align="center" width="33%"><img src="docs/previews/03-vibrant-creative.png" width="240"><br><b>活力创意</b><br><sub>年轻品牌 · 活动推广</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/previews/04-premium-luxury.png" width="240"><br><b>高端质感</b><br><sub>奢侈品 · 精品内容</sub></td>
<td align="center"><img src="docs/previews/05-vintage-elegant.png" width="240"><br><b>复古优雅</b><br><sub>文化历史 · 怀旧主题</sub></td>
<td align="center"><img src="docs/previews/06-tech-future.png" width="240"><br><b>科技未来</b><br><sub>科技 · AI · 互联网</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/previews/07-warm-healing.png" width="240"><br><b>温柔治愈</b><br><sub>情感心理 · 生活感悟</sub></td>
<td align="center"><img src="docs/previews/08-magazine-editorial.png" width="240"><br><b>杂志编辑</b><br><sub>时尚美妆 · 高对比</sub></td>
<td align="center"><img src="docs/previews/09-nature-eco.png" width="240"><br><b>自然生态</b><br><sub>环保户外 · 健康生活</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/previews/10-sweet-girly.png" width="240"><br><b>甜美少女</b><br><sub>美妆穿搭 · 少女心</sub></td>
<td align="center"><img src="docs/previews/11-premium-knowledge.png" width="240"><br><b>高端知识</b><br><sub>知识付费 · 人物图谱</sub></td>
<td align="center"><br><br><b>自定义风格</b><br><sub>改 <code>styles/style_configs.py</code><br>加一套色板即可</sub></td>
</tr>
</table>

现成片段（标题 / 引用 / 列表 / 卡片 / 分割线 / 表格 / 代码块 / 页脚）在 `skill/references/components.md`，完整色板参数在 `skill/references/styles.md`。

---

## 快速开始

### 1. 装成 Agent Skill（推荐）

```bash
git clone https://github.com/Greatbeing/wechat-layout.git
cp -r wechat-layout/skill ~/.dsh/skills/wechat-layout   # 或 ~/.claude/skills/
```

对 Agent 说：

> 把这篇排成公众号格式

或直接 `/wechat-layout`。Agent 会按内容选风格、写 HTML、跑校验器，然后告诉你怎么粘贴。

### 2. 粘进公众号

浏览器打开生成的 `.html` → `Ctrl + A` 全选 → `Ctrl + C` → 公众号编辑器 `Ctrl + V`。

> **图片**：编辑器只认自己的图床。粘贴后在编辑器里重新插入一次图片即可，位置和圆角都会保留。
> **链接**：正文里的站外 `<a>` 在微信内无法点击，校验器会提示改成脚注文本或「阅读原文」。

---

## 为什么不是又一个排版工具

微信公众号编辑器对 HTML 做四道清洗，每道都会删东西：

| 关卡 | 时机 | 会删什么 |
|:---:|---|---|
| ① | 粘贴进编辑器 | 改写标签结构、删部分属性 |
| ② | 保存（含预览） | 按固定规则过滤 CSS：`position`、`filter`、`<style>`、外链图片全删 |
| ③ | 读者打开页面 | 清 `class`，深色模式改写颜色 |
| ④ | 手机渲染 | iOS / Android / HarmonyOS 支持度不一 |

市面上的排版器大多按第 ① 关写规则，第 ② 关一过就散架。**本项目的规则按最严的一关写**，来源是微信官方《公众平台编辑器插件开发规范》（2026-08-26 修订）。

两种用法：

- **Agent Skill** —— LLM 直接按规则和组件写 HTML，写完跑校验器。适合单篇定制、风格混搭、表格/卡片/时间轴等复杂结构。
- **Python 渲染器** —— 批量把 Markdown 套进预设模板，CLI 一行出结果。适合风格固定、内容是标准 Markdown 的场景。

两者共用同一份色板与同一套兼容规则。

---

## 零依赖校验器

写完的 HTML 跑一遍，**FAIL 清零**才去粘贴：

```bash
python skill/scripts/validate.py my-article.html
```

```
== my-article.html
   FAIL F04 ×1   行 12
        禁止 position（服务器整条删除，top/left/z-index 随之失效）
        例: position: absolute
   WARN W05 ×2   行 30
        图片 src 非微信图床（粘贴后需在编辑器内重新插入）
汇总：FAIL=1 WARN=2
```

14 条 FAIL + 11 条 WARN 规则，退出码 `0/1/2` 可直接接 CI。规则清单：`python skill/scripts/validate.py --rules`。

---

## 为什么这些样式能活下来

| 常见误解 | 实际情况 |
|---|---|
| "微信不支持 flex/grid" | 服务器端**已保留**。本项目默认不用，是为了兼容老版本机型，不是因为会被删。 |
| "`transform` 会被过滤" | 保留，但别拿它承载关键排版。 |
| "间距随便写" | `calc(100% - 10px)` 带空格的 `-` 会被**整条删除**；写成 `calc(100%-10px)` 才活着。 |
| "`url()` 引背景图就行" | 只认四个域名（`mmbiz.qpic.cn` / `mmecoa.qpic.cn` / `wx.qlogo.cn` / `res.wx.qq.com`），其他**整个元素被删**。 |

完整白名单与社区实测结论见 `skill/references/wechat-rules.md`。

---

## 两种用法进阶

### 只装渲染器

```python
from scripts.format_article import format_article, list_styles

html = format_article(markdown_text, "清新文艺")
list_styles()
```

```bash
python scripts/format_article.py --list
python scripts/format_article.py --input article.md --output article.html --style 高端知识
```

> 渲染器的 Markdown 解析有限：不支持表格、删除线、缩进代码块。需要这些时用 Skill 方式，让 LLM 直接写 HTML。

### 提取别人的排版风格

```bash
python scripts/extract_style.py --url "https://mp.weixin.qq.com/s/xxxxx" --save
```

### 其他平台（导入 Prompt）

| 平台 | 导入方式 |
|------|---------|
| **Coze** | 创建 Plugin，把 `skill/SKILL.md` + `skill/references/*.md` 填入 Prompt |
| **GPTs** | `skill/SKILL.md` 粘贴到 Instructions，references 作为知识文件上传 |
| **Dify** | 创建工具，`skill/SKILL.md` 作为 Prompt 模板 |

---

## 项目结构

```
wechat-layout/
├── skill/                    # Agent Skill（可整目录安装）
│   ├── SKILL.md              # 入口：流程 + 风格速选 + 硬规则
│   ├── references/
│   │   ├── wechat-rules.md   # 微信白名单/黑名单（权威依据）
│   │   ├── styles.md         # 11 套风格色板与字号
│   │   ├── components.md     # 8 类组件现成片段
│   │   └── validate.md       # 校验器用法 + 每条规则怎么修
│   ├── scripts/validate.py   # 零依赖校验器
│   └── assets/sample.html    # 可直接粘贴的样例
├── docs/previews/            # 风格预览（生成器 + PNG）
├── scripts/                  # Python 渲染器（Markdown → HTML）
├── styles/style_configs.py   # 色板（渲染器与 skill 共用）
├── examples/                 # 组件库
├── index.html                # 在线预览页
└── templates/                # HTML 模板
```

---

## 许可证

[MIT License](LICENSE)

---

## English

**Turn Markdown or drafts into HTML you can paste straight into the WeChat Official Account editor.** Open the file in a browser, select all, copy, paste — styles survive.

The WeChat editor runs four sanitizers (paste, save, reader's page, phone). Most layout tools target the first one and break at the second. **This project writes its rules against the strictest one**, based on WeChat's official *Editor Plugin Development Specification* (rev. 2026-08-26).

### 11 styles

Every image below is a real HTML render, not a mockup.

| | | |
|:---:|:---:|:---:|
| <img src="docs/previews/01-business-minimal.png" width="240"><br>**Business Minimal** | <img src="docs/previews/02-fresh-literary.png" width="240"><br>**Fresh Literary** | <img src="docs/previews/03-vibrant-creative.png" width="240"><br>**Vibrant Creative** |
| <img src="docs/previews/04-premium-luxury.png" width="240"><br>**Premium Luxury** | <img src="docs/previews/05-vintage-elegant.png" width="240"><br>**Vintage Elegant** | <img src="docs/previews/06-tech-future.png" width="240"><br>**Tech Future** |
| <img src="docs/previews/07-warm-healing.png" width="240"><br>**Warm Healing** | <img src="docs/previews/08-magazine-editorial.png" width="240"><br>**Magazine Editorial** | <img src="docs/previews/09-nature-eco.png" width="240"><br>**Nature Eco** |
| <img src="docs/previews/10-sweet-girly.png" width="240"><br>**Sweet Girly** | <img src="docs/previews/11-premium-knowledge.png" width="240"><br>**Premium Knowledge** | Custom styles: edit `styles/style_configs.py` |

### Quick start

**1. Install as an Agent Skill (recommended)**

```bash
git clone https://github.com/Greatbeing/wechat-layout.git
cp -r wechat-layout/skill ~/.dsh/skills/wechat-layout   # or ~/.claude/skills/
```

Then tell your agent:

> Format this for WeChat

or invoke `/wechat-layout`. It picks a style, writes the HTML, runs the validator, and reports how to paste.

**2. Paste into the WeChat editor**

Open the generated `.html` in a browser → `Ctrl/Cmd + A` → `Ctrl/Cmd + C` → paste in the editor.

> **Images**: the editor only accepts its own image host. Re-insert images inside the editor after pasting — position and rounded corners are preserved.
> **Links**: external `<a>` tags are not clickable in WeChat. The validator flags them for footnote text or "Read Original".

### Zero-dependency validator

```bash
python skill/scripts/validate.py my-article.html
```

14 FAIL rules (things WeChat strips) and 11 WARN rules (traps worth knowing), exit codes `0/1/2` for CI. List rules with `--rules`.

### What people get wrong

| Myth | Reality |
|---|---|
| "WeChat doesn't support flex/grid" | It does now — the server keeps them. We avoid them for older handset support, not because they're stripped. |
| "`transform` is filtered" | Preserved, but keep layout-critical structure off it. |
| "Spacing is a matter of taste" | `calc(100% - 10px)` — a spaced `-` — has the whole declaration deleted. `calc(100%-10px)` survives. |
| "`url()` works for background images" | Only four hosts are accepted; anything else drops the entire element. |

Full allowlist in `skill/references/wechat-rules.md`.

### Python renderer

```python
from scripts.format_article import format_article, list_styles

html = format_article(markdown_text, "清新文艺")
list_styles()
```

```bash
python scripts/format_article.py --list
python scripts/format_article.py --input article.md --output article.html --style 高端知识
```

> The renderer's Markdown parser is limited: no tables, strikethrough, or indented code blocks. Use the Skill path when you need those.

### Extract a style from an existing article

```bash
python scripts/extract_style.py --url "https://mp.weixin.qq.com/s/xxxxx" --save
```

### Project layout

```
skill/          installable Agent Skill (SKILL.md + references/ + scripts/)
docs/previews/  style gallery (generator + rendered PNGs)
scripts/        Python renderer
styles/         shared palette
examples/       component library
index.html      online preview
templates/      HTML templates
```

### License

[MIT License](LICENSE)
