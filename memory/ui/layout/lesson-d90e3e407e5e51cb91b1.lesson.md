# Compose 文本靠起始边或由 placeRelative 居中时，先定位文本盒，再对齐框内文字

ID：`lesson-d90e3e407e5e51cb91b1` · 版本：1

[本主题](index.md)

## 何时使用

源 Column 的 Text 只有水平内距，或源自定义 Layout 用剩余高度的一半定位文字。目标内容宽 Text 落进默认居中的 ArkUI Column，或内容高 Text 放在 TopStart Stack 后仅改 textAlign 或 align。

## 适用情境

用于有界的行列和叠层中的文本，分别保留源文本盒的父位置和文本在盒内的位置。

## 例外与边界

- 源显式指定交叉轴对齐、每子项对齐或文本对齐时按该有效值。源计算含其它测量及偏移项时保留其公式，已有同效盒位置和内对齐时沿用。

## 原因

Compose Column 的默认交叉轴为 Start，ArkUI Column 默认 Center。Text 的文字对齐只作用于自己的框；父容器仍决定这个框放在哪儿。

## 做法

1. 源 Column 未覆写横向对齐且内容宽的子项贴起始时，给目标 Column 设置 `alignItems(HorizontalAlign.Start)`，保留子项内距。单独修分得整个可用宽度的 Text 时，可用 `width('100%')` 加 `textAlign(TextAlign.Start)`。
2. 源有意分配整行并居中某项时，让它保持整行宽度和 `TextAlign.Center`，其余起始对齐随源的布局方向。若源 Row 留默认竖向 Top 且目标默认 Center，给 Row 设置 `alignItems(VerticalAlign.Top)`。
3. 父 Stack 为 TopStart，且源用 `(可用高 - 文本高) / 2` 居中时，给文本套满高且宽度等于源文本区的 Column，以 `justifyContent(FlexAlign.Center)` 居中能放下的文本盒。横向按源设 `alignItems` 及 Text 框内对齐，构建清理旧写法时一并落实这层约束。

## 可选检查

- 核本次文本盒在父层的边缘或中心和盒内字对齐。分别看仍然居中的整行文字及栈内的限宽文本。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-f749e3c70af1100c90d9](../../../store/cases/case-f749e3c70af1100c90d9/c92c4d7503e18d5c1cc56cd928d3807e84d363082fcb2d1286d1f450b0bbb6c4.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`c92c4d7503e18d5c1cc56cd928d3807e84d363082fcb2d1286d1f450b0bbb6c4`
