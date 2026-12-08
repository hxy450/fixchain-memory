<!-- lesson-b15fa6ca5cdcbe305048 · 由 lesson-a2f6a4ae9a72be740de6 那组卡重新归并 · 新建 -->

# 源大顶栏读连续 collapsedFraction 时，用滚动偏移驱动高度与外观，按源滚动消耗处理回拉

## 何时使用

把 Compose 大顶栏与滚动内容迁成 ArkUI List 或 Scroll 加页内顶栏时

## 适用情境

源 exitUntilCollapsedScrollBehavior 或同类联动用连续比例改高度、标题、背景和阴影，目标只用 onScrollIndex 的首项变化开关，或复制兄弟页的停顿式两档。

## 例外与边界

- 只有源端确实按离散阈值切换的样式项继续用该阈值。源端固定顶栏或完全由平台标题栏实现时无需生成页内折叠进度。

## 原因

可见索引代表布局中的条目，不能表达条目内的位移。滚动比例来自顶栏实际折叠距离，列表滚动连同惯性、回拉和短内容也会影响何时消耗该距离。

## 做法

1. 看到源端的连续高度偏移或 collapsedFraction、而目标仅按首行索引换状态时，记录展开与收起高度之差 D。源进度直接跟随内容总偏移时，在承载的 List 或 Scroll 上绑定 Scroller，用 onDidScroll（API 12 起）取 currentOffset().yOffset，按 clamp(yOffset / D, 0, 1) 算进度。D 为零时保持固定态。List 有估算误差且能提供各项真实主轴大小时传 childrenMainSize。
2. 源 exitUntilCollapsedScrollBehavior 在列表滚动之前收起顶栏时，用 API 12 起的 onWillScroll 维护已消耗距离。已核版本中向前一帧使未折叠顶栏的高度改变时吞掉该帧整个纵向量，已经折叠时交给列表。向后让列表先退到起点，未消费余量用于展开。程序化跳转初始化或恢复进度时单独同步状态，保留源端吸附与惯性。
3. 所有源端按进度变化的高度、字号、色值、阴影从同一进度算，保留源端的插值曲线及主题资源。源端按阈值切换的外观按原比较符保留。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Compose material3-android 1.4.0-alpha17、1.5.0-alpha08（Google Maven 源码包，另比对首末正式版）。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 2、3 步〕已核带有 ExitUntilCollapsedScrollBehavior 的 Material3 版本中，向前的 pre-scroll 只要使 heightOffset 改变就返回整帧纵向量，向后在 post-scroll 接收未被列表消费的余量后展开。TopAppBarState.collapsedFraction 在收起限位非零时为 heightOffset / heightOffsetLimit，零限位时为 0。
- 〔原因 / 做法第 1 步〕List 的 onScrollIndex 回调给出首尾与中间可见子项的索引。接口参数没有条目内的像素或 vp 偏移。
- 〔做法第 1 步〕滚动组件的 onDidScroll 自 API 12 起提供滚动回调。Scroller.currentOffset 自 API 11 起返回当前总偏移，OffsetResult 的 xOffset 和 yOffset 单位为 vp。未绑定 Scroller 时文档说明返回 undefined。
- 〔做法第 1 步〕List 的内容没有全部加载布局时，currentOffset 可能使用估算值。API 12 起传 childrenMainSize 可用各子项的主轴大小提高总偏移精度。
- 〔做法第 2 步〕API 12 起滚动组件的 onWillScroll 在滚动前接收本次偏移及状态，通过回调的返回值调整本次实际滚动量。 不带动画的 scrollEdge 和 scrollToIndex 不触发该回调。
