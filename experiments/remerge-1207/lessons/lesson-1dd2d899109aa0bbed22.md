<!-- lesson-1dd2d899109aa0bbed22 · 由 lesson-92aee54a305ea0bde363 那组卡重新归并 · 新建 -->

# Compose Column 或 Row 省略交叉轴对齐且子项未撑满时，ArkUI 容器显式设 Start 或 Top

## 何时使用

源 Compose Column 未设 horizontalAlignment 或 Row 未设 verticalAlignment，目标相应 ArkUI 容器未设 alignItems，且有内容尺寸子项需要贴起始边或顶部时。

## 适用情境

源端文本只设 padding 或其他尺寸条件并保留默认起始对齐，或 Row 各子项高度不同且用默认贴顶。目标只设 TextAlign.Start、改了子项内部 .align()，或在缩小其他子项时显露容器的居中默认值。

## 例外与边界

- 源显式指定居中、尾端或对子项声明了独立对齐时，按源声明处理该容器或子项。
- 源 Text 主动铺满并 TextAlign.Center 时，保留满宽文字框及其内部居中。

## 原因

Compose 纵列默认横向 Start，横行默认纵向 Top。ArkUI 两个容器默认在交叉轴居中，所以只改文字框内的对齐无法改变内容尺寸子项在外层的位置。

## 做法

1. 看到未设对齐的源 Column 或 Row 和未设 alignItems 的目标时，先区分要移动子项外框还是只对齐框内文字。源用缺省外框对齐时，分别在 ArkUI Column 上写 alignItems(HorizontalAlign.Start)，在 Row 上写 alignItems(VerticalAlign.Top)。
2. 目标已约定整列中只有某些起始对齐文本填满列宽时，给这些文本 width('100%') 并设 textAlign(TextAlign.Start)，保留源 padding。按源显式 fillMaxWidth()+TextAlign.Center 的项维持满宽和文字居中。

来源支持：2 张卡 · 2 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Compose foundation-layout 1.0.0 与 foundation-layout-android 1.13.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 例外与边界 / 原因 / 做法第 1、2 步〕Compose Column 未设 horizontalAlignment 时用 Alignment.Start，Row 未设 verticalAlignment 时用 Alignment.Top。容器显式值或子项的 align 覆写对应对齐。
- 〔原因 / 做法第 1 步〕ArkUI Column 和 Row 未设 alignItems 时分别按 HorizontalAlign.Center 和 VerticalAlign.Center 摆放子项，显式 Start 和 Top 分别把内容尺寸子项放在起始端和顶部。
- 〔例外与边界 / 做法第 1、2 步〕Text.textAlign 只作用于文字框内的水平位置。父列有确定宽度时 Text.width('100%') 会让文字框占该宽度，文字的起始或居中对齐才在这个框内起作用。
