# 源 Switch 明确在滑块画图标时，用实际选中状态把内容画在目标滑块内

ID：`lesson-5ebd4aa4cf62b8409847` · 版本：1

[本主题](index.md)

## 何时使用

源 Compose Switch 向 thumbContent 传 Icon 或别的子内容，特别是选中后才显示图标，目标只构建 Toggle.Switch，未实现该槽却当作原生默认效果。

## 适用情境

用于源拇指内容可见且要随同一 checked 状态更新的自绘或定制开关。

## 例外与边界

- 源没有自定义拇指内容且现有原生外观和状态等效时沿用。目标已有等效槽时直接消费源内容。

## 原因

开关的轨道、滑块和滑块内容分别绘制，原生轨道的样式不会自动带出源端任意子内容。

## 做法

1. 抄出 thumbContent 的出现条件、项目实际图标、盒尺寸和状态颜色。目标遗漏时，用自绘的轨道和滑块，或 Stage API 12 起在实际 Toggle.contentModifier 中构建源等效外壳，图标绘在滑块内部。
2. 渲染位置、滑块图标和点击写回使用同一选中值，按源保留禁用、整块点击与开关语义。用 contentModifier 时由 ToggleConfiguration 的 isOn 驱动画面并通过 triggerChange 更新实际开关。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-0848ab137044cb92d1bc](../../../store/cases/case-0848ab137044cb92d1bc/1b8dbd30951aec40912fda717800da9383cdc52429f479cbae2d27c1fd708e37.json) · 结论：diagnosis, recommendation:5
  卡片版本：`1b8dbd30951aec40912fda717800da9383cdc52429f479cbae2d27c1fd708e37`
