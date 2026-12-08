<!-- lesson-52c8beaaef61ced0b5c1 · 由 lesson-29b42ac7502c0f284b9a 那组卡重新归并 · 新建 -->

# Compose 滚动容器无滚动条修饰符或自绘滑块时，关闭 ArkUI 系统条并保留自绘滑块的几何与淡入淡出

## 何时使用

界面实现阶段迁移 Compose 列表、滚动列、滚动行或惰性网格，确定 List、Scroll、Grid 的滚动条时。

## 适用情境

源端 Android Compose 的 Lazy 列表、Modifier.verticalScroll/horizontalScroll 或惰性网格没有绘制滚动条，或 Lazy 列表的修饰符按可见项绘制滑块。目标滚动容器出现系统滚动条，或遗漏源端自绘滑块。

## 例外与边界

- 源端显式使用平台 View 滚动条、第三方滚动条或另一套绘制公式时，保留其自己的显示行为与数据口径。
- 目标已经关闭系统条且源端无滚动条，或目标已有与源端一致的自绘滑块时，保留现有实现。

## 原因

Compose 的滚动修饰符提供滚动行为和状态，条形指示器由额外绘制生成。ArkUI 滚动容器会按系统默认或显式 BarState 显示自己的条，无法承接修饰符对滑块位置、尺寸和透明度的计算。

## 做法

1. 源端只有 Lazy 列表、惰性网格或 verticalScroll/horizontalScroll 且找不到额外的条形绘制时，在目标 List、Grid、Scroll 省略该属性或设置 Auto/On 时显式写 scrollBar(BarState.Off)。源端 Lazy 列表有按项数画滑块的修饰符且目标只用了系统条或丢了滑块时，关闭系统条后接第 2、3 步。
2. 把自绘滑块做成共享叠层，按源修饰符的滚动方向、边缘、宽度、总项数与可见项公式计算位置和长度。按源式处理空列表与列表不够滚动的情况。色值沿用源修饰符显式颜色或当前主题角色，浅色和深色分别取对应资源。
3. 目标为 List 且滑块只依赖索引时，用 onScrollIndex 取首尾可见项，结合当前总项数更新几何，用 onScrollStart 和 onScrollStop 驱动源端淡入淡出。源端逐行计数而目标用了 ListItemGroup 时，Stage API 12 起用 onScrollVisibleContentChange 的组号与组内项号折算回原行序号，清空时以数据项数为准。

## 可选检查

- 自己写脚本批量筛出 Compose 滚动节点对应的 ArkUI 容器中显式 Auto/On、未设 scrollBar 或只有 Off 的可疑点，只核报出的源端装饰分支。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 androidx.compose.foundation:foundation 1.0.0、foundation-android 1.12.0 / 1.13.1（Google Maven 源码包）；未用安卓框架源码或平台资源。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 原因 / 做法第 1 步〕Android Compose Foundation 1.0.0 与 1.13.1 的 LazyColumn、LazyRow 及 Modifier.verticalScroll/horizontalScroll 提供布局、滚动和相关状态，未附加绘制修饰符或独立滚动条时不会画出滚动条；1.12.0、1.13.1 中提供的 ScrollIndicatorState 本身只是指示器测量状态。
- 〔适用情境 / 做法第 1 步〕Android Compose Foundation 1.12.0、1.13.1 的 LazyVerticalGrid 和 LazyHorizontalGrid 经 LazyGrid 建立对应方向的布局和滚动区域，未额外挂接滚动条绘制时容器自身没有可见的滚动条。
- 〔适用情境 / 原因 / 例外与边界 / 做法第 1 步〕ArkUI ListAttribute.scrollBar(value: BarState): ListAttribute、GridAttribute.scrollBar(value: BarState): GridAttribute 自 API 7 起可用，未设置时 API 9 及以下为 Off、API 10 起为 Auto；ScrollAttribute.scrollBar(barState: BarState): ScrollAttribute 同自 API 7 起可用，默认 Auto。
- 〔原因 / 做法第 1、2 步〕ArkUI BarState 自 API 7 起提供 Off、Auto、On，分别对应不显示滚动条、按需显示、常驻显示；关闭系统条控制的是可见性，不改变列表或滚动容器的滚动能力。
- 〔做法第 2 步〕ArkUI Stack 可对齐自绘滑块与滚动容器；同一 Stack 内兄弟的 zIndex(value: number): T（API 7 起）值较大时覆盖值较小的组件，跨容器的 zIndex 不改变层级。
- 〔做法第 3 步〕ListAttribute.onScrollIndex(event: (start: number, end: number, center: number) => void): ListAttribute 自 API 7 起提供首尾可见子组件索引，在初始化与索引变化时回调，center 从 API 10 起在 Stage 模型提供；ListItemGroup 整组只占一个索引，弹簧越界及回弹阶段不会触发索引回调。
- 〔做法第 3 步〕ListAttribute.onScrollStart(event: () => void): ListAttribute 自 API 9 起报告滑动开始，onScrollStop(event: () => void): ListAttribute 自 API 7 起报告滑动停止；手势开始后即使已经松手也要等列表实际停止才回调停止，Scroller 发起带动画滚动时按动画开始与结束回调。
- 〔例外与边界 / 做法第 3 步〕Stage 模型的 ListAttribute.onScrollVisibleContentChange(handler: OnScrollVisibleContentChangeCallback): ListAttribute 自 API 12 起报告首尾可见内容，回调类型为 (start: VisibleListContentInfo, end: VisibleListContentInfo) => void，组内项可从组索引 index、区域 itemGroupArea 与组内索引 itemIndexInGroup 区分；从有内容变为空列表时，API 26 以前回调保留上次索引，API 26 起（超出本机 SDK 的 API 23）报 index = -1 并清空组字段。
