# 组件库

所有片段只含微信白名单标签与内联样式。`大写单词` 是占位符，用 `styles.md` 里对应风格的色值替换（校验器会拦残留的占位符）：

| 占位符 | 含义 | 示例（极简商务） |
|---|---|---|
| `PRIMARY` | 主色 | `#1a1a2e` |
| `SECONDARY` | 副色/强调 | `#e94560` |
| `TEXT` | 正文色 | `#333333` |
| `MUTED` | 辅助文字 | `#888888` |
| `QBG` | 引用/卡片底色 | `#f5f7fa` |
| `BORDER` | 边框色 | `#d0d8e4` |

## §0 文件骨架与正文

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>文章标题</title>
</head>
<body style="margin:0;padding:24px 16px;background:#ffffff;">
<section style="max-width:677px;margin:0 auto;">

<!-- 正文块放这里 -->

</section>
</body>
</html>
```

正文段落——**每个 `<p>` 都完整写**，不靠继承：

```html
<p style="font-size:15px;color:TEXT;line-height:2.0;margin:0 0 20px 0;letter-spacing:0.3px;text-indent:0;text-align:justify;">正文内容</p>
```

首行缩进版（高端知识/政务简报）：`text-indent:2em`。

## §1 标题

居中大标题：
```html
<h1 style="font-size:24px;font-weight:bold;color:PRIMARY;text-align:center;letter-spacing:2px;margin:30px 0 10px 0;line-height:1.5;">文章标题</h1>
<p style="font-size:13px;color:MUTED;text-align:center;letter-spacing:1px;margin:0 0 30px 0;">副标题 · 一句话说明</p>
```

左竖线小节标题（最通用）：
```html
<h2 style="font-size:18px;font-weight:bold;color:PRIMARY;margin:36px 0 16px 0;padding-left:14px;border-left:4px solid PRIMARY;line-height:1.4;">小节标题</h2>
```

装饰线居中标题（高端知识/复古/文艺）：
```html
<p style="text-align:center;margin:30px 0 8px 0;"><span style="color:PRIMARY;font-size:13px;letter-spacing:6px;">◆ ── ◆ ── ◆</span></p>
<h2 style="font-size:18px;font-weight:bold;color:PRIMARY;text-align:center;letter-spacing:3px;margin:0 0 10px 0;">小节标题</h2>
<p style="text-align:center;margin:0 0 24px 0;"><span style="color:PRIMARY;font-size:13px;letter-spacing:6px;">◆ ── ◆ ── ◆</span></p>
```

底色小节标题（活力创意）：
```html
<h2 style="font-size:18px;font-weight:bold;color:PRIMARY;margin:30px 0 16px 0;padding:8px 16px;background:QBG;border-left:4px solid PRIMARY;border-radius:0 8px 8px 0;line-height:1.4;">小节标题</h2>
```

三级标题：
```html
<h3 style="font-size:16px;font-weight:bold;color:TEXT;margin:26px 0 12px 0;line-height:1.4;">三级标题</h3>
```

## §2 引用块 / 金句

左竖线引用（通用）：
```html
<blockquote style="margin:24px 0;padding:16px 20px;background:QBG;border-left:3px solid PRIMARY;">
<p style="font-size:14px;color:MUTED;line-height:1.8;margin:0;">引用内容，用于强调重要观点。</p>
</blockquote>
```

居中金句（文艺/治愈/高端知识）：
```html
<blockquote style="margin:28px 0;padding:20px 24px;background:QBG;border-radius:8px;border:1px solid BORDER;">
<p style="font-size:15px;color:TEXT;line-height:1.9;margin:0;text-align:center;font-style:italic;">「引用内容，可以用来强调重要观点或名人名言。」</p>
</blockquote>
```

## §3 列表

圆点列表：
```html
<ul style="margin:20px 0;padding-left:0;list-style-type:none;">
<li style="font-size:15px;color:TEXT;line-height:1.9;margin:0 0 10px 0;"><span style="color:MUTED;">· </span>列表项一</li>
<li style="font-size:15px;color:TEXT;line-height:1.9;margin:0 0 10px 0;"><span style="color:MUTED;">· </span>列表项二</li>
</ul>
```

符号列表（换符号即可：`◆ ❀ ♡ ▸ ■ —`）：
```html
<ul style="margin:20px 0;padding-left:0;list-style-type:none;">
<li style="font-size:15px;color:TEXT;line-height:1.9;margin:0 0 10px 0;"><span style="display:inline-block;width:18px;color:PRIMARY;">◆</span>列表项一</li>
</ul>
```

序号圆标列表：
```html
<ol style="margin:20px 0;padding-left:0;list-style-type:none;">
<li style="font-size:15px;color:TEXT;line-height:1.8;margin:0 0 14px 0;">
<span style="display:inline-block;width:22px;height:22px;background:PRIMARY;color:#ffffff;text-align:center;line-height:22px;font-size:12px;margin-right:10px;border-radius:50%;font-weight:bold;">1</span>有序项一</li>
<li style="font-size:15px;color:TEXT;line-height:1.8;margin:0 0 14px 0;">
<span style="display:inline-block;width:22px;height:22px;background:PRIMARY;color:#ffffff;text-align:center;line-height:22px;font-size:12px;margin-right:10px;border-radius:50%;font-weight:bold;">2</span>有序项二</li>
</ol>
```

卡片式列表（活力创意）：
```html
<ul style="margin:20px 0;padding-left:0;list-style-type:none;">
<li style="font-size:15px;color:TEXT;line-height:1.9;margin:0 0 12px 0;padding:12px 16px;background:#ffffff;border:1px solid BORDER;border-radius:8px;">🔸 列表项一</li>
</ul>
```

中文序号（政务简报）：直接写进正文段落「一、……」「二、……」，不用 `<ol>`。

## §4 卡片

信息/提示卡片：
```html
<section style="margin:24px 0;padding:16px 20px;background:QBG;border-radius:8px;">
<p style="font-size:14px;color:TEXT;line-height:1.8;margin:0;"><strong style="color:PRIMARY;">提示：</strong>这是一条信息提示卡片，可用于重要信息展示。</p>
</section>
```

人物卡片（高端知识）——`src` 填用户给的本地图片路径，没有就留空串并在交付时提醒补图：
```html
<section style="margin:24px 0;padding:24px;background:#ffffff;border:1px solid PRIMARY;border-radius:8px;text-align:center;">
<p style="margin:0 0 14px 0;"><img src="" alt="人物姓名" style="width:80px;height:80px;border-radius:50%;border:3px solid PRIMARY;" /></p>
<p style="font-size:16px;font-weight:bold;color:TEXT;margin:0 0 6px 0;">人物姓名</p>
<p style="font-size:12px;color:MUTED;margin:0 0 10px 0;">身份标签 · 职业描述</p>
<p style="font-size:13px;color:TEXT;line-height:1.8;margin:0;">人物简介描述。</p>
</section>
```

数据卡（三栏，用 table 而非 flex）：
```html
<table style="width:100%;border-collapse:collapse;margin:24px 0;">
<tr>
<td style="width:33.33%;text-align:center;vertical-align:top;padding:16px 4px;background:QBG;border-radius:8px 0 0 8px;">
<p style="font-size:24px;font-weight:bold;color:PRIMARY;margin:0 0 4px 0;">128</p>
<p style="font-size:12px;color:MUTED;margin:0;">项目数</p>
</td>
<td style="width:33.33%;text-align:center;vertical-align:top;padding:16px 4px;background:QBG;">
<p style="font-size:24px;font-weight:bold;color:PRIMARY;margin:0 0 4px 0;">96.5%</p>
<p style="font-size:12px;color:MUTED;margin:0;">执行率</p>
</td>
<td style="width:33.33%;text-align:center;vertical-align:top;padding:16px 4px;background:QBG;border-radius:0 8px 8px 0;">
<p style="font-size:24px;font-weight:bold;color:PRIMARY;margin:0 0 4px 0;">42亿</p>
<p style="font-size:12px;color:MUTED;margin:0;">总投资</p>
</td>
</tr>
</table>
```

时间轴（极简商务）：
```html
<section style="margin:24px 0;border-left:2px solid PRIMARY;padding-left:18px;">
<p style="font-size:14px;font-weight:bold;color:PRIMARY;margin:0 0 4px 0;">2026年3月</p>
<p style="font-size:15px;color:TEXT;line-height:1.8;margin:0 0 18px 0;">事件描述一。</p>
<p style="font-size:14px;font-weight:bold;color:PRIMARY;margin:0 0 4px 0;">2026年9月</p>
<p style="font-size:15px;color:TEXT;line-height:1.8;margin:0 0 18px 0;">事件描述二。</p>
</section>
```

关键词高亮（行内）：
```html
<span style="background:#fff3cd;padding:2px 6px;border-radius:4px;color:#c4a35a;font-weight:bold;">高亮词</span>
```

## §5 分割线

```html
<!-- 细实线 -->
<p style="text-align:center;margin:32px 0;border-top:1px solid BORDER;"><span style="font-size:0;line-height:0;">&#8203;</span></p>

<!-- 虚线（商务） -->
<p style="text-align:center;margin:32px 0;border-top:1px dashed BORDER;"><span style="font-size:0;line-height:0;">&#8203;</span></p>

<!-- 三圆点 -->
<p style="text-align:center;margin:36px 0;"><span style="display:inline-block;width:8px;height:8px;background:MUTED;border-radius:50%;"></span><span style="display:inline-block;width:8px;height:8px;background:MUTED;border-radius:50%;margin:0 8px;"></span><span style="display:inline-block;width:8px;height:8px;background:MUTED;border-radius:50%;"></span></p>

<!-- 符号型：换字符即换风格 -->
<p style="text-align:center;margin:36px 0;"><span style="display:inline-block;color:PRIMARY;font-size:14px;letter-spacing:6px;">◆ ── ◆ ── ◆</span></p>
```
`font-size:0` 只能用在**不含文字**的容器上（这里只有零宽空格），有文字的容器不要用。

## §6 表格

```html
<table style="width:100%;border-collapse:collapse;font-size:14px;color:TEXT;margin:24px 0;">
<thead>
<tr>
<th style="border:1px solid BORDER;padding:10px;background:QBG;text-align:left;font-weight:bold;color:PRIMARY;">列一</th>
<th style="border:1px solid BORDER;padding:10px;background:QBG;text-align:left;font-weight:bold;color:PRIMARY;">列二</th>
</tr>
</thead>
<tbody>
<tr>
<td style="border:1px solid BORDER;padding:10px;vertical-align:top;">内容</td>
<td style="border:1px solid BORDER;padding:10px;vertical-align:top;">内容</td>
</tr>
</tbody>
</table>
```
不写固定列宽；超过 4 列在手机上会挤，改成列表或拆表。

## §7 代码块

不用 `<pre>`（手机横向截断）。用 `<section>` + 每行一个 `<p>`，`<` `>` `&` 转义成 `&lt;` `&gt;` `&amp;`：

```html
<section style="margin:24px 0;padding:14px 16px;background:#f6f8fa;border-radius:6px;font-family:Menlo,Consolas,monospace;">
<p style="font-size:13px;color:#333333;line-height:1.7;margin:0;white-space:pre-wrap;word-break:break-all;">def hello():</p>
<p style="font-size:13px;color:#333333;line-height:1.7;margin:0;white-space:pre-wrap;word-break:break-all;">    print(&quot;hi&quot;)</p>
</section>
```

行内代码：`<code style="font-family:Menlo,Consolas,monospace;font-size:13px;background:#f6f8fa;padding:2px 5px;border-radius:3px;color:#c7254e;">code</code>`

## §8 页脚 / 引导关注

```html
<section style="margin:40px 0 0 0;padding:24px 16px;background:QBG;border-radius:8px;text-align:center;">
<p style="font-size:13px;color:MUTED;letter-spacing:2px;margin:0 0 8px 0;line-height:1.6;">END · 感谢阅读</p>
<p style="font-size:12px;color:MUTED;margin:0;line-height:1.6;">点击下方「关注」，获取更多内容</p>
</section>
```
微信里不能放可点击的关注按钮，只能用文字引导。
