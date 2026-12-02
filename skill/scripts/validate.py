#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
wechat-layout 产物校验器 —— 零依赖，只用 Python 标准库（3.8+）。

检查一份「准备复制粘贴进微信公众号编辑器」的 HTML 是否踩了微信会删/会坏的写法。
规则来源见 references/wechat-rules.md；规则编号见 --rules。

用法：
    python scripts/validate.py <文件.html> [<文件2.html> ...] [--json] [--quiet]
    python scripts/validate.py --rules
退出码：0 = 无 FAIL；1 = 有 FAIL；2 = 运行错误（文件不存在等）
"""
from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser

if getattr(sys.stdout, "encoding", "") and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

# ---------------------------------------------------------------- 规则表
RULES = {
    "F01": "禁止标签（服务器连同内容删除）：script link base",
    "F02": "会被拆除只留内容的标签：iframe video audio form input button textarea object marquee",
    "F03": "事件属性 on*（被删）",
    "F04": "CSS position（整条删，top/left/z-index 随之失效）",
    "F05": "CSS filter（整条删）",
    "F06": "CSS 自定义属性 --xxx（整条删）",
    "F07": "text-align: start/end（各端表现不一致）",
    "F08": "固定 width > 677px（溢出 / 居中不一致）",
    "F09": "calc() 含 *、带空格的 +-、整数负百分比（整条删）",
    "F10": "url() 非微信图床域名或 data:（整个元素被删）",
    "F11": "容器 font-size:0 / line-height:0 / height:0 但里面有文字（不可见或叠字）",
    "F12": "同名标签嵌套超过 10 层（会被精简）",
    "F13": "<span> 内含块级元素（结构非法）",
    "F14": "占位符未替换（PRIMARY/TEXT/… 残留在属性里）",
    "W01": "<style> 块（复制时无用，产物应干净）",
    "W02": "id / class 属性（会被删或无效）",
    "W03": "灰色属性：z-index float transform animation transition top/left/right/bottom/inset backdrop-filter",
    "W04": "display: flex/grid（服务器保留，但本 skill 默认不用）",
    "W05": "图片 src 非微信图床（粘贴后需在编辑器内重新插入）",
    "W06": "正文 <a> 外链 / 页内锚点（微信内不可点击）",
    "W07": "<pre> 未设 white-space:pre-wrap（手机横向截断）",
    "W08": "SVG 依赖 defs / id 引用 / xlink:href（id 被删导致引用失效）",
    "W09": "标签未闭合或错配",
    "W10": "<img> 缺 alt",
    "W11": "<meta> / <title> 出现在 body 内（会被删）",
}

VOID = {"br", "img", "hr", "meta", "link", "input", "source", "wbr", "area", "base", "col", "embed", "param", "track"}
BLOCK = {"section", "div", "p", "ul", "ol", "li", "table", "thead", "tbody", "tr", "h1", "h2", "h3",
         "h4", "h5", "h6", "blockquote", "pre", "figure", "figcaption"}
DELETE_TAGS = {"script", "link", "base"}
UNWRAP_TAGS = {"iframe", "video", "audio", "form", "input", "button", "textarea", "object", "marquee"}
# 这些标签在 HTML 里允许不写闭合（浏览器自动补），不算错误
MAY_BE_IMPLICIT = {"p", "li", "td", "th", "tr", "dt", "dd", "option", "thead", "tbody", "tfoot", "colgroup"}
WX_HOSTS = ("mmbiz.qpic.cn", "mmecoa.qpic.cn", "wx.qlogo.cn", "res.wx.qq.com")
WX_ARTICLE = ("http://mp.weixin.qq.com", "https://mp.weixin.qq.com")
GREY_PROPS = {"z-index", "float", "animation", "transition", "top", "left", "right", "bottom", "inset", "backdrop-filter"}
PLACEHOLDER = re.compile(r"\b(PRIMARY|SECONDARY|ACCENT|TEXTCOLOR|TEXT|MUTED|QBG|QUOTEBG|BORDER)\b")
PX = re.compile(r"^(\d+(?:\.\d+)?)px$")
CALC_BAD = (
    re.compile(r"calc\([^)]*\*"),
    re.compile(r"calc\([^)]*\s[+-]\s"),  # calc 内前后有空白的加减号（官方：整条删；calc(100%-10px) 可保留）
    re.compile(r"(?<![\d.])-\d+%"),
)
NOT_TEXT = re.compile(r"[\s\u200b\u200c\u200d\ufeff]+")


def is_wx_url(u: str) -> bool:
    u = (u or "").strip().lower()
    return any(h in u for h in WX_HOSTS)


def parse_style(style: str):
    for decl in style.split(";"):
        if ":" not in decl:
            continue
        k, v = decl.split(":", 1)
        k, v = k.strip().lower(), v.strip()
        if k and v:
            yield k, v


class Checker(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.issues = []
        self.stack = []          # [{tag,line,text,br,flags,attrs}]
        self.in_body = False

    def add(self, level, code, line, detail=""):
        self.issues.append({"level": level, "code": code, "line": line, "detail": detail})

    # ------------------------------------------------------------ style
    def check_style(self, style, line):
        for k, v in parse_style(style):
            if PLACEHOLDER.search(v):
                self.add("FAIL", "F14", line, f"{k}: {v}")
            if k == "position":
                self.add("FAIL", "F04", line, f"position: {v}")
            elif k == "filter":
                self.add("FAIL", "F05", line, f"filter: {v}")
            elif k.startswith("--"):
                self.add("FAIL", "F06", line, f"{k}: {v}")
            elif k == "text-align" and v.lower() in ("start", "end"):
                self.add("FAIL", "F07", line, f"text-align: {v}")
            elif k in ("width", "min-width") and PX.match(v) and float(PX.match(v).group(1)) > 677:
                self.add("FAIL", "F08", line, f"{k}: {v}")

            if any(r.search(v) for r in CALC_BAD):
                self.add("FAIL", "F09", line, f"{k}: {v}")

            m = re.search(r"url\(\s*[\"']?([^\"')]+)", v)
            if m:
                inner = m.group(1).strip()
                if inner.lower().startswith("data:"):
                    self.add("FAIL", "F10", line, f"url({inner[:40]}…)")
                elif inner.startswith("#"):
                    self.add("WARN", "W08", line, f"url({inner}) 引用 id")
                elif not is_wx_url(inner):
                    self.add("FAIL", "F10", line, f"url({inner[:60]})")

            if k in GREY_PROPS or k.endswith("transform"):
                self.add("WARN", "W03", line, f"{k}: {v}")
            if k == "display" and v.lower() in ("flex", "inline-flex", "grid", "inline-grid"):
                self.add("WARN", "W04", line, f"display: {v}")

            elif k == "display" and v.lower() in ("flex", "inline-flex", "grid", "inline-grid"):
                self.add("WARN", "W04", line, f"display: {v}")

            # 零尺寸只对「当前这个元素」生效，记在栈顶 frame 上
            top = self.stack[-1] if self.stack else None
            if top is not None:
                if k == "font-size" and v in ("0", "0px"):
                    top["flags"].append(("fs", line))
                if k == "line-height" and v in ("0", "0px"):
                    top["flags"].append(("lh", line))
                if k == "height" and v in ("0", "0px"):
                    top["flags"].append(("h", line))

    # ------------------------------------------------------------ 标签
    def handle_starttag(self, tag, attrs):
        line = self.getpos()[0]
        tag = tag.lower()
        adict = {}
        for k, v in attrs:
            adict.setdefault(k.lower(), v if v is not None else "")
        if tag == "body":
            self.in_body = True

        depth = 1 + sum(1 for f in self.stack if f["tag"] == tag)
        if depth > 10:
            self.add("FAIL", "F12", line, f"<{tag}> 同名嵌套第 {depth} 层")

        if tag in DELETE_TAGS:
            self.add("FAIL", "F01", line, f"<{tag}>")
        if tag in UNWRAP_TAGS:
            self.add("FAIL", "F02", line, f"<{tag}>")
        if tag == "style":
            self.add("WARN", "W01", line, "<style> 块")
        if tag in ("meta", "title") and self.in_body:
            self.add("WARN", "W11", line, f"<{tag}> 在 body 内")
        if tag in BLOCK and any(f["tag"] == "span" for f in self.stack):
            self.add("FAIL", "F13", line, f"<{tag}> 位于 <span> 内")

        for k, v in adict.items():
            if k.startswith("on"):
                self.add("FAIL", "F03", line, f"{k}={v[:40]}")
            elif k in ("id", "class"):
                self.add("WARN", "W02", line, f'{k}="{v[:40]}"')
            elif k == "xlink:href":
                self.add("WARN", "W08", line, f"xlink:href={v[:40]}")
            if k in ("src", "href") and PLACEHOLDER.search(v):
                self.add("FAIL", "F14", line, f"{k}={v}")
            if k == "href" and v.strip().lower().startswith(("javascript:", "vbscript:", "data:")):
                self.add("FAIL", "F03", line, f"href={v[:40]}")

        frame = {"tag": tag, "line": line, "text": 0, "br": 0, "flags": [], "attrs": adict}
        if tag not in VOID:
            self.stack.append(frame)

        style = adict.get("style")
        if style:
            self.check_style(style, line)

        if tag == "img":
            src = adict.get("src", "").strip()
            if not src:
                self.add("WARN", "W05", line, "<img> 无 src")
            elif not is_wx_url(src):
                self.add("WARN", "W05", line, f"src={src[:70]}")
            if not adict.get("alt"):
                self.add("WARN", "W10", line, "<img> 缺 alt")
        elif tag == "a":
            href = adict.get("href", "").strip().lower()
            if href.startswith("#"):
                self.add("WARN", "W06", line, f"页内锚点 href={href[:40]}")
            elif href and not href.startswith(WX_ARTICLE):
                self.add("WARN", "W06", line, f"href={href[:60]}")
        elif tag == "pre":
            st = adict.get("style", "").lower().replace(" ", "")
            if "white-space:pre-wrap" not in st and "white-space:pre-line" not in st:
                self.add("WARN", "W07", line, "<pre> 无 white-space:pre-wrap")
        elif tag == "svg":
            self.add("WARN", "W08", line, "<svg>：勿依赖 defs/id 引用；animate 的 attributeName 需在白名单内")
        elif tag == "defs":
            self.add("WARN", "W08", line, "<defs>")

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag.lower() not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        tag = tag.lower()
        line = self.getpos()[0]
        if tag == "body":
            self.in_body = False
        idx = None
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i]["tag"] == tag:
                idx = i
                break
        if idx is None:
            if tag not in ("html", "body", "head") and tag not in VOID:
                self.add("WARN", "W09", line, f"</{tag}> 没有对应的开始标签")
            return
        for f in reversed(self.stack[idx + 1:]):
            # <p>/<li>/<td> 不写闭合在 HTML 里合法（浏览器自动补），但「外层先闭合」仍是错配
            implicit_ok = f["tag"] in MAY_BE_IMPLICIT and tag not in ("div", "section", "body", "html")
            if not implicit_ok:
                self.add("WARN", "W09", f["line"], f"<{f['tag']}> 未闭合（到 </{tag}> 处被强制闭合）")
        closing = self.stack[idx]
        del self.stack[idx:]
        self.evaluate(closing)

    def handle_data(self, data):
        n = len(NOT_TEXT.sub("", data))
        for f in self.stack:
            f["text"] += n

    def evaluate(self, frame):
        for kind, line in frame["flags"]:
            t, br = frame["text"], frame["br"]
            if kind == "h" and t > 0:
                self.add("FAIL", "F11", line, f"<{frame['tag']} style=height:0> 内有 {t} 字文字，手机上不可见")
            elif kind == "fs" and t > 0:
                self.add("FAIL", "F11", line, f"<{frame['tag']} style=font-size:0> 内有 {t} 字文字")
            elif kind == "lh" and (t > 30 or br > 0):
                self.add("FAIL", "F11", line, f"<{frame['tag']} style=line-height:0> 内有多行文字（{t} 字，{br} 个 <br>）")

    def close(self):
        super().close()
        for f in self.stack:
            if f["tag"] not in MAY_BE_IMPLICIT and f["tag"] not in ("html", "head", "body"):
                self.add("WARN", "W09", f["line"], f"<{f['tag']}> 未闭合（文件结束）")
            self.evaluate(f)
        self.stack = []


# `<br>` 计数：在 handle_starttag 里对栈内所有 frame 累加
_orig_start = Checker.handle_starttag


def _start_counting_br(self, tag, attrs):
    if tag.lower() == "br":
        for f in self.stack:
            f["br"] += 1
    _orig_start(self, tag, attrs)


Checker.handle_starttag = _start_counting_br


# ---------------------------------------------------------------- 驱动
def validate_file(path):
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        html = fh.read()
    c = Checker()
    c.feed(html)
    c.close()
    return c.issues


def group(issues):
    g = {}
    for it in issues:
        g.setdefault((it["level"], it["code"]), []).append(it)
    return g


def print_text(path, issues, quiet):
    fails = sum(1 for i in issues if i["level"] == "FAIL")
    warns = len(issues) - fails
    print(f"== {path}")
    if not issues:
        print("   OK：未发现问题")
        return fails, warns
    for (level, code), items in sorted(group(issues).items(), key=lambda kv: (kv[0][0] != "FAIL", kv[0][1])):
        lines = sorted({i["line"] for i in items})
        ls = ", ".join(str(x) for x in lines[:8]) + (" …" if len(lines) > 8 else "")
        print(f"   {level:<4} {code} ×{len(items):<3} 行 {ls}")
        if not quiet:
            print(f"        {RULES.get(code, '')}")
            if items[0]["detail"]:
                print(f"        例: {items[0]['detail']}")
    return fails, warns


def main(argv):
    paths = [a for a in argv if not a.startswith("--")]
    opts = {a for a in argv if a.startswith("--")}
    if "--rules" in opts:
        for code, desc in RULES.items():
            print(f"{code}  {desc}")
        return 0
    if not paths:
        print(__doc__)
        return 2

    result = {"files": [], "totals": {"fail": 0, "warn": 0}}
    status = 0
    for p in paths:
        try:
            issues = validate_file(p)
        except OSError as e:
            print(f"错误：无法读取 {p}：{e}", file=sys.stderr)
            status = 2
            continue
        fails = sum(1 for i in issues if i["level"] == "FAIL")
        warns = len(issues) - fails
        result["files"].append({"path": p, "fail": fails, "warn": warns, "issues": issues})
        result["totals"]["fail"] += fails
        result["totals"]["warn"] += warns
        if "--json" not in opts:
            print_text(p, issues, "--quiet" in opts)

    if "--json" in opts:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"汇总：FAIL={result['totals']['fail']} WARN={result['totals']['warn']}")
    if result["totals"]["fail"] > 0 and status == 0:
        status = 1
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
