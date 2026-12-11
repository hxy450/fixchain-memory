# 源下拉只由子滚动区传入时，把 Refresh 起手限制在真实内容内

ID：`lesson-61c14dc5b285bcad8971` · 版本：1

[本主题](index.md)

## 何时使用

源 SwipeRefresh、Modifier.pullRefresh 或 PullToRefreshBox 依赖子节点的嵌套滚动，标题、外层 padding 或短内容下的空白不在该节点内；目标 Refresh 或其 List、Scroll 已铺满这些区域，空白越过原边界也会下拉。

## 适用情境

用于从源布局写下拉起手范围，及在 ArkUI 实现这一范围。包括随行收高的列表、短的可滚正文，以及整块滚动区外还有留白的页面。

## 例外与边界

- 源另有手势入口或实际允许从全区起手时，按源的有效触摸范围；已有等效起手区域时沿用。
- 只有区外本就不需要该 Refresh 子树处理触摸时才用整棵子树的阻断；区外还有独立交互时让它位于拦截子树之外。

## 原因

Compose 这类刷新只处理子滚动链交出的拉动，ArkUI Refresh 还带自己的下拉手势。目标全幅包裹扩大起点后，用户从标题或空白下拉也会发请求，可能覆盖刚修改的数据。

## 做法

1. 从源实际发出嵌套滚动的节点确定起手边界，在规格写明该节点及它随内容收高、标题在外或 padding 位于 verticalScroll 之前的实际条件。源空态绕过刷新时沿用其独立分支。
2. 目标 Refresh 的外框更大时，给共享组件传 `canRefreshFrom(windowX, windowY)`，页面用 `getUIContext().getComponentUtils().getRectangleById(id)` 读取已挂载、已布局且无额外绘制变换的节点。列表取可见行矩形的并集，短正文取实际内容根，外置留白取滚动区扣除相应边距后的内框。
3. Stage API 20 起，在 Refresh 的 onTouchIntercept 对 TouchType.Down 的非空触点做边界判断，将 windowX、windowY 和内缩的 vp 值用 UIContext.vp2px 换为 px，对照同一窗口 getRectangleById(id) 返回的 windowOffset 和 size。区外无须该子树接触摸时返回 HitTestMode.BLOCK_DESCENDANTS，其余走 HitTestMode.Default。
4. Stage 低于 API 20，若布局允许，直接把 Refresh 的触摸框限定到真实滚动区，标题、外部留白和独立交互放在外面。只有 HitTestMode.None 的外框遇到仍可把滚动传给 Refresh 的子节点时，不能代替对子树的阻断。

## 可选检查

- 对改动页面从标题、行尾后的空白、外部内距和内容内分别下拉；只放行源允许的起手，且区内点击、正常滚动和区外的独立动作仍可用。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-ed4b443268c3668be5dd](../../../store/cases/case-ed4b443268c3668be5dd/770f0bf5dd2b9a686651fbdc70a0fe1bbfa977071fe3fc285ed006eb91cc5e86.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`770f0bf5dd2b9a686651fbdc70a0fe1bbfa977071fe3fc285ed006eb91cc5e86`
