# 源端“滚到边界再拉才切换”（嵌套滚动只取正文消费后的剩余位移）迁移时，按正文滚动器是否已在边界判定，不用屏幕固定触摸带

ID：`lesson-7ff9e3edfbf229ed10db` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，在阅读页、详情页实现上拉下一篇、下拉上一篇或拉到边界加载一类手势，并决定它与正文滚动如何分工时

## 适用情境

源端在可滚动正文上挂 nestedScroll 一类修饰（如自定义的 pullToLoad），其 NestedScrollConnection 只在 onPostScroll、onPostFling 收到正文滚动消费后剩下的量（onPostScroll 给剩余位移，onPostFling 给剩余速度）时累计拉动，正文已滚到顶或底、继续拉才触发；目标正文是 Scroll、List 或 Web，准备用 PanGesture、触摸带或覆盖层实现。

## 例外与边界

- 源端手势本就绑定在固定区域（屏幕边缘条带、独立把手、按钮），不经正文的嵌套滚动时，按源端区域实现

## 原因

源端的触发条件是“正文已到边界且手指仍在拉”，与手指落在屏幕哪一块无关；改成顶部、底部固定高度的触摸带后，从带内起手的普通滑动不再滚动正文，阅读中途就直接切到别的文章，带内的正文也滚不动。为降低手势冲突改用固定区域，等于换掉了源端的触发条件。

## 做法

1. 起手（TouchType.Down）时读正文滚动器的真实边界：到顶用 scroller.currentOffset().yOffset <= 0，到底用 scroller.isAtEnd()；Web 正文由外层 Scroll 承载时（Web 设 layoutMode(WebLayoutMode.FIT_CONTENT)；网页可能高于 7680 物理像素时还要在创建 Web 时指定 RenderMode.SYNC_RENDER，否则 Web 内部仍会出滚动条或白屏；网页里还要有 width=device-width 的 viewport meta 并让它生效（User-Agent 不含 Mobile 时 meta viewport 默认关闭，要设 metaViewport(true)），否则 Web 内部也会出滚动条）读外层滚动器，到底的判断可另在正文末尾放一个极小的标记节点，用 onVisibleAreaChange 按阈值数组（如 [0.0, 1.0]）在回调 (isExpanding, currentRatio) 里记录它是否可见；Web 不设 FIT_CONTENT、在自身内部滚动时，改用 WebviewController 的 getScrollOffset()（API 13 起）、getPageHeight() 与 Web 组件高度判边界。
2. 只有起手时已在对应边界、且纵向位移大于横向位移，才进入切换手势并累计拉动距离；否则不接管，触摸照常交给正文滚动。拉动阈值与松手判定照源端连接器的取值移植。
3. 确需改用固定区域或覆盖层时，作为与源端不同的差异登记并交决策，不以“降低手势冲突风险”为由直接交付。

## 可选检查

- 从文章开头在屏幕底部区域起手上滑，应只滚动正文；滚到页脚后再上拉才切到下一篇。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-e3890fc127178f7ced38](../../../store/cases/case-e3890fc127178f7ced38/425fde5e1cc68c72efe8d362cddcfe26f28056c61deeed70a132dbb1cd4a399b.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`425fde5e1cc68c72efe8d362cddcfe26f28056c61deeed70a132dbb1cd4a399b`
