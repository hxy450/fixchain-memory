# 源端底栏等随子页滚动显隐、目标自绘栏时，每个纵向滚动容器挂 onDidScroll 上报

ID：`lesson-d6a3c3f9acd0c0b6240a` · 版本：2

[本主题](index.md)

## 何时使用

计划派工与页面实现阶段，迁移滚动时隐藏底栏、悬浮按钮一类壳层联动时

## 适用情境

源端靠 CoordinatorLayout 嵌套滚动让任意子页的滚动联动外壳控件（BottomAppBar hideOnScroll、HideBottomViewOnScrollBehavior、AppBar scrollFlags、FAB 随滚动收起）；目标壳层控件自绘，子页的 List/Scroll 与壳由不同任务编写。

## 原因

自绘栏收不到子页滚动；只给壳切片派开关和收起动画、各页没有上报职责时，编译照常通过而部分页面不联动。List.onScroll 的两个形参是（本帧偏移, 滚动状态），Scroll.onScroll 是（x 偏移, y 偏移），两个 number 形参的写法都能编译，把滚动状态当纵向位置会让栏隐藏后又弹回。

## 做法

1. 派页面切片前先定上报通道（壳暴露的函数或共享事件，不靠带空默认值的子组件参数），并把“每个纵向滚动容器挂 onDidScroll 上报”写进每个含滚动页面的派工。
2. 子页用 .onDidScroll（API 12+）：List、Grid、WaterFlow 的回调是 (scrollOffset, scrollState)，本帧偏移取第一个形参；Scroll 的回调是 (xOffset, yOffset, scrollState)，纵向滚动取第二个形参 yOffset、第三个才是 ScrollState；偏移按正负号判方向（正为向末尾）；不把两次回调值相减当位置差，需要绝对位置取 Scroller.currentOffset()；列表到末端回弹产生的反向偏移不当作反向滚动。
3. 不把另一组件的回调签名搬过来：List.onScroll 是 (scrollOffset, scrollState)，Scroll.onScroll 是 (xOffset, yOffset)。
4. 因分工契约（固定无参签名、写权限）没接上的页面按缺陷放宽契约补实现，不写进已知差异清单。
5. 悬浮按钮是否随栏移动单独按源端行为定：代码只对底栏开 hideOnScroll 时，不凭 layout_anchor 推断按钮随栏移出屏幕：CoordinatorLayout 会让锚定视图跟着锚点平移，但把它的布局位置限制在自身 padding 与该视图 margin 之内（padding、margin 非负时移不出 CoordinatorLayout），最多下移到底边留出 paddingBottom 加 bottomMargin 处，栏可见时已停在这条线上的则不动。栏隐藏后的位置以原版栏显示与隐藏两帧为准；没有画面时按布局值和上述限制推算（锚到 BottomAppBar 本身或其内部子视图时库还会改写锚点重力、可能补 bottomMargin；material 1.9.0 起 embed 模式另用 translationY 把按钮上移进栏内，这段位移叠加在布局位置上），推算不出就不加联动，登记待比对。

来源支持：3 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-216dc90ba8d32d6dee6a](../../../../store/cases/case-216dc90ba8d32d6dee6a/9595fbe0837a8f07fdb7e8a0b85311c053e3bc7ab1ab2916a628ad2981cb5166.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`9595fbe0837a8f07fdb7e8a0b85311c053e3bc7ab1ab2916a628ad2981cb5166`
- [case-bbf559f408b3536a1e32](../../../../store/cases/case-bbf559f408b3536a1e32/fad4193acf5d260911aa4b2214b93718072a1796e3d2a00206b580a337ee9fc9.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`fad4193acf5d260911aa4b2214b93718072a1796e3d2a00206b580a337ee9fc9`
- [case-d516fd0e312de93740e7](../../../../store/cases/case-d516fd0e312de93740e7/043a51cbc6ee3f093e4a414e1793bb88c47407dbc70f18d759e8ec72b7a4e985.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`043a51cbc6ee3f093e4a414e1793bb88c47407dbc70f18d759e8ec72b7a4e985`
