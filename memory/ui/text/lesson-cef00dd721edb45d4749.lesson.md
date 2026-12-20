# 源端 sub、sup 同时设相对字号与 BaselineShift 时，目标每条 Span 渲染路径都同时设 fontSize 与 baselineOffset

ID：`lesson-cef00dd721edb45d4749` · 版本：2

[本主题](index.md)

## 何时使用

阅读器或富文本实现阶段，把解析出的上下标样式（HTML sub、sup，Compose SpanStyle 的 baselineShift）映射到 ArkUI Span 时

## 适用情境

源端 sub、sup 分支各自设相对字号（如 0.75.em）并设 BaselineShift.Subscript、BaselineShift.Superscript；目标解析层给样式片段标了下标、上标标记，页面有普通段落、块引用等多个 Span 渲染分支。

## 原因

字号和基线位移是两条独立的样式：只缩小字号时上下标仍和正文共用基线；样式标记在解析层保留了、渲染分支却没消费时，问题只在含上下标的正文里看得出来。

## 做法

1. 写一个共享的样式映射：下标设负的 baselineOffset、上标设正的（ArkUI Span 的 baselineOffset 正值上移、负值下移），字号照源端的相对比例；每条 Span 渲染分支（普通段落、块引用等）都调用它。
2. 位移量照源端定义换算：Compose BaselineShift(m) 把基线移动字体上升高度（ascent）的 m 倍，Superscript 为 0.5、Subscript 为 −0.5；目标的 baselineOffset 取 m 乘上升高度的绝对值，按 px 传（LengthMetrics.px；正值上移：Superscript 为正、Subscript 为负）；上升高度按 BaselineShift 生效时的字号算：源端在同一个 SpanStyle 里同时设相对字号和 BaselineShift 时，用缩小之前的外层文字字号；相对字号来自更早加入的另一层样式时，用缩小后的字号；来自更晚加入的另一层样式时，仍用缩小之前的字号，不凭感觉写比例。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-a4440fcfa5fe2d6ff61a](../../../store/cases/case-a4440fcfa5fe2d6ff61a/11a7bc3eb91bd5dc9f2812fdf40839692fcd55141e6aa053447e18efda0a9e15.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`11a7bc3eb91bd5dc9f2812fdf40839692fcd55141e6aa053447e18efda0a9e15`
