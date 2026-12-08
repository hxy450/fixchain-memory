<!-- lesson-e753e6cf3f4b0e2b4ad9 · 由 lesson-7b19b801e0f21481d1d6 那组卡重新归并 · 新建 -->

# Compose 顶栏采用 exitUntilCollapsed 时，用滚动先后次序和同一高度状态实现折叠

## 何时使用

为 Compose 滚动联动顶栏写映射或实现 ArkUI 自绘顶栏时。

## 适用情境

源 Scaffold 的大标题顶栏使用 exitUntilCollapsedScrollBehavior，并可能从调用点显式动画修改 heightOffset。目标 NavDestination 的页内顶栏只设固定高度或滚动变色，垂直内容由 List 或 Scroll 承载。

## 例外与边界

- 源端使用固定顶栏、pinnedScrollBehavior，或该分支明确关闭滚动联动时，保留该分支的外观和滚动行为。
- Scroll 只在主轴内容大于视口时产生普通滚动。源端即使内容短也允许拖动顶栏时，这一路径需要额外保留独立手势入口，不能只靠不产生滚动的 Scroll 回调。

## 原因

顶栏折叠改变的是可占用高度、滚动量的消费顺序和标题过渡。只按滚动量变色会丢失整个几何状态，程序折叠和吸附也失去共同目标。

## 做法

1. 看到源顶栏用 exitUntilCollapsedScrollBehavior、目标是定高或只变色时，在 NavDestination 内容中复用一个共享自绘顶栏，保留源端展开和收起高度、标题槽与滚动联动。写规格时把折叠列为实现项。确实做不到的具体路径连同已读出处和可见影响登记为 proposed 平台差异。
2. 用限定在展开、收起两端之间的同一高度偏移驱动顶栏高度、标题及折叠比例。API 9 起在纵向 List 或 Scroll 的 onScrollFrameBegin 中分配位移，向末端时先扣除顶栏折叠用掉的量，把剩余量写入 offsetRemain。向起始端时先扣除内容到顶所需的量，把这段带方向的位移交给内容，剩余量用于展开顶栏。
3. 保留触发于滚动惯性的逐帧联动。源有吸附配置时，用 onScrollStop 给中间态执行与源配置对应的吸附。源有显式 collapse() 或程序滚动前需折叠时，直接在同一高度状态安排动画并接上原调用点。
4. 源端以折叠比例从共用主题的 surface 插值到 surfaceContainer 时，每次渲染从当前主题令牌读取数值端点，并按源曲线求颜色。共享件或主题未就绪时登记有负责方的前向引用，页面消费已就绪的共享件。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Google Maven Compose Material 3 源码包 1.0.0、1.4.0、1.5.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 例外与边界 / 做法第 1、2 步〕Compose Material 3 的 exitUntilCollapsedScrollBehavior 在允许滚动时先预消费向折叠方向的 Y 位移并夹紧 heightOffset，展开阶段使用内容滚动后留下的反向可用余量。固定的 pinnedScrollBehavior 不改顶栏高度。
- 〔做法第 2、3 步〕在已核的 Compose Material 3 1.0.0、1.4.0、1.5.0 中，TopAppBarState.collapsedFraction 由当前偏移和折叠极限计算。提供 flingAnimationSpec 并有可用速度时 settleAppBar 可继续衰减运动，提供 snapAnimationSpec 且仍在中间时按比例向展开端或折叠端吸附。
- 〔例外与边界 / 做法第 2 步〕纵向 Scroll 的普通滚动以主轴内容大于其视口为前提。List/Scroll 的声明式 onScrollFrameBegin 自 API 9 提供，手动滚动、惯性滚动与 Scroller.fling 可触发。其他滚动控制接口、越界回弹、拖动滚动条不触发。
- 〔做法第 2 步〕本机 SDK 上 ListAttribute.onScrollFrameBegin(event: OnScrollFrameBeginCallback): ListAttribute 与 ScrollAttribute.onScrollFrameBegin(event: OnScrollFrameBeginCallback): ScrollAttribute 使用 (offset: number, state: ScrollState) => OnScrollFrameBeginHandlerResult，传入本帧预计滚动量，按返回的 offsetRemain: number 滚动，单位 vp。该具名回调和结果类型为 API 18 的匿名对象规范化。
- 〔做法第 3 步〕List 的 onScrollStop(event: () => void): ListAttribute 自 API 7 提供，Scroll 的 onScrollStop(event: VoidCallback): ScrollAttribute 自 API 9 提供。用户拖动或滚动条拖动产生的滚动停止、带动画的 Scroller 滚动结束时可收到回调。
- 〔做法第 4 步〕Compose Material 3 1.5.0 的大型双行顶栏把 collapsedFraction 传给 TopAppBarColors.containerColor，后者以 FastOutLinearInEasing 调整比例，在当前 containerColor 与 scrolledContainerColor 之间插值，具体端点可由调用点提供。
