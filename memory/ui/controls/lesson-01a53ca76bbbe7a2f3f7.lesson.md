# Compose Slider 的 steps 大于零时，把内部点数换成区间数再写目标步长

ID：`lesson-01a53ca76bbbe7a2f3f7` · 版本：2

[本主题](index.md)

## 何时使用

源端 Slider 或 RangeSlider 同时给定 valueRange 和正整数 steps，规格写成 steps 个区间或 steps+1 个取值，或 ArkUI 的 step 按这个分母计算。

## 适用情境

迁移固定数值范围的 Compose Material3 离散滑杆，覆盖规格里的取值集合和 ArkUI 实现里的数值步长。

## 例外与边界

- steps = 0 表示连续滑动。目标需要保持连续效果时，保留连续语义并按目标可表达的精度验收，ArkUI 省略 step 仍采用其默认值 1。
- 计算出的步长超出内置 Slider 支持范围时，保留源取值集合，使用能表达该集合的实现。

## 原因

Compose 的 steps 只数两个端点之间的值，ArkUI 的 step 表示相邻取值的差。把 steps 当成区间数会令用户选不到源端允许的数值。

## 做法

1. 看到正整数 steps 时，把 min、max 和两端之间的点一起列入规格。取值数为 steps + 2，区间数为 steps + 1，步长为 (max - min) / (steps + 1)。
2. 目标用内置单滑块 Slider 且计算结果在 [0.01, max - min] 时，把它传给 Slider({ min, max, step })。迁移 RangeSlider 时，两端沿用同一取值格并保留各自端点选择。
3. 当规格列出的点和源公式冲突时，按源公式更正取值和验收，再同步实现中的数值与注释。

## 可选检查

- 逐一读取目标离散值并比对源取值集合，包括 min 与 max。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-7f41c5604c3a5213023b](../../../store/cases/case-7f41c5604c3a5213023b/4242659d6c555274f4b22e2a7d309bf85bb1c658b28e7509473a012ac96234c8.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`4242659d6c555274f4b22e2a7d309bf85bb1c658b28e7509473a012ac96234c8`
- [case-e332c2cc4929f36c08c7](../../../store/cases/case-e332c2cc4929f36c08c7/99990fa89f7be35793b896d170fd65a4dbe46e7c285f99e1fd707e9d8d36f301.json) · 结论：diagnosis, recommendation:1
  卡片版本：`99990fa89f7be35793b896d170fd65a4dbe46e7c285f99e1fd707e9d8d36f301`
