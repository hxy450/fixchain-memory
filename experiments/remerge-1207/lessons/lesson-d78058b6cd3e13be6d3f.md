<!-- lesson-d78058b6cd3e13be6d3f · 由 lesson-bdc493f5950835f9bfcc 那组卡重新归并 · 新建 -->

# Compose Column 或 Row 省略交叉轴对齐时，ArkUI 显式设起始端或顶部

## 何时使用

把 Compose foundation 的 Column 或 Row 迁成同轴的 ArkUI 容器，源调用省略了 horizontalAlignment 或 verticalAlignment。

## 适用情境

目标容器比某个子项的交叉轴尺寸大，例如卡片或结果列表里的文本块。目标没写 alignItems，源端默认靠起始端或靠顶的子项变为居中。

## 例外与边界

- 源容器显式传入对齐时保留显式对齐；源子项另外用作用域的 align 或基线规则时单独实现覆写。
- 目标已用所需的容器对齐或等价子项约束时保留。

## 原因

Compose 与 ArkUI 在对应容器上使用不同的缺省交叉轴对齐。改变容器对齐会移动子项在容器中的位置。

## 做法

1. 确认源是未传 horizontalAlignment 的 Compose Column 或未传 verticalAlignment 的 Compose Row，且目标对应容器还用居中缺省值。用 Column.alignItems(HorizontalAlign.Start) 把子项放在水平逻辑起点，用 Row.alignItems(VerticalAlign.Top) 把子项放在垂直顶端。
2. 保留源端子项单独的 align 覆写。批量转换后写脚本列出源省略交叉轴参数且目标缺对应 alignItems 的同轴容器，只看脚本报出的映射位置。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Compose foundation-layout 1.0.0、foundation-layout-android 1.13.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 原因 / 例外与边界 / 做法第 1、2 步〕Compose foundation-layout 的 Column 未传 horizontalAlignment 时使用 Alignment.Start，Row 未传 verticalAlignment 时使用 Alignment.Top；子项 scope 的 align 优先于容器对齐。
- 〔标题 / 原因 / 做法第 1 步〕全局 ArkUI ColumnAttribute.alignItems(value: HorizontalAlign): ColumnAttribute 自 API 7 支持，未设置时水平居中，HorizontalAlign.Start 按布局语言方向的起始端放置子项。
- 〔标题 / 原因 / 做法第 1 步〕全局 ArkUI RowAttribute.alignItems(value: VerticalAlign): RowAttribute 自 API 7 支持，未设置时子项垂直居中，VerticalAlign.Top 使子项在容器顶端对齐。
- 〔例外与边界 / 做法第 2 步〕全局 ArkUI CommonMethod.alignSelf(value: ItemAlign): T 自 API 7 支持，直接位于 Row 或 Column 内的子组件设 alignSelf 时会覆写父容器的交叉轴对齐。
