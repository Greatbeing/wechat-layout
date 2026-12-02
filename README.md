<h1 align="center">wechat-layout</h1>

<p align="center">微信公众号图文排版 · AI Agent Skill<br>
WeChat Official Account layout — an AI Agent Skill</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-1a1a2e.svg" alt="MIT"></a>
  <img src="https://img.shields.io/badge/styles-11-b8272d.svg" alt="11 styles">
  <img src="https://img.shields.io/badge/dependencies-0-2e7d32.svg" alt="zero dependencies">
  <a href="https://greatbeing.github.io/wechat-layout/"><img src="https://img.shields.io/badge/preview-greatbeing.github.io-c4a35a.svg" alt="online preview"></a>
</p>

<p align="center">
  <a href="README.zh-CN.md"><img src="https://img.shields.io/badge/📖_文档-简体中文-b8272d?style=for-the-badge" alt="简体中文"></a>
  &nbsp;
  <a href="README.en.md"><img src="https://img.shields.io/badge/📖_Docs-English-1a1a2e?style=for-the-badge" alt="English"></a>
</p>

<p align="center">
  <a href="https://greatbeing.github.io/wechat-layout/">在线预览 / Live preview</a>
</p>

---

把 Markdown 或文稿变成一份 HTML：浏览器打开、全选、复制，粘进公众号编辑器，样式原样保留。规则按微信官方《公众平台编辑器插件开发规范》写，附零依赖校验器把关。

Turn Markdown or drafts into HTML you can paste straight into the WeChat editor. Rules follow WeChat's official *Editor Plugin Development Specification*, with a zero-dependency validator.

## 11 套风格 / 11 Styles

<table align="center" width="100%">
<tr>
<td align="center" width="33%"><h2>💼 极简商务</h2><sub>Business Minimal</sub></td>
<td align="center" width="33%"><h2>🌿 清新文艺</h2><sub>Fresh Literary</sub></td>
<td align="center" width="33%"><h2>🚀 活力创意</h2><sub>Vibrant Creative</sub></td>
</tr>
<tr>
<td align="center"><h2>👑 高端质感</h2><sub>Premium Luxury</sub></td>
<td align="center"><h2>📜 复古优雅</h2><sub>Vintage Elegant</sub></td>
<td align="center"><h2>🔮 科技未来</h2><sub>Tech Future</sub></td>
</tr>
<tr>
<td align="center"><h2>🌸 温柔治愈</h2><sub>Warm Healing</sub></td>
<td align="center"><h2>📰 杂志编辑</h2><sub>Magazine Editorial</sub></td>
<td align="center"><h2>🌍 自然生态</h2><sub>Nature Eco</sub></td>
</tr>
<tr>
<td align="center"><h2>🎀 甜美少女</h2><sub>Sweet Girly</sub></td>
<td align="center"><h2>📚 高端知识</h2><sub>Premium Knowledge</sub></td>
<td align="center"><h2>➕ 自定义</h2><sub>Custom</sub></td>
</tr>
</table>

## 30 秒开始 / Quick start

```bash
git clone https://github.com/Greatbeing/wechat-layout.git
cp -r wechat-layout/skill ~/.dsh/skills/wechat-layout   # 或 / or ~/.claude/skills/
```

然后对 Agent 说「把这篇排成公众号格式」，或调用 `/wechat-layout`。

Then tell your agent *"format this for WeChat"*, or invoke `/wechat-layout`.

## 目录 / Layout

```
skill/      Agent Skill（SKILL.md + references/ + scripts/validate.py）
scripts/    Python 渲染器（Markdown → HTML）
styles/     共享色板
examples/   组件库
templates/  HTML 模板
```

完整文档：**[简体中文](README.zh-CN.md)** · **[English](README.en.md)**

## 许可证 / License

[MIT License](LICENSE)
