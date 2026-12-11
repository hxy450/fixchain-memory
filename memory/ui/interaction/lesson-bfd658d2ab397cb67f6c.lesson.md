# 源 PullToRefreshBox 指示器覆盖正文时，按原包裹范围只动指示器

ID：`lesson-bfd658d2ab397cb67f6c` · 版本：1

[本主题](index.md)

## 何时使用

源用 M3 PullToRefreshBox，默认 Indicator 放在可滚正文之上。目标 Refresh 使用系统指示器、拖动时内容下移，或把共享外层拆成每个 Tab 一份。

## 适用情境

用于直接把 Compose 叠放式下拉刷新映射到 ArkUI 真实滚动宿主。源主动改指示器、阈值或挪动正文时沿原定义。

## 例外与边界

- 源或已交付目标本就让正文移动、只有定制指示器槽或每个 Tab 独立刷新时保留各自分支。相同开合、触发与内容定位已有等效实现时沿用。

## 原因

源只有指示器消费拉距，Refresh 可把拉距施加到整个内容层。直接替换会改变拖动时的内容原点、指示反馈与刷新状态的持有位置。

## 做法

1. 找到原 PullToRefreshBox 包裹的实际内容和它的刷新状态。目标与源共用同一外层，定制指示器与滚动内容保持兄弟层，避免已有默认 Refresh 移动正文。
2. API 12 起，使用 Refresh 自定义 builder 置空，在外层叠放绘制指示器。在标准 M3 分支将 pullDownRatio 设 0.5，用 refreshOffset(80) 绑定实际下拉阈值，并以 onOffsetChange 的 vp 驱动外层指示器。自定义 builder 生效时可用定边界的内盒固定正文相对位置，或仅在正文实测跟随同量位移时反向 translate({ y: -offset })。保持同一内容实例及其正常滚动。
3. Material3 1.4.0 未覆写的 Indicator 使用 40dp 圆、80dp 阈值、当前色板 surfaceContainerHigh 底与 onSurfaceVariant 指示色，拉动阶段用弧与箭头并按源张力变形，圆上沿为当前指示移动量减圆高。超过阈值后释放才开始刷新，已在刷新时显示旋转弧并复用同一状态。源调用明确指定 primary 等颜色时跟随其浅深资源，源改变阈值时同步目标刷新动作和可见指示的阈值。

## 可选检查

- 分别在未触发释放、已触发释放和刷新结束时检查正文第一行位置、指示器与源状态。若内容不足一屏也按需要触发，核手势会到达真实 Refresh。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-f0512caa793e1ad8016c](../../../store/cases/case-f0512caa793e1ad8016c/79d02279686f94bcea5a9985313b86d9688fe54b12a0ac5d08a82d3464ddb832.json) · 结论：diagnosis, recommendation:3, recommendation:5
  卡片版本：`79d02279686f94bcea5a9985313b86d9688fe54b12a0ac5d08a82d3464ddb832`
