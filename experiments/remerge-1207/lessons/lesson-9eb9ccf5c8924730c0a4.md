<!-- lesson-9eb9ccf5c8924730c0a4 · 由 lesson-605038b091e03c26c005 那组卡重新归并 · 新建 -->

# 可滑动 LazyRow 或 LazyColumn 被写成静态排布时恢复滚动轴，SpaceEvenly 摘要行保留最小视口宽和恒在槽位

## 何时使用

规格提取和页面实现时，把默认可手势滚动的 Compose LazyRow、LazyColumn 转成 ArkUI 容器。

## 适用情境

源列表的滚动轴、排列或 item 内部显隐只写在 Compose 容器与 item 中，目标却用固定宽 Row、固定高 Column 或条件增删外层项，使溢出不可滚动或空槽从排布中消失。

## 例外与边界

- 源端 userScrollEnabled = false、反向排布或自定义滚动行为时，按源端保留手势门禁、顺序及程序滚动，避免套入默认方向分支。
- 源端在 item 外决定是否创建该项时，目标也按条件增删该项，恒在槽位只用于源 item 恒在的情况。
- 源为大量动态条目或依赖惰性列表能力时采用有界的 List，摘要行的 Scroll 加 Row 写法用于少量固定槽位。

## 原因

惰性列表在可用空间内按项排列，超出视口时仍可滚动，item 内部隐藏也不改变外层项目数。把它直接换成静态布局会丢失滚动轴或改变排列计数。

## 做法

1. 见源端 LazyRow 或 LazyColumn 允许手势滚动、目标只有静态 Row 或 Column 时，先恢复该轴。少量固定项用 Scroll().scrollable(ScrollDirection.Horizontal 或 Vertical) 包对应 Row 或 Column，大量或需惰性的条目用 List().listDirection(Axis.Horizontal 或 Vertical) 配惰性渲染。
2. 固定槽位的 LazyRow 同时写 fillMaxWidth 与 Arrangement.SpaceEvenly 时，Scroll 视口按源有效宽度和内边距设置。Row 用 justifyContent(FlexAlign.SpaceEvenly)，能够按实际视口解析百分比时设 constraintSize({ minWidth: '100%' }) 并让内容可自然增宽，若百分比取到别层宽度或布局固定在最小宽，则显式设 Row 宽为 max(有效视口宽, 槽位所需宽度之和)。
3. 源端 item 恒建而内部 AnimatedVisibility 控制显隐时，保留对应 Row 子容器，退出动画结束后让隐藏内容脱离测量，槽位剩余宽为 0。显隐在 item 外时按条件增删整个槽位。
4. 对源端无可见滚动条的分支把 Scroll 或 List 的 scrollBar 设为 BarState.Off。用窄宽、大字号和宽视口分别核对横滑、宽处均分以及隐藏项对间隙的影响。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Compose Foundation 与 foundation-layout 1.0.0、1.8.1、1.13.1，animation 1.8.2、1.13.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 例外与边界 / 做法第 1 步〕Compose LazyRow、LazyColumn 分别将 LazyList 的 isVertical 传为 false、true。Foundation 1.8.1 和 1.13.1 中未设 userScrollEnabled 时允许手势及无障碍滚动，设为 false 时仍可通过 LazyListState 程序滚动。
- 〔原因 / 做法第 2、3 步〕Compose LazyList 有主轴剩余空间时把已测量项的主轴尺寸交给 Arrangement。SpaceEvenly 的间距为 (可用长度减各项尺寸之和)/(项目数加一)，计入零尺寸项。溢出视口时 LazyList 逐项顺排并允许滚动。
- 〔例外与边界 / 做法第 3 步〕AnimatedVisibility 隐藏内部内容时，退出动画处理完会把该内容从组合中移除。定义在可见性内容 lambda 外面的 LazyList item 仍由列表的内容 DSL 声明。
- 〔标题 / 做法第 1 步〕ScrollAttribute.scrollable(value: ScrollDirection): ScrollAttribute 自 API 7 支持 Horizontal、Vertical，视口主轴小于内容时才能滚动。ListAttribute.listDirection(value: Axis): ListAttribute 自 API 7 支持 Axis.Horizontal、Axis.Vertical，List 的 LazyForEach 按屏幕可见范围及预加载设置创建子项。
- 〔做法第 2 步〕RowAttribute.justifyContent(value: FlexAlign): RowAttribute 自 API 8 支持 FlexAlign.SpaceEvenly，子项之间和首尾空隙相等。Row 默认不压缩未设置 flexShrink 的子项，未设宽时可以按子项测量。
- 〔做法第 2 步〕CommonMethod.constraintSize(value: ConstraintSizeOptions): T 自 API 7 可用，minWidth 是 Length，百分比取最近固定尺寸的祖先。文档在 width、maxWidth 缺省分支也列出了 width = minWidth，因此可滚动内容宽度仍取决于实际布局约束。
- 〔做法第 4 步〕ScrollAttribute.scrollBar(barState: BarState): ScrollAttribute 和 ListAttribute.scrollBar(value: BarState): ListAttribute 自 API 7 支持 BarState.Off 隐藏滚动条。Scroll 未设时取 Auto。
