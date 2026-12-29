# 源端底栏等随子页滚动显隐、目标自绘栏时，每个纵向滚动容器挂 onDidScroll 上报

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 框架源码 AOSP android-16.0.0_r1；平台资源 android-36；androidx.coordinatorlayout 1.1.0、1.3.0；material 1.5.0、1.14.0。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕布局、style 和代码都没设时 BottomAppBar 的 hideOnScroll 为 false；开启后它靠 CoordinatorLayout 的纵向嵌套滚动驱动，只看子视图实际消费的 dyConsumed：大于 0（向末尾滚）时把栏下移出屏幕，小于 0 时移回；在两端继续拉而没有消费位移时不变。
- 〔适用情境〕框架 ScrollView、ListView 没设 android:nestedScrollingEnabled="true"（或代码没开）时不发嵌套滚动，滚它们不会带动 CoordinatorLayout 里的底栏；RecyclerView、NestedScrollView 默认发。
- 〔适用情境〕material 自 1.13.0 起（1.12.0 没有），HideBottomViewOnScrollBehavior（BottomAppBar.Behavior 继承它，hideOnScroll 同样受影响）在系统开启触摸浏览（TalkBack 一类）且应用没调 disableOnTouchExploration(false) 时不下移隐藏（直接调 slideDown()、BottomAppBar.performHide() 也一样）；不论是否调过它，栏处于隐藏状态时开启触摸浏览都会把栏移回。
- 〔做法第 2 步〕ScrollableCommonMethod.onDidScroll(handler: OnScrollCallback)（API 12+，List、Grid、WaterFlow 等）回调为 (scrollOffset: number, scrollState: ScrollState)：scrollOffset 是相对上一帧的偏移，单位 vp，内容向上滚为正、向下滚为负。
- 〔做法第 2 步〕Scroll 组件的 onDidScroll(handler: ScrollOnScrollCallback)（API 12+）回调为 (xOffset: number, yOffset: number, scrollState: ScrollState)，前两个是相对上一帧的水平、竖直偏移（vp，内容向左、向上滚为正）；Scroll 不支持滚动组件通用的 onDidScroll、onWillScroll。
- 〔做法第 2 步〕ScrollState 取值：Idle=0（回到空闲时，以及控制器无动画滚动时）、Scroll=1（手指拖动、拖滚动条、鼠标滚轮）、Fling=2（惯性滚动、动画控制的滚动、滑到边缘后的回弹）。
- 〔做法第 2 步〕onDidScroll 在手势滚动之外，控制器接口引起的滚动和越界回弹时也触发。
- 〔做法第 2 步〕边缘回弹的默认值不同：List 的 edgeEffect 默认 EdgeEffect.Spring，内容不足一屏时默认不回弹（要 { alwaysEnabled: true }）；Scroll 的 edgeEffect 默认 EdgeEffect.None。
- 〔做法第 2 步〕Scroller.currentOffset() 返回 OffsetResult { xOffset, yOffset }（滚动总偏移，vp），Scroller 未绑定组件时返回 undefined；List、Grid、WaterFlow 懒加载、内容未全部布局时总偏移是估算值（List 可设 childrenMainSize，API 12+）。isAtEnd()（API 10+）查询是否已滚到底。
- 〔做法第 3 步〕滚动事件 onScroll 自 API 12 起废弃：List 的形参是 (scrollOffset: number, scrollState: ScrollState)，Scroll 的是 (xOffset: number, yOffset: number)。
- 〔做法第 5 步〕CoordinatorLayout 里带 layout_anchor 的子视图每次预绘制按锚点当前的变换后矩形（含锚点及其父视图的 translationY）重新定位，结果限制在 [paddingTop + topMargin, 高度 − paddingBottom − 子视图高 − bottomMargin] 内。
- 〔做法第 5 步〕layout_anchor 指向 BottomAppBar 本身或其内部子视图的 FloatingActionButton、ExtendedFloatingActionButton 算 BottomAppBar 的依赖视图（库只处理第一个），BottomAppBar 在按钮首次布局前改写它的 anchorGravity：cradle 模式为 CENTER 加 TOP，embed 模式为 CENTER 加 BOTTOM（fabAnchorMode 自 material 1.7.0 起有，代码默认和 Widget.MaterialComponents.BottomAppBar 为 cradle，Widget.Material3.BottomAppBar 为 embed；1.6.0 及更早一律 CENTER 加 TOP）。按钮原 bottomMargin 为 0 时，cradle 模式（及 1.6.0 及更早）库补 bottomMargin＝底部系统内边距（paddingBottomSystemWindowInsets，上述样式为 true）＋间距资源（应用没覆盖时 16dp）－阴影内边距；embed 模式 1.7.0–1.8.0 补（栏高＋底部内边距－按钮高）÷2。embed 模式 1.9.0 起不补 bottomMargin，改为不论原值如何都给按钮设 translationY＝－（栏高＋底部内边距－按钮高）÷2。1.6.0 及更早的 ExtendedFloatingActionButton 只改重力、不补 bottomMargin。
- 〔做法第 5 步〕FloatingActionButton 的默认 Behavior 只在按钮的 layout_anchor 指向 AppBarLayout 或底部弹层、且 app:behavior_autoHide 未关（默认开）时，随该锚点自动隐藏、显示按钮；对 BottomAppBar 没有这类处理，底栏滚动隐藏不会让它隐藏按钮。
