# 源顶栏接 nestedScroll 折叠、吸附或变色时，保留滚动分配和栏盒度量

ID：`lesson-f9c5b10d15c83ac002bd` · 版本：4

[本主题](index.md)

## 何时使用

源顶栏有 exitUntilCollapsedScrollBehavior、collapsedFraction、主动 collapse 或按距离切标题、色板和图标。目标固定栏、只变色、用首行索引计折叠量、硬编码浅色端点，或规格因无同名现成件删掉几何。 Compose TopAppBar 绑定 enterAlwaysScrollBehavior 而规格写成可选、或目标沿用固定栏和统一高度时也适用。

## 适用情境

用于迁移同一滚动表面上的折叠标题栏。区分由总滚距驱动的效果、独立栏偏移、按阈值的样式和当前主题令牌。

## 例外与边界

- 源明确钉住顶栏或某个属性本来按阈值切换时，保留对应固定或分段行为。
- 源处理嵌套滚动、滑停吸附或栏与内容偏移各自变化时，使用独立的栏偏移状态，保留原事件阶段和边界。
- 源的两个主题确实共用同一颜色、或现有代码已实时取得等效端点时沿用。

## 原因

首可见行在行内滚动不变，独立栏偏移可与内容累计滚距不同。固定颜色也不会随主题更新。错误替换会出现尺寸跳变、不能展开、停在错误位置或深色栏仍用浅色。

## 做法

1. 看到固定高度、索引跳变或浅色常量时，从源行为和每个属性找出独立栏偏移、总滚距、阈值、展开收起端点和实际主题。带吸附或主动 collapse 的分支在规格保留几何和动效。 源 TopAppBar 接了 enterAlways 的 nestedScrollConnection 时，把双向预滚、停止吸附、重叠色和栏内外尺寸写入行为规格。
2. 单纵向容器以从顶部滚出的距离表现折叠时，取同一 List 或 Scroll 的 `Scroller.currentOffset().yOffset` 减展开基准。以同一 vp 单位除以展开和收起的正高度差，再钳到 0–1。
3. 在滚动回调里读该状态。API 12 起用 List 或 Scroll 各自的 `onDidScroll`，已有等效的 `onScroll` 可沿用。普通场景的回调参数是帧内量时用 scroller 取总偏移。
4. 按源高度差、字号、颜色和阴影的实际驱动量插值。源色取自 MaterialTheme.colorScheme 时，渲染期取同一份有效主题对象的实际数值令牌作为端点，分别匹配各自深浅色。源用 FastOutLinearInEasing 等曲线修饰某个属性时沿用它，按阈值的消费者也分别按原阈值切标题、底板与图标。
5. 需要保留嵌套滚动分配时，按源事件阶段单独维护并钳位栏偏移。API 12 起可用 onWillScroll 扣除栏消费量，List 的交互、惯性或 fling 路径也可用 onScrollFrameBegin 返回余量。源为 exitUntilCollapsed 或明确要求按可折叠距离分配时，向上让栏先消费剩余折叠量，向下按原顺序于内容到顶后给栏余量。源为 Material3 1.4.0 的普通正向 enterAlways 且 canScroll 允许时，把滚动量换成源坐标的向上为负、向下为正再加进 heightOffset 并钳位，栏位移发生变化的帧返回 0 给列表，否则透传目标回调原量。反向布局按实际 reverseLayout 分支保留预滚不吞量；用相同符号约定累计真实内容消费量得到 contentOffset，正向源后滚同时把该量加到栏偏移并钳位。
6. 走源 fling 衰减与中间态吸附，程序 collapse 动画驱动同一偏移。选用 onScrollFrameBegin 时，程序跳转、滚动条及越界回弹不会走相同的预滚回调，需要联动的入口单独更新栏状态。 Material3 1.4.0 未覆写 snap / fling 时先按源衰减，再按 collapsedFraction 小于 0.5 展开、至少 0.5 收起，已在端点的沿用。单行栏从实际 contentOffset 求 overlappedFraction，并用 > 0.01 切到当前浅深主题的 surfaceContainer，另一侧用 surface，源另设时取覆盖。标准 MotionScheme 的弹簧可用 curves.springMotion(2 * Math.PI / Math.sqrt(1600), 1.0)，其它 MotionScheme 取自身有效值。
7. 源取单行 M3 small TopAppBar 的已核标准 64dp 栏高时，状态栏余量放在栏外。水平边距和标题自身起边分别用 4dp。左侧实际有 48dp 导航按钮且无额外修饰时，标题文字起点为 56dp，空槽和显式高度按实得度量。

## 可选检查

- 首个可见行保持不变时将内容向前拖一小段再回拖，观察中间栏高和标题。源有吸附或连续颜色、阴影时，还核滑停和两个主题下的中间态。
- 展开和收起端点切换浅深主题，核中间态使用同一有效配色，并覆盖手势惯性及主动收起。

来源支持：6 张卡 · 4 次迁移 · 3 个应用

## 来源（按需复核）

- [case-4f627840679361f165a3](../../../store/cases/case-4f627840679361f165a3/8b0f7cc40d821777a77dc3bf68c6739f335039023414e9bcb04404d5b4ac02e8.json) · 结论：diagnosis, recommendation:4
  卡片版本：`8b0f7cc40d821777a77dc3bf68c6739f335039023414e9bcb04404d5b4ac02e8`
- [case-66f3c1649b7b5c4f38b5](../../../store/cases/case-66f3c1649b7b5c4f38b5/686410a72e498ff1fb1d9233686e5ebc690a444c3056d62bc78d50dbcb257140.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`686410a72e498ff1fb1d9233686e5ebc690a444c3056d62bc78d50dbcb257140`
- [case-6aada7248be5df4c858e](../../../store/cases/case-6aada7248be5df4c858e/eb4c6a08bda5e6a21daab9f96317d86d17a31b0e13dd75290cc3d6e6aa6e15f5.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`eb4c6a08bda5e6a21daab9f96317d86d17a31b0e13dd75290cc3d6e6aa6e15f5`
- [case-9058ac868b6feb3a04e0](../../../store/cases/case-9058ac868b6feb3a04e0/d8e013afe2706da7f1b19c1a0d603c05f971b4ebc0c4542f6fb5e8a956b3ebc4.json) · 结论：diagnosis, recommendation:3
  卡片版本：`d8e013afe2706da7f1b19c1a0d603c05f971b4ebc0c4542f6fb5e8a956b3ebc4`
- [case-b3c176b95cabcc03a434](../../../store/cases/case-b3c176b95cabcc03a434/acbf9ff15291867da7f28e180e80f8cb9c7277b41e553e0de94f4f92a056e637.json) · 结论：diagnosis, recommendation:2
  卡片版本：`acbf9ff15291867da7f28e180e80f8cb9c7277b41e553e0de94f4f92a056e637`
- [case-d9c2b75062eb57796ca2](../../../store/cases/case-d9c2b75062eb57796ca2/c0e0684d2567560ee8d44f49d9c8eb3a4d4b3cc9ba5d7380a8e25a3b0f7792e8.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`c0e0684d2567560ee8d44f49d9c8eb3a4d4b3cc9ba5d7380a8e25a3b0f7792e8`
