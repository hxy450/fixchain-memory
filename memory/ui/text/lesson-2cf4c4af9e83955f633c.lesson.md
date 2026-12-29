# 源端居中或末端对齐的文本可能在空格处折行时，ArkUI Text 加 optimizeTrailingSpace(true)

ID：`lesson-2cf4c4af9e83955f633c` · 版本：1

[本主题](index.md)

## 何时使用

界面实现阶段，把 Android 居中或末端对齐、可能折成多行的文本迁成 ArkUI Text 时

## 适用情境

源端大字号或宽度有限的居中文本是用空格或连续空格拼接的长值（如经纬度坐标串），运行时会在空格处折行；目标只设了 textAlign。

## 原因

ArkUI 默认不去掉每行末尾的空格，折行处的空格参与对齐，各行偏移不一致；安卓上各行各自居中。

## 做法

1. 除 textAlign 外加 .optimizeTrailingSpace(true)（API 20 起）。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-7d8b932a5024cd37e2c6](../../../store/cases/case-7d8b932a5024cd37e2c6/64509ed991d8350b7af7f98e2aacd42591167def82cad2f01214a332dc4517e6.json) · 结论：diagnosis, recommendation:1
  卡片版本：`64509ed991d8350b7af7f98e2aacd42591167def82cad2f01214a332dc4517e6`
