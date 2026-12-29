# 源壳键盘弹出时底栏只是被盖住、仍占布局时，目标移除底栏期间页面区限在原高度内

ID：`lesson-af8af01a9743fc6e6215` · 版本：2

[本主题](index.md)

## 何时使用

应用壳实现阶段，把源端软键盘与底部导航栏的避让关系落到 ArkUI 壳布局时

## 适用情境

源端壳是 adjustResize，代码按 (键盘高度 − 底栏高度).coerceAtLeast(0) 给根布局加底边距，底栏始终在布局里、只是被键盘盖住；目标用 KeyboardAvoidMode.RESIZE，准备按键盘高度状态移除底栏、让页面区占剩余高度。

## 原因

移除底栏时页面区多拿到底栏的高度，键盘收起时又要交还；滚到底的内容被迫回移且不复位，键盘弹出时的静态画面看不出。

## 做法

1. 按键盘状态移除底栏时，同时给页面区设最大高度 = 窗口高 − 顶部避让 − 底栏高 − 底部避让（取壳的实际底栏与避让值；页面区本身是 layoutWeight(1) 的子项时，在外面套一层 Column 承担 layoutWeight，最大高度用 constraintSize 设在里层页面上），使键盘弹出、收起的每个时刻页面区都不占用底栏的位置。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-d8ae272d0320d30a38c4](../../../store/cases/case-d8ae272d0320d30a38c4/4b2db3ce653dce2606a6fd8826d2142620f56543a52db3bff4bd5f5b520a750c.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`4b2db3ce653dce2606a6fd8826d2142620f56543a52db3bff4bd5f5b520a750c`
