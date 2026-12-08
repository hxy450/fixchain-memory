<!-- lesson-f82bc43f0f69ead3e6a8 · 由 lesson-caa043fb95ff63e321e2 那组卡重新归并 · 新建 -->

# LazyRow／LazyColumn 的固定 slot 用同轴滚动承载，SpaceEvenly 留足视口，显隐留在 item 内

## 何时使用

规格提取或界面实现阶段，把可以沿主轴滚动的 Compose LazyRow／LazyColumn 映射为 ArkUI 行列时。

## 适用情境

源惰性容器按视口填满主轴并用分布式排列，且仍允许长内容溢出滚动。固定 item 内的 AnimatedVisibility 控制内容显隐，空项继续参与排列。目标规格或代码把它展平为静态 Row／Column，或在容器内直接用 if 删掉源端仍声明的项。

## 例外与边界

- 源端条件包住 item 声明时，条件为假就不创建这一项。
- 数据驱动、项多且依赖惰性加载的列表用同轴 List 和逐项数据源，本条的 Scroll + 行列写法限少量固定槽位。
- 目标已能同轴滚动并保持源端项与内容的条件层级时保留。

## 原因

静态行列没有滚动视口。分布式排列按参与布局的子项数分配主轴余量，删除条件项的整个容器会一并删除它的间距位置。

## 做法

1. 遇到源 LazyRow／LazyColumn 被写成静态行列，或每个固定 item 内的显隐被提到项外时，先在规格写清主轴、视口及排列，再照源端 item 的声明层级创建节点。
2. 少量横向固定项用 Scroll().scrollable(ScrollDirection.Horizontal) 包 Row，纵向用 Scroll().scrollable(ScrollDirection.Vertical) 包 Column，并让 Scroll 的主轴尺寸受视口约束。源端填满主轴且用 SpaceEvenly、SpaceAround 或 SpaceBetween 时，在有确定视口的布局中用内层 constraintSize({ minWidth: '100%' }) 或纵向的 minHeight 保证至少铺满视口，再用对应的 FlexAlign，内层主轴保留内容测量以便溢出能滚动。
3. 源端保留 item、只在 item 内写 AnimatedVisibility 时，常建一层对应的槽位，显隐只作用于内容，空槽的主轴尺寸收为 0 且不额外给空槽加主轴间距或 padding。源条件包住 item 声明时才让对应槽位随条件增删。
4. 纵向有剩余空间且源横滑条按内容定高时，让 Scroll 的交叉轴高度等于最高项加垂直留白。

## 可选检查

- 有设备时，分别用内容放得下、窄视口或大字号导致溢出，以及中间一项隐藏三种状态核对排列和滚动。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 foundation-android 1.5.0、1.8.1、1.13.1；foundation-layout-android 1.5.0、1.8.1、1.13.1；animation-android 1.8.1、1.13.1（Google Maven 源码包）。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 原因 / 做法第 1、2、3 步〕Compose LazyRow、LazyColumn 按各自主轴滚动。有主轴余量时，LazyList 按每个已声明项的测量尺寸调用 Arrangement，SpaceEvenly 用项数加一来均分余量，SpaceAround 的两侧间距各为项间距的一半，SpaceBetween 只分配项间距。主轴填满后按项尺寸与原间距顺序布置。
- 〔适用情境 / 例外与边界 / 做法第 1、3 步〕LazyListScope.item 注册的是列表项，item 内容里的 AnimatedVisibility 退出动画完成后移除自己的内容，仍经 item 注册的零尺寸项参与 LazyList 的位置计算。条件包住 item 声明时，条件为假不会注册该项。
- 〔适用情境 / 例外与边界 / 做法第 1、2 步〕全局 Scroll 可有一个子组件，scrollable(value: ScrollDirection): ScrollAttribute 自 API 7 支持 Horizontal 和 Vertical。未写方向时 Scroll 竖直滚动；选定主轴上内容大于视口才有可滚距离。
- 〔原因 / 做法第 2、3 步〕RowAttribute.justifyContent(value: FlexAlign): RowAttribute 与 ColumnAttribute.justifyContent(value: FlexAlign): ColumnAttribute 自 API 8 可用，两者主轴未设尺寸时随子项测量。FlexAlign.SpaceEvenly 的项间和两端间距相等，SpaceAround 的两端各为项间距一半，SpaceBetween 贴主轴两端。Row 自 API 9 在这三种排列下忽略 space，Column 在这三种排列下的 space 也不生效。
- 〔做法第 2 步〕全局通用属性 constraintSize(value: ConstraintSizeOptions): T 自 API 7 支持以 minWidth／minHeight 指定尺寸下限。未写对应宽高和上限时仍按组件自身逻辑布局，百分比尺寸参照最近有固定大小的祖先节点。
- 〔例外与边界 / 做法第 1 步〕全局 ListAttribute.listDirection(value: Axis): ListAttribute 自 API 7 接受 Axis.Horizontal／Axis.Vertical。List 子组件可以通过 LazyForEach 按需生成 ListItem；Scroll 仅支持一个直接子组件。
- 〔做法第 4 步〕横向 Scroll 的 height 当作交叉轴约束。尺寸说明提供的 width／height 取 auto 随内容测量的行为只适用于 Row、Column、RelativeContainer。
