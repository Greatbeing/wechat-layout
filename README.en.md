<p align="right"><a href="README.md">Home</a> · <a href="README.zh-CN.md">简体中文</a> · <b>English</b></p>

<h1 align="center">wechat-layout</h1>

<p align="center"><strong>WeChat Official Account layout — an AI Agent Skill</strong></p>

<p align="center">Turn Markdown or drafts into HTML you can paste straight into the WeChat editor. Open in a browser, select all, copy, paste — styles survive.</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-1a1a2e.svg" alt="MIT"></a>
  <img src="https://img.shields.io/badge/styles-11-b8272d.svg" alt="11 styles">
  <img src="https://img.shields.io/badge/dependencies-0-2e7d32.svg" alt="zero deps">
  <a href="https://greatbeing.github.io/wechat-layout/"><img src="https://img.shields.io/badge/Live_preview-greatbeing.github.io-c4a35a.svg" alt="live preview"></a>
</p>

---

## 11 styles

<table>
<tr>
<td align="center" width="33%"><h3>💼</h3><b>Business Minimal</b><br><sub>Corporate · Workplace · Analysis</sub></td>
<td align="center" width="33%"><h3>🌿</h3><b>Fresh Literary</b><br><sub>Lifestyle · Reading · Slow living</sub></td>
<td align="center" width="33%"><h3>🚀</h3><b>Vibrant Creative</b><br><sub>Youth brands · Event promotion</sub></td>
</tr>
<tr>
<td align="center"><h3>👑</h3><b>Premium Luxury</b><br><sub>Luxury brands · Premium content</sub></td>
<td align="center"><h3>📜</h3><b>Vintage Elegant</b><br><sub>Culture · History · Nostalgia</sub></td>
<td align="center"><h3>🔮</h3><b>Tech Future</b><br><sub>Tech · AI · Internet</sub></td>
</tr>
<tr>
<td align="center"><h3>🌸</h3><b>Warm Healing</b><br><sub>Emotional · Psychology · Wellness</sub></td>
<td align="center"><h3>📰</h3><b>Magazine Editorial</b><br><sub>Fashion · Beauty · High contrast</sub></td>
<td align="center"><h3>🌍</h3><b>Nature Eco</b><br><sub>Environmental · Outdoor · Health</sub></td>
</tr>
<tr>
<td align="center"><h3>🎀</h3><b>Sweet Girly</b><br><sub>Beauty · Fashion · Girly</sub></td>
<td align="center"><h3>📚</h3><b>Premium Knowledge</b><br><sub>Knowledge payment · Person profiles</sub></td>
<td align="center"><h3>➕</h3><b>Custom</b><br><sub>Edit <code>styles/style_configs.py</code></sub></td>
</tr>
</table>

Want to see them rendered? The [online preview](https://greatbeing.github.io/wechat-layout/) shows every style with its full component set.

Component snippets (headings / quotes / lists / cards / dividers / tables / code blocks / footers) live in `skill/references/components.md`; full palettes and type scales in `skill/references/styles.md`.

---

## Quick start

### 1. Install as an Agent Skill (recommended)

```bash
git clone https://github.com/Greatbeing/wechat-layout.git
cp -r wechat-layout/skill ~/.dsh/skills/wechat-layout   # or ~/.claude/skills/
```

Then tell your agent:

> Format this for WeChat

or invoke `/wechat-layout`. It picks a style, writes the HTML, runs the validator, and reports how to paste.

### 2. Paste into the WeChat editor

Open the generated `.html` in a browser → `Ctrl/Cmd + A` → `Ctrl/Cmd + C` → paste in the editor.

> **Images**: the editor only accepts its own image host. Re-insert images inside the editor after pasting — position and rounded corners are preserved.
> **Links**: external `<a>` tags are not clickable in WeChat. The validator flags them for footnote text or "Read Original".

---

## Why this isn't just another layout tool

The WeChat editor runs four sanitizers over your HTML, each of which deletes things:

| Stage | When | What gets removed |
|:---:|---|---|
| ① | Pasting into the editor | Rewrites tag structure, drops some attributes |
| ② | Saving (including preview) | Filters CSS by fixed rules: `position`, `filter`, `<style>`, external images all go |
| ③ | Reader opens the page | Strips `class`, rewrites colors in dark mode |
| ④ | Phone rendering | iOS / Android / HarmonyOS differ |

Most layout tools write rules for stage ① and fall apart at stage ②. **This project writes its rules against the strictest stage**, based on WeChat's official *Editor Plugin Development Specification* (rev. 2026-08-26).

Two ways to use it:

- **Agent Skill** — the LLM writes the HTML directly from the rules and components in `skill/`. Best for per-article customization, mixed styles, and complex structures (tables, cards, timelines).
- **Python renderer** — batch-apply Markdown to a preset template from the CLI. Best for fixed styles and plain-Markdown content.

Both share one palette and one compatibility ruleset.

---

## Zero-dependency validator

Run it on every output, clear all **FAILs** before pasting:

```bash
python skill/scripts/validate.py my-article.html
```

```
== my-article.html
   FAIL F04 ×1   line 12
        position is banned (the server deletes it; top/left/z-index go with it)
        e.g. position: absolute
   WARN W05 ×2   line 30
        image src is not a WeChat host (re-insert it inside the editor)
summary: FAIL=1 WARN=2
```

14 FAIL rules and 11 WARN rules, exit codes `0/1/2` for CI. List rules with `--rules`.

---

## What people get wrong

| Myth | Reality |
|---|---|
| "WeChat doesn't support flex/grid" | It does now — the server keeps them. We avoid them for older handset support, not because they're stripped. |
| "`transform` is filtered" | Preserved, but keep layout-critical structure off it. |
| "Spacing is a matter of taste" | `calc(100% - 10px)` — a spaced `-` — has the whole declaration deleted. `calc(100%-10px)` survives. |
| "`url()` works for background images" | Only four hosts are accepted; anything else drops the entire element. |

Full allowlist in `skill/references/wechat-rules.md`.

---

## Going further

### Python renderer only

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

### Other platforms (prompt import)

| Platform | How to import |
|------|---------|
| **Coze** | Create a Plugin, paste `skill/SKILL.md` + `skill/references/*.md` into the Prompt |
| **GPTs** | Paste `skill/SKILL.md` into Instructions, upload references as knowledge files |
| **Dify** | Create a Tool, use `skill/SKILL.md` as the Prompt template |

---

## Project layout

```
wechat-layout/
├── skill/                    # installable Agent Skill
│   ├── SKILL.md              # entry: workflow + style picker + hard rules
│   ├── references/
│   │   ├── wechat-rules.md   # allowlist / blocklist (authoritative)
│   │   ├── styles.md         # 11 palettes and type scales
│   │   ├── components.md     # 8 component snippets
│   │   └── validate.md       # validator usage + how to fix each rule
│   ├── scripts/validate.py   # zero-dependency validator
│   └── assets/sample.html    # paste-ready sample
├── scripts/                  # Python renderer (Markdown → HTML)
├── styles/style_configs.py   # shared palette
├── examples/                 # component library
├── index.html                # online preview
└── templates/                # HTML templates
```

---

## License

[MIT License](LICENSE)
