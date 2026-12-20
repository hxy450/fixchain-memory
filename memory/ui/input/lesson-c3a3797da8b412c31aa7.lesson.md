# Compose Switch 的 thumbContent（如选中时的勾选图标）等显式子内容，在目标原生开关没有对应参数时自绘承载，不假定 Toggle 会自动显示

ID：`lesson-c3a3797da8b412c31aa7` · 版本：3

[本主题](index.md)

## 何时使用

界面实现阶段（含公共组件抽取），把 M3 Switch 等带内容槽的源控件映射为 ArkUI Toggle 等原生控件时

## 适用情境

源端 Switch 传了 thumbContent = { if (checked) Icon(Icons.Rounded.Check) } 一类显式子内容；目标准备用 Toggle({ type: ToggleType.Switch })，写者认为原生开关打开时会自带勾选图标，或计划中的图标在落盘时被省略。

## 原因

源端显式传入的子内容是控件外观的一部分；目标原生控件只呈现自身参数能表达的外观，Switch 型 Toggle 没有滑块内容槽。未经核实就假定“原生也会显示”，图标会静默消失。

## 做法

1. 映射前对照目标控件的参数列表，确认源端每个内容槽（thumbContent、icon、leading/trailing 一类）都有承载位置；没有时自绘该控件（或用 Toggle 的 contentModifier（API 12 起）自定义内容区），图标用工程中已迁移的对应资源，按选中态显示。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-0848ab137044cb92d1bc](../../../store/cases/case-0848ab137044cb92d1bc/67d0ec01eee106b7acdd08b4fcb7cf68a0c43b5c4445667fcb0918d1c2f8f939.json) · 结论：diagnosis, recommendation:5
  卡片版本：`67d0ec01eee106b7acdd08b4fcb7cf68a0c43b5c4445667fcb0918d1c2f8f939`
- [case-23a9be8a7bfcf75bf926](../../../store/cases/case-23a9be8a7bfcf75bf926/257077d47c953fa104a7803be20781a89b907ec059c17f67c0caa7e5571dc40d.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`257077d47c953fa104a7803be20781a89b907ec059c17f67c0caa7e5571dc40d`
