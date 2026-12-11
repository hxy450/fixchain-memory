# Compose Shape 的 Brush 描边迁成 ArkUI 时，用同形渐变环保留原边宽与内底

ID：`lesson-a40bda21969dbd2c8792` · 版本：1

[本主题](index.md)

## 何时使用

源 border 或扩展函数传 Brush 与 Shape，目标边框只剩首色、环宽与扩展默认值不同，或挂了外渐变但内层颜色函数没有用在实际节点。

## 适用情境

用于圆、胶囊及圆角矩形的内描边，组件可能在选中或按压时改变描边与底色，外层大小可能由内容量出。

## 例外与边界

- 源是 SolidColor 时可以沿用等效单色边线。源底需透出下方内容时绘制空心环，见第 2 步。
- 源状态本来无边线时停用对应边线，保持该状态的外轮廓尺寸和源背景。

## 原因

Compose Brush 描边在既有轮廓内绘制。ArkUI 单色边框取不到渐变；内衬漏画就会让整个按钮着色，补边宽时另加外尺寸会改变占位。

## 做法

1. 从产生 Brush 描边的扩展与调用点取实际形状、边宽和生效状态。目标剩首色、猜边宽或漏内底时，不透明底用外渐变加内衬，透明底用空心绘制。
2. 不透明底在外轮廓上绘制 linearGradient，内衬按边宽收进并应用内圆角与底色。用 padding 露环时从原内距扣回边宽以维持位置，原内容铺满时改为叠加装饰环。底需透出时，API 8 起可用 Canvas 把内外轮廓放入同一 Path2D，用渐变作 fillStyle 并执行 fill(path, 'evenodd')。
3. 逐个有不同颜色或边线的源状态解析实际底色。源包装显式提供 elevation 底色函数时，用该函数对各状态的底色和 elevation 求值后画内衬。深浅色和交互态引用各自解析出的主题资源。

## 可选检查

- 核对有环时每帧只露出源边宽且内衬颜色确实挂到节点，无环时底色仍铺满原轮廓。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-40c445e1fb0a99ce0a72](../../../store/cases/case-40c445e1fb0a99ce0a72/2243b17f2f740e65ee1727d642a6aca74ef48f8bc924a7f9ccdcf12c9198d74b.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4, recommendation:5
  卡片版本：`2243b17f2f740e65ee1727d642a6aca74ef48f8bc924a7f9ccdcf12c9198d74b`
- [case-583c797930b89c0d4e63](../../../store/cases/case-583c797930b89c0d4e63/f5953e9f12a3bcae8f4a8ae23194b2301733b2226bbed362e363b07da33b903c.json) · 结论：diagnosis, recommendation:2
  卡片版本：`f5953e9f12a3bcae8f4a8ae23194b2301733b2226bbed362e363b07da33b903c`
