# Compose padding 在卡片、按钮绘制框外或来自标题槽时，按实际边界分层并扣满轴留白

ID：`lesson-8b6dd6f064e6a31ef9a0` · 版本：3

[本主题](index.md)

## 何时使用

源 padding 或 inset 在 background、clip 或形状包装之前，源逐行缩进但分隔线全宽，或源 TopAppBar 的 title 槽只有起始侧净缩进。目标把所有边距提到同个着色节点，或把标题 inset 写成对称 padding。 源元素自身 fillMaxWidth 或由满宽子项撑满且绘制前有水平 padding，目标丢掉这段留白或写成同节点 width('100%') 加同轴 margin 时也适用。

## 适用情境

适用于沉浸式标题、带背景的条形组件、行内距与行外分隔线，以及将 Material3 标题、导航与操作槽拆成 ArkUI Row 的布局。 本规则也用于 modifier 在外层、着色和形状由内部包装组件追加的满宽卡片与按钮。

## 例外与边界

- 源背景已经覆盖内距区域时可在目标同节点保持。系统栏避让已由上层消费时，只用当前剩余量。
- 分隔线本来缩进、标题居中或使用非默认导航与操作槽时，按源布局给出的实际边界和各侧空白。

## 原因

Compose 修饰链会改变内距与绘制的边界。TopAppBar 的标题位置还来自宿主测量，误将起始槽 inset 应用到末端会把操作向内推。 有界父中的满幅百分比已经占用父内容轴，同轴 margin 会额外占空间，卡片右边可能贴屏或被裁。

## 做法

1. 沿源修饰链和包装组件收到的 modifier 找到 padding 相对 background、clip、形状的位置，绘制在内侧时分成外留白盒和内绘制盒。看到 fillMaxWidth 或被满宽子项撑满、且目标少了水平留白或同节点用满幅加 margin 时，在有界外层写源两侧 padding，内层以 width('100%') 填剩余并承担实际背景、裁切和按钮热区。
2. 确须把留白写作绘制节点 margin 且父宽是已定的百分比基准时，API 10 起宽设 `calc(100% - ${totalVp}vp)`，totalVp 为两侧 margin 的 vp 合计，保留两边各自的值。低版本或两侧可能耗尽可用宽时采用有界包装层或已量出并下限为零的宽。
3. 沉浸标题先设含顶部 inset 的 minHeight 再避让时，内层最小高为原 minHeight 减剩余顶部 inset 并下限为零，外层保留该避让。独立叠层可将剩余量并入原 translate。
4. 只有源 Row 逐行缩进且分隔线为行外全宽兄弟时，在对应行设置内距，分隔线继续全宽，顶部不补源未提供的空隙。
5. 重建 Material3 TopAppBar 时，把起始定位、标题槽内距与独立操作槽分别算入实际边界。核过的默认起始对齐单行款无导航时，标题起始净留白 16dp。有导航时从实际导航占位接标题槽内距。标题内嵌操作实测贴行末时，重建的全宽 Row 仅加逻辑 start，不给该操作补对称 end。源实际有末端或操作槽间距时保留各自边距。
6. 目标 API 12 起用 .padding({ start: LengthMetrics.vp(inset) }) 表达逻辑起始。较旧目标按布局方向将同一边距映射到 left 或 right。

## 可选检查

- 按源和目标的标题、操作图标边缘、背景与分隔线分别对照边界，明确内嵌操作和独立槽的端距。
- 自己写脚本只列本次同链 width('100%') 与同轴 margin 的候选，对照包装组件实际生效的 modifier 核两侧绘制与按钮热区。

来源支持：4 张卡 · 3 次迁移 · 2 个应用

## 来源（按需复核）

- [case-2280cf8a2bf7682ff26b](../../../store/cases/case-2280cf8a2bf7682ff26b/f21f8d2582fa9e731eaa95a1fdc6350d54167eb1f4656c7eda7ea18219ab8682.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`f21f8d2582fa9e731eaa95a1fdc6350d54167eb1f4656c7eda7ea18219ab8682`
- [case-3f2d00163103d808d9cb](../../../store/cases/case-3f2d00163103d808d9cb/5a72711810e70bc1782c66aafa6a85b92302c9ce3c18f2577855e9a80a25dd0e.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`5a72711810e70bc1782c66aafa6a85b92302c9ce3c18f2577855e9a80a25dd0e`
- [case-4b80089e571caa856066](../../../store/cases/case-4b80089e571caa856066/7e439fe620de090075289d2e0b27a9d9fbdc3c94604cc3d5e2326f84f0f786b3.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`7e439fe620de090075289d2e0b27a9d9fbdc3c94604cc3d5e2326f84f0f786b3`
- [case-83dafcc0eaba740bd9c0](../../../store/cases/case-83dafcc0eaba740bd9c0/63799a14d87533825a0449dd85653c66535fbb31296be482c5feada55b5522a6.json) · 结论：diagnosis, recommendation:6
  卡片版本：`63799a14d87533825a0449dd85653c66535fbb31296be482c5feada55b5522a6`
