# 源列表开启 fastScroll 时用 ScrollBar 组件绑定 Scroller 做可拖动滑块

## 何时使用

规格提取与界面实现阶段，转换带快速滚动滑块的列表时

## 适用情境

源端 RecyclerView 或 ListView 声明 app:fastScrollEnabled="true" 或 android:fastScrollEnabled="true"，带自定义 thumb/track drawable（常同时把 scrollbarSize 设为 0）；目标是绑定 Scroller 的 ArkUI List。

## 原因

List 的 scrollBar 属性只给系统滚动条；只设 BarState.Off 或登记“无对应能力”会丢掉拖动定位，长列表只能反复滑动。ArkUI 另有独立的 ScrollBar 组件（API 8+）可经 Scroller 绑定列表，子组件就是自定义滑块。

## 做法

1. List 传 Scroller，与 List 同层叠放 ScrollBar({ scroller, direction: ScrollBarDirection.Vertical, state: BarState.Auto })：单个子组件作滑块（宽、色、圆角取源 thumb drawable），ScrollBar 自身背景取源 track drawable，并给 ScrollBar 设主轴高度。List 自带滚动条另按源端 scrollbars/scrollbarSize 设置（0dp 时 BarState.Off）。
2. 规格作者读不到 SDK 声明时只写源端行为（快速滚动、滑块与轨道外观、可拖动定位），不写“ArkUI 无等价接口”或“接受平台默认”。
3. 确需手写可拖动滑块时，PanGesture 的 event.offsetY 是相对手指按下点的偏移：onActionStart 记下滑块当时位置，拖动中用起点加偏移换算；拖动期间不让显隐定时器移除滑块。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 框架源码 AOSP android-16.0.0_r1；平台资源 android-36；androidx.recyclerview 1.2.1、1.4.0。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕RecyclerView 声明 app:fastScrollEnabled="true" 时必须同时给出纵向和横向的 thumb、track 共四个 drawable，缺任意一个在初始化时抛 IllegalArgumentException；只有纵向滚动的列表也一样。
- 〔做法第 1 步〕RecyclerView 快速滚动条的纵向滑块和轨道宽度都取 max(fastscroll_default_thickness, drawable 固有宽度)；应用没有以同名 dimen 覆盖时 fastscroll_default_thickness 为 8dp（各屏幕配置相同）、fastscroll_margin 为 0dp。
- 〔做法第 1 步〕RecyclerView 快速滚动条的纵向滑块高度不取 drawable 高度，而是 min(可视高度, 可视高度² ÷ 内容总高度)，随内容变长而变短；只有内容高于可视区、且列表高度不小于 fastscroll_minimum_range（应用没有以同名 dimen 覆盖时 50dp）时才出现。
- 〔做法第 1 步〕RecyclerView 快速滚动条滚动时出现，停下 1500ms（拖动松手后 1200ms）开始淡出；只有在它可见时按在滑块矩形内才开始拖动，点轨道空白处不跳转。
- 〔适用情境〕框架 ListView 的 fastScrollEnabled 滑块只在总条数 ÷ 可见条数（整数除法）≥ 4 时出现（开了 fastScrollAlwaysVisible 则常驻），1500ms 无操作后隐藏。
- 〔做法第 1 步〕框架 ListView 快速滚动滑块大小固定、不随内容长度变：由 thumb drawable 的固有尺寸决定，且不小于快速滚动样式的 thumbMinWidth、thumbMinHeight（应用没有另设时，Material 的快速滚动样式两者都是 0dp）。Material 主题（AppCompat、MaterialComponents 主题在 API 21 起也继承它）在应用没有另设 fastScrollTrackDrawable 时带 track drawable：有 track 时，在滑块所在那一竖条的任意高度按下都能开始拖动；应用把 fastScrollTrackDrawable 设为 @null 时须按在滑块上，纵向可按范围至少 48dp。不论有没有 track，横向可按宽度都至少 48dp。
- 〔做法第 1 步〕ScrollBar(value: ScrollBarOptions)（API 8+）：ScrollBarOptions 为 scroller: Scroller、direction?: ScrollBarDirection（默认 Vertical）、state?: BarState（默认 Auto）；只能有一个子组件，子组件即自定义滑块并随绑定组件的滚动位置移动，API 12 起没有子组件时显示默认样式。
- 〔做法第 1 步〕ScrollBar 经同一个 Scroller 与可滚动组件（List、Grid、Scroll、WaterFlow、ArcList）绑定，两者方向相同才联动；一个 ScrollBar 只能绑定一个可滚动组件，同一个 Scroller 不能控制多个容器组件。
- 〔做法第 1 步〕ScrollBar 主轴方向不设大小时取父组件布局约束的 maxSize；父组件里有可滚动组件时该值可能为无穷大。
- 〔做法第 1 步〕ScrollBar 的显隐由 state 控制，组件内部靠调整 opacity 实现，对 ScrollBar 设 opacity 属性不生效；BarState.Auto 为触摸时显示、2s 后消失。
- 〔做法第 1 步〕List 没设 scrollBar 时 API 10 起默认 BarState.Auto（API 9 及以下默认 Off），系统滚动条与叠放的 ScrollBar 是两套。
- 〔做法第 3 步〕PanGesture 回调里 GestureEvent.offsetY 是相对手指按下点的累计偏移，单位 vp，向下为正；手指滑过 distance（默认 5vp，手写笔 8vp）后手势才触发。
