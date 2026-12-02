# 风格库（12 套）

每套给：定位、色板（primary / secondary / text / muted / bg-quote / border）、字号、分割线写法。**前 11 套蒸馏自 wechat-layout，第 12 套「政务简报」为本 skill 新增**（适配体制内公文/工作动态，用户工作场景高频）。

所有颜色都是深色模式下安全的：正文不用纯黑。

## 速查表

| # | 风格 | primary | secondary | 正文色 | 引用底 | 适用 |
|---|---|---|---|---|---|---|
| 1 | 极简商务 | `#1a1a2e` | `#e94560` | `#333333` | `#f5f7fa` | 企业号、职场、行业分析 |
| 2 | 清新文艺 | `#2e7d32` | `#81c784` | `#4a4a4a` | `#f1f8e9` | 生活、读书、慢节奏 |
| 3 | 活力创意 | `#ff6b6b` | `#feca57` | `#333333` | `#fff9e6` | 年轻品牌、活动、娱乐 |
| 4 | 高端质感 | `#2c3e50` | `#d4af37` | `#2c2c2c` | `#fafafa` | 奢侈品、精品 |
| 5 | 复古优雅 | `#5d3a1a` | `#d2691e` | `#5d3a1a` | `#fdf5e6` | 文化、历史、怀旧 |
| 6 | 科技未来 | `#00d4ff` | `#7c4dff` | `#e0e0e0`* | `#1a1a2e`* | 科技、AI、互联网 |
| 7 | 温柔治愈 | `#e17055` | `#fdcb6e` | `#5a5a5a` | `#fff5f0` | 情感、心理、治愈 |
| 8 | 杂志编辑 | `#1a1a1a` | `#ffffff` | `#1a1a1a` | `#f8f8f8` | 时尚、潮流、高对比 |
| 9 | 自然生态 | `#134e5e` | `#8bc34a` | `#3d3d3d` | `#e8f5e9` | 环保、户外、健康 |
| 10 | 甜美少女 | `#ff9a9e` | `#fecfef` | `#666666` | `#fff0f5` | 美妆、穿搭、少女 |
| 11 | 高端知识 | `#c4a35a` | `#f5f5f0` | `#3d3d3d` | `#f5f5f0` | 知识付费、人物、深度 |
| 12 | 政务简报 | `#b8272d` | `#c9a063` | `#333333` | `#f7f4ee` | 政务、机构、工作动态 |

\*科技未来是深色主题：需要整篇 `<section style="background:#0f0c29;padding:30px 20px;">` 包裹，正文浅色。深色主题在微信深色模式下表现良好，但浅色模式下整篇深底，阅读负担大——建议只用于封面/引言区块，正文回浅色。

## 字号（全风格通用基准）

| 元素 | 字号 | 字重 | 行高 |
|---|---|---|---|
| 正文 `<p>` | 15px | 400 | 1.9–2.0 |
| h1 | 22–26px（风格表 h1_size） | bold 或 normal | 1.4–1.5 |
| h2 | 18px | bold | 1.4 |
| h3 | 16px | 600 | 1.4 |
| 引用 | 14–15px | 400/italic | 1.8 |
| 图注/脚注 | 12–13px | 400 | 1.6 |
| 序号圆内数字 | 12–14px | bold | 等于圆高 |

段落间距 `margin:0 0 20px 0`（通用），清新文艺/温柔治愈 24px，杂志编辑 16px。`letter-spacing` 0.3–0.5px（复古 0.8，高端知识 0.5 且 `text-indent:2em`）。

## 各风格细节

### 1 极简商务
- h1 居中 22px bold `#1a1a2e`，`letter-spacing:2px`
- h2 18px bold，左侧 3px 竖线 `#1a1a2e`，`padding-left:16px`
- 引用：左 3px 竖线，底 `#f5f7fa`
- 强调色 `#e94560` 用于数字/关键词
- 分割线：`border-top:1px dashed #d0d8e4`（虚线）
- 列表符号 `·` 灰 `#888`

### 2 清新文艺
- h1 居中 24px **normal**（细）`#2e7d32`
- h2 居中 18px normal，两侧 `🌿`
- 引用：左 3px `#81c784`，底 `#f1f8e9`
- 列表符号 `❀` 绿
- 分割线：`❀ ❀ ❀` 居中，`#8bc34a`
- 圆角 8–12px

### 3 活力创意
- h1 居中 26px bold `#ff6b6b`，`letter-spacing:3px`
- h2 19px bold，底 `#fff5f5`，左 4px 竖线，`border-radius:0 8px 8px 0`
- 引用：左 4px `#feca57`，文字加「」
- 列表：每项一张白卡片，`border:1px solid #f0f0f0;border-radius:8px;padding:12px 16px`，符号 `🔸`
- 序号列表：圆形序号 `background:#e0e0e0;color:#666`，末项用 primary 色高亮
- 分割线：`✨ ━━━━━ ✨` 18px
- 圆角 16px

### 4 高端质感
- h1 居中 24px bold `#2c3e50`
- h2 18px bold，左 3px 竖线
- 引用：左 3px `#d4af37`，底 `#fafafa`
- 分割线：`─── ◆ ───`，线 40px×1px 金色块 + 金色 ◆
- 圆角 4px，克制

### 5 复古优雅
- h1 居中 24px bold `#5d3a1a`
- 正文 `#5d3a1a`（全文暖棕）
- 引用：左 3px `#d2691e`，底 `#fdf5e6`
- 列表符号 `◆` 棕
- 分割线：`❋ ❋ ❋` `#c4a77d`，`letter-spacing:8px`
- 圆角 2px

### 6 科技未来（深色主题）
- h1 居中 24px bold `#00d4ff`
- h2 18px bold `#00d4ff`，左 3px 竖线
- 引用：`border:1px solid #00d4ff`，底 `#1a1a2e`，文字前缀 `//`
- 列表符号 `▸` 青
- 分割线：`━━ ◆ ━━` `#00d4ff`
- h3 `#7c4dff`

### 7 温柔治愈
- h1 居中 23px **normal** `#e17055`
- h2 18px normal `#e17055`，左 3px 竖线
- 引用：`border-radius:16px`，`border:1px solid #f0e0e0`，底 `#fff5f0`，文字居中 italic 加「」
- 列表符号 `♡` 珊瑚
- 分割线：`· · ·` `#e8c4b0`，`letter-spacing:6px`
- h3 `#74b9ff`
- 圆角 16–20px

### 8 杂志编辑
- h1 **左对齐** 28px bold `#1a1a1a`
- h2 20px bold `#1a1a1a`，左 3px 黑竖线
- 引用：无底色，左 3px `#1a1a1a`，16px
- 列表符号 `—`
- 分割线：`border-top:2px solid #1a1a1a`
- 圆角 0，高对比，大留白

### 9 自然生态
- h1 居中 24px bold `#134e5e`
- h2 18px bold `#1a6b7c`，左 3px 竖线
- 引用：左 3px `#8bc34a`，底 `#e8f5e9`
- 列表符号 `❀` 绿
- 分割线：`❀ ❀ ❀` `#8bc34a`
- 圆角 12px

### 10 甜美少女
- h1 居中 24px **normal** `#ff9a9e`
- h2 居中 18px normal，两侧 `♡`
- 引用：左 3px `#ff9a9e`，底 `#fff0f5`
- 列表符号 `♡` 粉
- 分割线：`♡ ━━━ ♡ ━━━ ♡` `#ff9a9e`
- h3 `#ffc3a0`
- 圆角 24px

### 11 高端知识
- h1 居中 24px bold `#c4a35a`，`letter-spacing:4px`，底部 2px 金线 `display:inline-block`
- h2 居中 18px bold，两侧 `◆`
- 正文 `text-indent:2em`（首行缩进，传统阅读感）
- 引用：`border:1px solid #e0e0e0;border-radius:8px`，底 `#f5f5f0`，文字居中 italic 加「」
- 关键词高亮：`background:#fff3cd;padding:2px 6px;border-radius:4px;color:#c4a35a;font-weight:bold`
- 列表符号 `◆` 金，14px
- 分割线：`◆ ── ◆ ── ◆` 金，`letter-spacing:6px`
- 人物卡片：见 components.md §4

### 12 政务简报（新增）
- h1 居中 22px bold `#b8272d`，`letter-spacing:2px`
- h2 18px bold `#b8272d`，**左侧 4px 竖线** + `padding-left:14px`
- 正文 15px `#333` 行高 2.0，`text-indent:2em`（公文段落首行缩进）
- 引用：左 3px `#b8272d`，底 `#f7f4ee`
- 强调：`#b8272d` 加粗，不用彩色底块（公文忌花哨）
- 分割线：`border-top:1px solid #d9c9a8` 金色细线
- 列表符号 `■` 小号 红 或用「一、二、三」中文序号
- **忌**：emoji、圆角 >4px、渐变、阴影
- 适合：工作动态、通知解读、政策要点、机构宣传

## 正文基线模板

```html
<p style="font-size:15px;color:#333333;line-height:2.0;margin:0 0 20px 0;letter-spacing:0.3px;text-indent:0;text-align:justify;">正文内容</p>
```

每个 `<p>` 都完整写这串，不靠继承。
