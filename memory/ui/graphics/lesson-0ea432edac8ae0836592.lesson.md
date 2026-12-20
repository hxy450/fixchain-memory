# 源端用图标字体（如 FontAwesome 字形配 Typeface）画单色、随主题着色的图标时，目标保持单色并接当前主题色，不写成彩色 emoji

ID：`lesson-0ea432edac8ae0836592` · 版本：1

[本主题](index.md)

## 何时使用

界面实现阶段，为文字旁的小图标（频率、提醒等副标题图标）选择目标承载方式与颜色时

## 适用情境

源端 TextView 设置图标字体 Typeface，文本是字体里的字形码点（如日历、铃铛），颜色取当前主题的对比色属性；规格可能已写“映射为系统符号或 SVG”。目标写者在 Text 里放了 📅、🔔 一类 emoji 并设 fontColor。

## 原因

emoji 由系统彩色字体绘制，fontColor 改不了它的颜色：图标变成彩色，不随深浅主题变化，外形与粗细也和源字形不同。

## 做法

1. 先核源端图标的来源：字体文件、字形码点与着色所用的主题属性。
2. 目标把同一字体文件放进资源并注册后，Text 设 fontFamily 显示同一码点、fontColor 取当前主题色；规格选了系统符号或 SVG 时，用 SymbolGlyph 的 fontColor 或 SVG 的 fillColor 接当前主题色，图形选同类单色形状。不用 emoji 承载字体图标。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-69c078a4090ae1dcc210](../../../store/cases/case-69c078a4090ae1dcc210/ff5e74476c461b6ce0a1d1c3c9e1b99a75aed2b1c3488eb0fd9da10f79d2878b.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`ff5e74476c461b6ce0a1d1c3c9e1b99a75aed2b1c3488eb0fd9da10f79d2878b`
