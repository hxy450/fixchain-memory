# Compose 选择行用条件尾标表示选中时，保持整行点击和源选中图形

ID：`lesson-9fd5df6dde323dfb4d70` · 版本：1

[本主题](index.md)

## 何时使用

源码用 `selectable(selected)` 的行和 `if (selected)` 尾部图标，或用 `selectableGroup` 组织这些行。目标仅凭单选语义写 Radio，使未选行也出现圆圈。

## 适用情境

用于自己绘制选中标记、由同一选中值驱动的行组。分开落实点击区域、图形与选中语义。

## 例外与边界

- 源实际绘制 RadioButton 或保留未选图形时，沿用该可见分支。已由实际状态驱动同样的尾标与整行交互时沿用。

## 原因

Compose selectable 增加交互和可访问性状态，具体标记由行内容画出。把选择行为换成默认 Radio 会多画一套未选图形。

## 做法

1. 读完整的 selectable 行，按源实际热区给 ArkUI 行绑定回调，并用同一选中值控制尾标与单选语义。API 13 起用 `accessibilitySelected(selected)` 表示单选，避免同时设置多选勾选状态。
2. 按源条件在选中行渲染已映射的标记图片并使用源尾标色。未选时按源保留空白或原有图形，需要给尾标预留同样空间时用等尺寸 `Blank` 或固定尺寸尾槽。

## 可选检查

- 点不同的行，核点击区域、选中值和尾标一起切换，未选行没有额外圆圈，原有行对齐成立。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-40b9281a2c93eda1c790](../../../store/cases/case-40b9281a2c93eda1c790/9cc0a2a0ff4d089d6f237b75d7db454c395cd5dce33dc97c1a03c8f4d14dfa07.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`9cc0a2a0ff4d089d6f237b75d7db454c395cd5dce33dc97c1a03c8f4d14dfa07`
