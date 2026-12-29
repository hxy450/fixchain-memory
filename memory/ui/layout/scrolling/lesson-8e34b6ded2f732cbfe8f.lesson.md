# 源列表开启 fastScroll 时用 ScrollBar 组件绑定 Scroller 做可拖动滑块

ID：`lesson-8e34b6ded2f732cbfe8f` · 版本：1

[本主题](index.md)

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

## 来源（按需复核）

- [case-e5cf1757af22b70346c4](../../../../store/cases/case-e5cf1757af22b70346c4/d3e51cafd6846349833f77c0fb4c1123a7f998dc50399ba4725d2a69b59b4eee.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`d3e51cafd6846349833f77c0fb4c1123a7f998dc50399ba4725d2a69b59b4eee`
