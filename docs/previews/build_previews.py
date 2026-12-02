#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 11 套风格的 README 预览页（纯标准库）。

只产出 HTML；截图由 docs/previews/README 里的命令在浏览器里完成。
用法：python docs/previews/build_previews.py
输出：docs/previews/_build/<style>.html
"""
import os
import sys

if getattr(sys.stdout, "encoding", "") and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "_build")

# 画布尺寸：README 画廊 3 列，677 宽足够清晰；高度按内容收紧，避免大片留白
CANVAS_W, CANVAS_H = 677, 690

# 文件名用 ASCII，避免 README 路径里的中文/编码问题
SLUG = {
    "极简商务": "01-business-minimal",
    "清新文艺": "02-fresh-literary",
    "活力创意": "03-vibrant-creative",
    "高端质感": "04-premium-luxury",
    "复古优雅": "05-vintage-elegant",
    "科技未来": "06-tech-future",
    "温柔治愈": "07-warm-healing",
    "杂志编辑": "08-magazine-editorial",
    "自然生态": "09-nature-eco",
    "甜美少女": "10-sweet-girly",
    "高端知识": "11-premium-knowledge",
}

# 每套风格：色板 + 排版参数 + 组件变体
STYLES = {
    "极简商务": dict(
        primary="#1a1a2e", secondary="#e94560", text="#333333", muted="#888888",
        qbg="#f5f7fa", border="#d0d8e4", radius=8,
        h1_size=22, h1_weight="bold", h1_align="center",
        h2="leftbar", h2_bar=3, bullet="·", bullet_color="#888888",
        divider="dashed", line_height=2.0, letter_spacing="0.3px", indent="0",
    ),
    "清新文艺": dict(
        primary="#2e7d32", secondary="#81c784", text="#4a4a4a", muted="#888888",
        qbg="#f1f8e9", border="#a5d6a7", radius=12,
        h1_size=24, h1_weight="normal", h1_align="center",
        h2="center_emoji", h2_bar=0, bullet="❀", bullet_color="#81c784",
        divider="flower", line_height=2.2, letter_spacing="0.5px", indent="0",
    ),
    "活力创意": dict(
        primary="#ff6b6b", secondary="#feca57", text="#333333", muted="#888888",
        qbg="#fff9e6", border="#ffe0e0", radius=16,
        h1_size=26, h1_weight="bold", h1_align="center",
        h2="filleft", h2_bar=4, bullet="🔸", bullet_color="#ff6b6b",
        divider="sparkle", line_height=1.9, letter_spacing="0.3px", indent="0",
    ),
    "高端质感": dict(
        primary="#2c3e50", secondary="#d4af37", text="#2c2c2c", muted="#888888",
        qbg="#fafafa", border="#d4af37", radius=4,
        h1_size=24, h1_weight="bold", h1_align="center",
        h2="leftbar", h2_bar=3, bullet="◆", bullet_color="#d4af37",
        divider="elegant", line_height=1.9, letter_spacing="0.4px", indent="0",
    ),
    "复古优雅": dict(
        primary="#5d3a1a", secondary="#d2691e", text="#5d3a1a", muted="#8a7a6a",
        qbg="#fdf5e6", border="#deb887", radius=2,
        h1_size=24, h1_weight="bold", h1_align="center",
        h2="leftbar", h2_bar=3, bullet="◆", bullet_color="#d2691e",
        divider="classic", line_height=2.0, letter_spacing="0.8px", indent="0",
    ),
    "科技未来": dict(
        primary="#00d4ff", secondary="#7c4dff", text="#e0e0e0", muted="#b0b0b0",
        qbg="#1a1a2e", border="#00d4ff", radius=4, dark=True, canvas_bg="#0f0c29",
        h1_size=24, h1_weight="bold", h1_align="center",
        h2="leftbar", h2_bar=3, bullet="▸", bullet_color="#00d4ff",
        divider="tech", line_height=1.9, letter_spacing="0.3px", indent="0",
    ),
    "温柔治愈": dict(
        primary="#e17055", secondary="#fdcb6e", text="#5a5a5a", muted="#8a7a7a",
        qbg="#fff5f0", border="#fab1a0", radius=16,
        h1_size=23, h1_weight="normal", h1_align="center",
        h2="leftbar", h2_bar=3, bullet="♡", bullet_color="#e17055",
        divider="warm", line_height=2.0, letter_spacing="0.3px", indent="0",
    ),
    "杂志编辑": dict(
        primary="#1a1a1a", secondary="#ffffff", text="#1a1a1a", muted="#666666",
        qbg="#f8f8f8", border="#1a1a1a", radius=0, quote_border="#1a1a1a",
        h1_size=28, h1_weight="bold", h1_align="left",
        h2="leftbar", h2_bar=3, bullet="—", bullet_color="#1a1a1a",
        divider="sharp", line_height=1.9, letter_spacing="0.3px", indent="0",
    ),
    "自然生态": dict(
        primary="#134e5e", secondary="#8bc34a", text="#3d3d3d", muted="#777777",
        qbg="#e8f5e9", border="#aed581", radius=12,
        h1_size=24, h1_weight="bold", h1_align="center",
        h2="leftbar", h2_bar=3, bullet="❀", bullet_color="#8bc34a",
        divider="leaf", line_height=2.1, letter_spacing="0.3px", indent="0",
    ),
    "甜美少女": dict(
        primary="#ff9a9e", secondary="#fecfef", text="#666666", muted="#999999",
        qbg="#fff0f5", border="#ffd1dc", radius=24,
        h1_size=24, h1_weight="normal", h1_align="center",
        h2="center_heart", h2_bar=0, bullet="♡", bullet_color="#ff9a9e",
        divider="cute", line_height=2.0, letter_spacing="0.3px", indent="0",
    ),
    "高端知识": dict(
        primary="#c4a35a", secondary="#f5f5f0", text="#3d3d3d", muted="#888888",
        qbg="#f5f5f0", border="#e0e0e0", radius=8, quote_border="#c4a35a",
        h1_size=24, h1_weight="bold", h1_align="center",
        h2="center_diamond", h2_bar=0, bullet="◆", bullet_color="#c4a35a",
        divider="diamond", line_height=2.0, letter_spacing="0.5px", indent="2em",
    ),
}


def divider_html(s, kind):
    p, m, sec = s["primary"], s["muted"], s["secondary"]
    line = f'<p style="text-align:center;margin:26px 0;"><span style="display:inline-block;color:{p};font-size:13px;letter-spacing:6px;">'
    table = {
        "dashed": f'<p style="margin:26px 0;border-top:1px dashed {s["border"]};"><span style="font-size:0;line-height:0;">&#8203;</span></p>',
        "flower": line + "❀ ❀ ❀</span></p>",
        "sparkle": line + "✨ ━━━━━ ✨</span></p>",
        "elegant": f'<p style="text-align:center;margin:26px 0;"><span style="display:inline-block;width:36px;height:1px;background:{sec};vertical-align:middle;"></span><span style="display:inline-block;color:{sec};margin:0 10px;font-size:11px;">◆</span><span style="display:inline-block;width:36px;height:1px;background:{sec};vertical-align:middle;"></span></p>',
        "classic": line + "❋ ❋ ❋</span></p>",
        "tech": line + "━━ ◆ ━━</span></p>",
        "warm": line + "· · ·</span></p>",
        "sharp": '<p style="margin:26px 0;border-top:2px solid #1a1a1a;"><span style="font-size:0;line-height:0;">&#8203;</span></p>',
        "leaf": line + "❀ ❀ ❀</span></p>",
        "cute": line + "♡ ━━━ ♡ ━━━ ♡</span></p>",
        "diamond": line + "◆ ── ◆ ── ◆</span></p>",
    }
    return table.get(kind, table["dashed"])


def h2_html(s, text):
    p, b = s["primary"], s["h2_bar"]
    base = f'font-size:17px;font-weight:bold;color:{p};line-height:1.4;margin:30px 0 14px 0;'
    if s["h2"] == "center_emoji":
        return f'<h2 style="{base}text-align:center;letter-spacing:2px;">🌿 {text} 🌿</h2>'
    if s["h2"] == "center_heart":
        return f'<h2 style="{base}text-align:center;letter-spacing:2px;">♡ {text} ♡</h2>'
    if s["h2"] == "center_diamond":
        return f'<h2 style="{base}text-align:center;letter-spacing:3px;">◆ {text} ◆</h2>'
    if s["h2"] == "filleft":
        return (f'<h2 style="{base}padding:8px 14px;background:{s["qbg"]};'
                f'border-left:4px solid {p};border-radius:0 8px 8px 0;">{text}</h2>')
    return f'<h2 style="{base}padding-left:12px;border-left:{b}px solid {p};">{text}</h2>'


def page(style_name, s):
    p, sec, t, m = s["primary"], s["secondary"], s["text"], s["muted"]
    canvas_bg = s.get("canvas_bg", "#ffffff")
    body_common = (f'font-size:14px;color:{t};line-height:{s["line_height"]};'
                   f'margin:0 0 16px 0;letter-spacing:{s["letter_spacing"]};'
                   f'text-indent:{s["indent"]};text-align:justify;')

    # 标题：极简商务/杂志编辑等 left 对齐风格不加底部分隔线
    h1_extra = ""
    if style_name == "高端知识":
        h1_extra = f"padding-bottom:10px;border-bottom:2px solid {p};display:inline-block;"
    subtitle_align = s["h1_align"]

    # 第二个小节标题：按 h2 变体决定修饰符与文字
    h2b_text = "二、每层只做一件事"
    if s["h2"] == "center_diamond":
        h2b_text = f"◆ {h2b_text} ◆"
    elif s["h2"] == "center_emoji":
        h2b_text = f"🌿 {h2b_text} 🌿"
    elif s["h2"] == "center_heart":
        h2b_text = f"♡ {h2b_text} ♡"
    if s["h2"].startswith("center"):
        h2b_style = f"font-size:17px;font-weight:bold;color:{p};line-height:1.4;margin:0 0 12px 0;text-align:center;letter-spacing:3px;"
    else:
        h2b_style = (f"font-size:17px;font-weight:bold;color:{p};line-height:1.4;margin:0 0 12px 0;"
                     f"padding-left:12px;border-left:{s['h2_bar']}px solid {p};")

    return f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8">
<title>{style_name}</title>
<style>
  html,body {{ margin:0; padding:0; background:{canvas_bg}; }}
  .canvas {{ width:{CANVAS_W}px; height:{CANVAS_H}px; overflow:hidden;
             background:{canvas_bg}; padding:30px 34px; box-sizing:border-box; }}
</style></head>
<body>
<div class="canvas">
<section style="max-width:100%;">

<div style="text-align:{s['h1_align']};"><h1 style="font-size:{s['h1_size']}px;font-weight:{s['h1_weight']};color:{p};text-align:{s['h1_align']};letter-spacing:2px;margin:0 0 8px 0;line-height:1.45;{h1_extra}">把复杂的事讲清楚</h1></div>
<p style="font-size:12px;color:{m};text-align:{subtitle_align};letter-spacing:1px;margin:0 0 22px 0;line-height:1.6;">一份关于结构化表达的方法笔记</p>

{h2_html(s, "一、先找到主干")}

<p style="{body_common}">大多数人写不清楚，不是因为词汇不够，而是因为<strong style="color:{p};">没有先确定主干</strong>。主干定了，枝叶才有地方挂。</p>

<blockquote style="margin:20px 0;padding:14px 18px;background:{s['qbg']};border-left:3px solid {s.get('quote_border', sec)};border-radius:{s['radius'] if s['radius'] >= 8 else 0}px;">
<p style="font-size:13px;color:{t};line-height:1.85;margin:0;text-indent:0;">「先说结论，再说理由，最后说细节。」</p>
</blockquote>

<ul style="margin:16px 0;padding-left:0;list-style-type:none;">
<li style="font-size:13.5px;color:{t};line-height:1.85;margin:0 0 9px 0;text-indent:0;"><span style="display:inline-block;width:18px;color:{s['bullet_color']};">{s['bullet']}</span>结论放最前面，一段话讲完</li>
<li style="font-size:13.5px;color:{t};line-height:1.85;margin:0 0 9px 0;text-indent:0;"><span style="display:inline-block;width:18px;color:{s['bullet_color']};">{s['bullet']}</span>理由按重要性排序，不超过三条</li>
<li style="font-size:13.5px;color:{t};line-height:1.85;margin:0 0 9px 0;text-indent:0;"><span style="display:inline-block;width:18px;color:{s['bullet_color']};">{s['bullet']}</span>细节另起一节，给需要的人</li>
</ul>

{divider_html(s, s['divider'])}

<h2 style="{h2b_style}">{h2b_text}</h2>

<section style="margin:16px 0;padding:13px 16px;background:{s['qbg']};border-radius:{min(s['radius'], 10)}px;">
<p style="font-size:13px;color:{t};line-height:1.8;margin:0;text-indent:0;"><strong style="color:{p};">提示：</strong>一段只承担一个意思，读者才不会在半路掉队。</p>
</section>

</section>
</div>
</body></html>"""


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, s in STYLES.items():
        path = os.path.join(OUT, f"{SLUG[name]}.html")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(page(name, s))
        print(f"  {SLUG[name]}.html   ({name})")
    print(f"\n{len(STYLES)} 个预览页 -> {OUT}")


if __name__ == "__main__":
    main()