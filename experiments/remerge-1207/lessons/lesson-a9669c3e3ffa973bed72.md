<!-- lesson-a9669c3e3ffa973bed72 · 由 lesson-2e636699fa65aefd63f0 那组卡重新归并 · 新建 -->

# 定尺寸 FrameLayout 叠层的 match_parent 轴迁到 Stack 时，给覆盖层写满该轴并保留贴边位置

## 何时使用

把源端封面、缩略图等定尺寸卡片内的叠层条带或遮罩迁到 Stack 时。

## 适用情境

源 FrameLayout 在一条已定尺寸的轴上给覆盖层写 layout_width 或 layout_height = match_parent，另有布局重力或居中内容的配置。目标 Stack 已有尺寸，子层 Row 或 Column 只设另一轴和对齐，背景随内容收窄。

## 例外与边界

- 源覆盖层为 wrap_content 的轴保留按内容测量，固定尺寸轴保留源尺寸。
- 源有 padding 或覆盖层外边距时，百分比适用于等大的父内容区；先落实源端扣除内外距后的覆盖边界再填满该轴。

## 原因

源布局的 MATCH_PARENT 在已确定的轴上把子层量到可用边界。子层内容的对齐改变的是内容位置，无法给叠层背景补上尺寸。

## 做法

1. 看到源 FrameLayout 已定一轴、贴边子层该轴为 match_parent，而目标 Stack 的对应子层只写了对齐或另一个轴的尺寸时，在子层补这一轴的百分比尺寸。
2. Stack 已取得对应内容区大小时，match_parent 宽用 .width('100%')，match_parent 高用 .height('100%')。两轴各按源层的尺寸和边距约束落地。
3. 保留源层的贴边定位与内部对齐，例如底部条带仍贴底，水平 Row 的内容用 justifyContent(FlexAlign.Center) 居中。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 框架源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 做法第 1、2 步〕FrameLayout 以 MeasureSpec.EXACTLY 测量某一轴时，调用 measureChildWithMargins，MATCH_PARENT 子项在该轴的量法为 EXACTLY，尺寸等于父规格减该轴的 padding、子项 margin；WRAP_CONTENT 在该轴为 AT_MOST。
- 〔做法第 2 步〕ArkUI 通用 width(value: Length): T、height(value: Length): T 自 API 7 起可用，Length 传百分比时分别以父容器对应尺寸为基准，API 15 新重载也接受 LayoutPolicy。
- 〔做法第 3 步〕RowAttribute.justifyContent(value: FlexAlign): RowAttribute 自 API 8 起可用，FlexAlign.Center 将子组件在 Row 的水平主轴上居中；Stack 的 alignContent 决定容器内子层的摆放。
- 〔适用情境 / 原因〕有固定外框的 Stack 卡片中，底部 Row 只有高度、内距和水平居中而省略宽度时，真机上的有色背景跟随内容收窄。
