<!-- lesson-c7cdbcf75cd7d56a5c4e · 由 lesson-4e9507a2a793c5583aa8 那组卡重新归并 · 新建 -->

# 源布局只把一个子项贴父边时，在目标定位该子项并保留兄弟项的对齐

## 何时使用

源一个子项在 RelativeLayout 写 layout_alignParentTop，或在定尺寸叠层中以 gravity 与 margin 把浮动按钮贴父容器底角，目标组件套用了整行居中或仅给按钮内容设置 align。

## 适用情境

父边锚定属于这个子项的位置。Android 行内封面可单独贴顶，叠层按钮可独立贴底角。目标 Row/Stack 中的其他内容仍按源布局占位和对齐。

## 例外与边界

- 源属性作用于所有子项或为源容器整体对齐时，把对齐设在父容器。
- 目标 RelativeContainer 中子项已有 alignRules 时，把父边关系写进 alignRules，绝对定位属性在这种情况下不生效。

## 原因

Android 子布局参数锚定组件本体，ArkUI 的普通通用 align 对齐其绘制内容或子内容；改父容器的统一对齐还会一起挪动本来不该改变的兄弟项。

## 做法

1. 源只有某个子项对齐父顶边、目标是内容定高 Row 时，对这个直接子项设 .alignSelf(ItemAlign.Start) 并保留源 top margin，其余兄弟照各自的规则布局。
2. 源浮动按钮锚在父容器物理右下、目标有明确宽高的叠层宿主且 API 12 或更高时，用 .position({ right: 源右距, bottom: 源底距 }) 锚定子项。源端要求跟随方向时，LTR 取右边距、RTL 取左边距，并保留同一底距。
3. API 12 以下的独立浮动层使用定尺寸 Stack，通过 alignContent(Alignment.BottomEnd) 表达逻辑尾端的底角，固定物理右下时按当前布局方向在 BottomEnd 与 BottomStart 间选对应物理右边的值，按钮保留源边距，其他内容维持原有布局层。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 框架源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔何时使用 / 做法第 1 步〕RelativeLayout 的子项启用 ALIGN_PARENT_TOP 时，applyVerticalSizeRules 在该子项上把 mTop 设为父 paddingTop 加该项 topMargin。
- 〔适用情境 / 做法第 2、3 步〕FrameLayout 子项的 layout_gravity 选择父内可用矩形的边，RIGHT 与 BOTTOM 分支会从相应边减子项测量尺寸和该边 margin，水平 gravity 经布局方向解析后应用。
- 〔原因 / 例外与边界〕ArkUI 通用 align(value: Alignment): T 在 Stack 上与 alignContent 效果一致，作用于 Stack 子项的对齐，而普通组件用它对齐自身绘制区域内的内容。
- 〔做法第 1 步〕ArkUI 自 API 7 起 alignSelf(value: ItemAlign): T 可覆盖 Row 的单个直接子项交叉轴对齐，ItemAlign.Start=1 对应水平 Row 的顶边。
- 〔做法第 2 步 / 例外与边界〕ArkUI position(value: Position | Edges | LocalizedEdges): T 会在尺寸测量后绝对定位，API 12 起 Edges 可用 right/left 与 bottom 指定相应父内容边距，Row、Column、Flex 中绝对定位子项不占位，RelativeContainer 中子项设置 alignRules 时 position 不生效，直接父没有固定宽高时参考首个固定宽高祖先。
- 〔做法第 3 步〕ArkUI Stack 自 API 7 起提供 alignContent(value: Alignment): StackAttribute，默认居中（没有另设 alignContent 时），Alignment.BottomEnd、Alignment.BottomStart 分别使子项对齐至底部尾端和底部首端。
