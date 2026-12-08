<!-- lesson-cde4120ab9ad7412b1da · 由 lesson-824031d5fddf81036b54 那组卡重新归并 · 改写库里的 lesson-cde4120ab9ad7412b1da -->

# 源工具栏无顶部避让就贴顶，有避让就在原层留位并保持工具栏内容高度

## 何时使用

规格提取和界面实现阶段，为源全屏页的叠放工具栏、自绘 ActionBar 或有固定内容高度的标题栏确定顶部原点和栏高时。

## 适用情境

源工具栏从窗口顶叠放，或由 View 根容器、Compose 的栏级 inset、工具栏自身的固定顶距让位。目标全屏页照模板补状态栏 padding，把它写进固定高度的 Row，或者给工具栏和抽屉的共同父容器加同一顶距。

## 例外与边界

- 目标宿主已经让出顶部安全区时，标题栏只保留源端尚未覆盖的顶距或设计间距。
- Android 贴边强制未生效时，按源窗口已经给出的内容原点和有效 inset 分支确定偏移。

## 原因

把工具栏是否让位和留位节点都交给页面类型或模板，会把源端贴顶的前景向下推。ArkUI 的固定高度包含内距，状态栏内距写进固定栏高时会占掉标题内容空间，放到主内容和抽屉的共同父容器又会把抽屉一起推下。

## 做法

1. 规格登记生效 targetSdk（含构建间接变量）、参照系统版本和窗口贴边条件。若源强制 edge-to-edge，根 fitsSystemWindows=false 且工具栏链上没有消费顶部 WindowInsets，源参照页确认从 y=0 置于透明状态栏下时，目标叠放工具栏与内容也从 y=0 起，保留透明栏并用结构闸的无需避让分支。若源有一层消费顶部 inset，则按其真实层级留位。
2. Android 15（API 35）对 targetSdk≥35 且未通过窗口主题退出的窗口强制贴边。Android 16 起同时满足运行 API≥36 和 targetSdk≥36 时，windowOptOutEdgeToEdgeEnforcement=true 也不退出，仍可退出的组合按生效主题判断。强制生效时，即使源写 statusBarColor 或 colorPrimaryDark，也按透明状态栏的布局取参照。
3. 根 fitsSystemWindows 或祖先实际把工具栏放到状态栏下时，将 topInset 放在包住它的主内容列，栏高沿用源高度。源 Compose 顶栏自身的 statusBars inset 则放在该栏内容行外层，内层保留源内容高度。
4. DrawerLayout 的主内容承担避让、NavigationView 设 fitsSystemWindows 且带头布局时，主内容列顶部按源主题的 colorPrimaryDark 做状态栏高占位，抽屉头部独立从窗口顶绘制。头部状态栏区沿用源 insetForeground，Material 1.4.0、1.8.0、1.14.0 中继承该项的样式未覆写时取 '#44000000'，有覆写则把各主题生效色写入同名主题资源。
5. 工具栏固定 paddingTop 本身用于透明栏留位时，以 max(源 paddingTop, topInset) 替换这份顶距，外高取源高度减源 paddingTop 再加新顶距。源另有独立设计间距时保留该间距。
6. 固定内容高的 ArkUI 自绘栏若把状态栏 inset 写进同一 Row 的 padding，改为外层 Column 留 inset、内层 Row 保持源内容高度，或在无其他垂直内距时把总高设为内容高加 inset。菜单等同基准浮层沿用栏的最终下边界，同一链路只消费一次。

来源支持：5 张卡 · 已知 4 次迁移（部分未记录） · 已知 4 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1；平台资源 android-37.0；AOSP Android 14 r75、15 r36、16 r4、17 r2；com.google.android.material:material 1.0.0、1.4.0、1.8.0、1.14.0；Compose material3-android 1.2.0、1.5.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 例外与边界 / 做法第 1、2 步〕对常规 Android 15（安卓 API 35）窗口的 targetSdk≥35 应用，主题未设 windowOptOutEdgeToEdgeEnforcement=true 时系统强制 edge-to-edge，Android 16 和 17 上对 targetSdk≥36 禁用该退出项。
- 〔适用情境 / 原因 / 做法第 1、2 步〕Android PhoneWindow 启用强制贴边时令 mDecorFitsSystemWindows=false、状态栏底色初始化为透明，setDecorFitsSystemWindows 与 setStatusBarColor 在此分支都直接返回，主题的 statusBarColor 也不参与初值，应用自己绘制的底色仍可透出。
- 〔做法第 1 步〕Android 参照机运行强制 edge-to-edge 的页面时，根布局 fitsSystemWindows=false、工具栏与下方满铺内容都未消费顶部 inset，截图中工具栏的起点为窗口 y=0，状态栏覆盖其上。
- 〔标题 / 适用情境 / 做法第 1、3 步〕普通非嵌入 Android Activity 把顶部 WindowInsets 派发给 fitsSystemWindows=true 的视图时，若应用未设改变此行为的监听或覆写，View 自身按该 inset 改写 padding，消费位置在该视图而非其工具栏子项。
- 〔适用情境 / 做法第 3 步〕在 Compose material3-android 1.2.0 与 1.5.0，应用未设 TopAppBar.windowInsets 时取系统栏可见布局 inset 的上边和横向边，Scaffold 内容侧有 topBar 时以测得的栏高提供顶部 PaddingValues，没有 topBar 时以 contentWindowInsets 的顶部分量提供。
- 〔做法第 4 步〕应用未另设 insetForeground 时，Material 1.4.0、1.8.0、1.14.0 的 MaterialComponents NavigationView 样式经 Widget.Design.NavigationView 从 Widget.Design.ScrimInsetsFrameLayout 取得 #44000000，Material3 NavigationView 在 1.8.0 与 1.14.0 也走此链，1.0.0 的 Widget.Design.NavigationView 样式未继承该项。
- 〔标题 / 原因 / 做法第 3、5、6 步〕ArkUI 的 height(value: Length): T 和 padding(value: Padding | Length | LocalizedPadding): T 均从 API 7 起支持数字 vp，固定尺寸组件的内容区是固定尺寸扣除 padding 和边框后的空间。
- 〔例外与边界 / 做法第 1、3、6 步〕应用主窗口的 setWindowLayoutFullScreen(isLayoutFullScreen: boolean): Promise<void>（API 9，import { window } from '@kit.ArkUI'）取 true 时进入沉浸式布局，组件可以与仍显示的状态栏和三键导航栏重叠，取 false 时正常布局避让这两栏。
- 〔做法第 3、4、5、6 步〕Window.getWindowAvoidArea(type: AvoidAreaType): AvoidArea 自 API 9 起返回物理 px 矩形，Stage 应用在内容加载成功后调用同窗 UIContext.px2vp(value: number): number（API 12）才有与该窗口生效密度相匹配的 vp 值。
