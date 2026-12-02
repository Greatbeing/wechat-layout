# 校验器 scripts/validate.py

零依赖（Python 标准库，3.8+）。写完 HTML **必跑**，FAIL 修到 0 才算完成。

```bash
python scripts/validate.py <文件.html>              # 人读报告
python scripts/validate.py a.html b.html --quiet   # 多文件，只看汇总
python scripts/validate.py <文件.html> --json      # 结构化，给脚本用
python scripts/validate.py --rules                  # 列出全部规则编号
```

退出码：`0` 无 FAIL · `1` 有 FAIL · `2` 运行错误（文件不存在）。

## 两级结果

- **FAIL** = 实测会被微信删掉或显示坏掉，必须修。
- **WARN** = 不一定坏，但要知道：要么是本 skill 默认不用的灰色写法，要么是需要交付时告诉用户的事（如图片外链）。

## 常见编号的修法

| 编号 | 怎么修 |
|---|---|
| F01/F02/F03 禁止标签、事件 | 删掉；交互效果在微信里做不了 |
| F04 position | 改用 `<table>` 布局或 `display:inline-block` 排列；层级用 DOM 顺序表达 |
| F05 filter | 删；模糊/滤镜不可用 |
| F07 text-align start/end | 改 `left` / `right` |
| F08 width>677 | 容器改 `max-width:100%`；小元素才写固定 `width` |
| F09 calc | 去掉 `*`；`calc(100% - 10px)` 改成 `padding` 或分开写；`-50%` 改 `-50.001%` |
| F10 url() 外链 | 背景图改用 `<img>`，粘贴后在编辑器里重新插入 |
| F11 font-size:0/line-height:0 | 容器里有文字就不要用；分割线用只含零宽空格的 `<p>` |
| F12 嵌套过深 | 拍平：把样式写到最外层，删掉中间同名单子节点 |
| F13 span 包块级 | 把 `<span>` 换成 `<section>`，或把里面的 `<p>` 换成 `<span>`+`<br/>` |
| F14 占位符残留 | 用 `styles.md` 的色值替换 `PRIMARY`/`TEXT`/… |
| W05 图片外链 | 保留 `<img>`，交付时提示「粘贴后在编辑器里重新插入图片」 |
| W06 外链 | 改成脚注文本，或提示用「阅读原文」 |

## 它查不到的

校验器是静态扫描，**代替不了**真机预览。交付前提醒用户：

1. 粘贴后用编辑器「预览」在手机上看一遍（深色模式也看一眼）
2. 图片在编辑器里重新插入后再预览
3. 文字多的表格、多行标题在窄屏上是否截断
