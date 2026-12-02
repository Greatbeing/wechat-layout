# 微信编辑器兼容规则

来源：微信官方《公众平台编辑器插件开发规范》（更新 2026-08-26）+ 社区实测（ZER0N 2026 Q4 白名单、aierwiki/wechat_platform_skills）。规则按「最严的一道处理」写：编辑器粘贴、服务器保存、读者页面、手机渲染，四道关里任一会删就当作不可用。

## 四道关

| 关 | 时机 | 做什么 |
|---|---|---|
| 编辑器 | 粘贴/插入/重开草稿 | 改写标签、删部分属性 |
| 服务器 | 保存（预览也触发） | 按固定规则过滤 CSS/HTML/SVG |
| 页面 | 读者打开 | 清 class，深色模式改色 |
| 手机 | 显示 | iOS/Android/鸿蒙差异 |

## HTML 标签

**可用**：`section div p span h1-h6 strong b em i u s del ins sub sup ul ol li blockquote table thead tbody tr th td br hr img code pre figure figcaption svg`

**连同内容删除**：`script style link meta base title input textarea`

**拆除只留内容**：`button details iframe video audio form object marquee math`

**属性**：`id` 删、`on*` 删、`contenteditable` 删、`xlink:href` 删。`class` 保留但无 `<style>` 可匹配，等于无效。

## CSS 属性

### 稳定可用

`color background-color background-image(linear-gradient) font-size font-weight font-style font-family line-height letter-spacing text-align text-decoration text-indent margin padding border border-radius box-shadow box-sizing width height max-width min-height display(block/inline/inline-block) vertical-align opacity overflow table-layout border-collapse white-space(normal/pre-wrap)`

### 服务器会删

| 删什么 | 后果 |
|---|---|
| `position`（任何值） | `top right bottom left inset z-index` 全部失效，`z-index` 在非 flex/grid 子项上无意义 |
| `filter` | 整条删（`-webkit-filter` 保留但别依赖） |
| `--自定义属性` | 整条删 |
| `text-align: start/end` | iOS 18+ 与编辑器表现不一致 |
| `font-size:0` 或 `line-height:0` 容器内含多行文字 | 叠字；仅当容器内无文字（图片拼接）或单行时可用 |
| `<pre>` 包正文 | `white-space:pre` 不换行，手机上横向截断 |
| `calc()` 里的 `*`、带空格的 `+/-`、整数负百分比 | 整条删（`-50%`→`-50.001%` 可绕过） |

### 灰色（服务器保留，手机端不稳）

`transform animation transition float backdrop-filter -webkit-background-clip:text grid`。能用，但 **别拿它们承载关键排版**；装饰性使用时给降级（无动画时也完整可读）。

`display:flex` 服务器保留、现代微信可用。本 skill 默认不用 flex 做布局：表格 `<table>` 跨设备更稳，且老版微信和部分安卓机型仍有问题。用户明确要 flex 时可用，但别依赖 `gap`（老版本不支持，用 `margin`）。

## 单位

| 单位 | 建议 |
|---|---|
| `px` | 通用安全，首选 |
| `em` | 可用，相对字号 |
| `%` | `width/max-width:100%` 稳；`margin-top:-100%` 等场景失效 |
| `rem` | 表现不一致，用 px |
| `vw/vh` | 可用但少用，`max-width` 更稳 |

## 图片

- `url()` 和 `<img src>` **只认**四个域名：`mmbiz.qpic.cn` `mmecoa.qpic.cn` `wx.qlogo.cn` `res.wx.qq.com`。其余外链 → 删元素或替换为占位。
- 正确流程：HTML 里放 `<img>`（本地路径或占位），粘贴到编辑器后**在编辑器里重新插入图片**，编辑器会自动上传到微信图床。
- 正文图单张 ≤1MB；封面 ≤10MB。宽度 ≥677px 才清晰。
- 建议加 `data-w="<原始宽度px>"`，官方校验器用它兜底。

## 链接

正文 `<a href>` 在微信内**不可点击**（只对公众号文章/小程序白名单有效）。处理方式：
1. 改成脚注文本：`（链接：example.com，可复制到浏览器打开）`
2. 或提示用户放到「阅读原文」
3. 公众号文章互链（`mp.weixin.qq.com/s/...`）可保留 `<a>`

## 结构

- 同名标签、同样式、仅单子节点的嵌套链 ≤10 层，超出被精简。本 skill 产物嵌套深度 2–4 层，远离红线。
- `<span>` 内只放行内元素/文本，不放 `section/div/p`。
- 段落顶层用 `<section>` 或 `<p>`，官方推荐 `<section>`。

## 宽度与居中

- 容器 **不写 `width`**，写 `max-width:100%`，自适应手机宽。
- 固定 `width` 只用于小元素（头像 80px、序号圆 24px），≤677px。
- 设计宽度 677px 是微信编辑器画布宽，不是要你写死。

## 深色模式

微信深色模式会改写颜色：纯黑 `#000` → 浅色，纯白底 → 深底。正文用 `#333` 级灰而非 `#000`，避免深色模式下对比度反转刺眼。`杂志编辑` 风格用 `#1a1a1a` 代替 `#000` 就是这个原因。

## SVG（仅装饰需要时）

- `<svg>` 及子标签可用，但 `linearGradient mask clipPath filter pattern use marker` 的 `id` 会被删 → 引用失效。**别用 `<defs>` 引用**。
- 基础 `path rect circle text polygon` 内联 `fill/stroke` 可用。
- 动画 `animate` 的 `attributeName` 只认 14 个名字，触发用 `begin="click"` 或 `"touchstart; click"`，别用 `tap`。
- 本 skill 默认不用 SVG：分割线/装饰用 Unicode 字符（`◆ ── ❀ ♡`）+ `inline-block` 色块就够，零风险。

## 复制粘贴机制

微信编辑器只接受**渲染后**的富文本，不接受 HTML 源码。流程：浏览器打开 .html → Ctrl+A → Ctrl+C → 编辑器 Ctrl+V。浏览器把 computed style 内联进去，所以：
- `.html` 文件外层要有 `<!DOCTYPE html><html><body>`，`<body style="margin:0;padding:0;background:#fff">`
- 不要在产物里放 `<style>` 块给预览用——复制时无害，但产物要干净；预览用的外框样式写在 `<body>` 内联里
