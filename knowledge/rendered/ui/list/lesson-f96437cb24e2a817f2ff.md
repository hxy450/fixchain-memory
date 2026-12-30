# 源网格在代码里按屏宽算列数、余宽平分到左右内边距时，按实测宽算同样内边距，不用 Flex 居中

## 何时使用

界面实现阶段，把固定单元的 RecyclerView 网格迁成 ArkUI 换行布局、决定整行在容器内的水平位置时

## 适用情境

网格单元尺寸固定，列数与左右内边距不在 XML 里，而由 Fragment/ViewDelegate 代码按屏宽计算（设 spanCount 并 updatePadding）；目标准备用 Flex wrap 一类换行容器承载。

## 原因

只读单元 XML 看不到整行怎么摆：换行容器默认从起始边排，余宽全留在一侧；改用主轴居中又会让不满的末行也居中，而源端靠两侧内边距居中时末行仍靠左。

## 做法

1. 迁网格前，除单元 XML 外读持有该 RecyclerView 的 Fragment/ViewDelegate，取列数、LayoutManager 与 updatePadding 的计算式。
2. 源端是“列数＝可用宽整除单元整宽（单元宽加两侧间距）、左右内边距各为余宽一半”时，目标按实测容器宽 W 取 n=floor(W/单元整宽)、左右 padding=(W−n×单元整宽)/2，行内保持起始对齐：整行居中、末行靠左。
3. 不用 Flex 的 justifyContent: FlexAlign.Center 代替两侧内边距，它会把不满的末行也居中。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 recyclerview 1.0.0、1.4.0。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 2 步〕纵向 GridLayoutManager 把 (RecyclerView 宽 − paddingLeft − paddingRight) 均分成 spanCount 格（除不尽的像素逐格分摊），子项从所在格的起始边摆放，固定宽的子项不拉伸；不满的末行从第一格排起，LTR 下靠左、RTL 下靠右
- 〔原因〕Flex(value?: FlexOptions) 的默认值：direction 为 FlexDirection.Row，wrap 为 FlexWrap.NoWrap（不换行），justifyContent 为 FlexAlign.Start，alignItems 为 ItemAlign.Start；换行要写 wrap: FlexWrap.Wrap
- 〔原因 / 做法第 3 步〕Flex 设 wrap: FlexWrap.Wrap 时，justifyContent 按每一行分别分配该行的主轴余量（文档“内容对齐”示例图里 SpaceBetween 的两行各自两端对齐）；设 FlexAlign.Center 时各行按本行子组件总长单独居中，子组件较少的末行落在中间，不与上一行起始边对齐
- 〔做法第 2 步〕Flex 主轴不设长度时默认撑满父容器（含设了 position 的子组件时不撑满）；Column、Row 主轴不设长度时跟随子节点大小
- 〔做法第 2 步〕取组件实测宽可用 onSizeChange(event: SizeChangeCallback)（自 API 12，回调 (oldValue: SizeOptions, newValue: SizeOptions)，newValue.width 为 Length）或 onAreaChange（自 API 8，newValue.width 单位 vp）；两者只在布局变化时回调，文档注明 onSizeChange 给的尺寸因计算精度可能与真实物理尺寸有差异、也可能与设置的宽高不同
- 〔做法第 2 步〕padding 算在组件宽度之内：内容区（子组件的布局范围）是组件宽减去 border 和 padding；子组件的布局边界是组件区域加 margin，左右 margin 要计入单元整宽
- 〔做法第 2 步〕Flex 的 space: {main: LengthMetrics.vp(n)}（自 API 12，LengthMetrics 从 @kit.ArkUI 导入，默认 0）只加在主轴相邻子组件之间，行首行尾没有，与每个单元两侧各留 margin 的总宽不同
- 〔做法第 2 步〕ArkUI 默认对组件边界做像素取整（自 API 12 各方向未另设 pixelRound 时按四舍五入），取整后的尺寸还与组件位置有关，设了相同宽高的组件最终像素宽高可能不同
