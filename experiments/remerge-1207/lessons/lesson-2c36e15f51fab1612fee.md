<!-- lesson-2c36e15f51fab1612fee · 由 lesson-a8452bfea5d42d3dcae3 那组卡重新归并 · 改写库里的 lesson-cde4120ab9ad7412b1da -->

# 源工具栏由根布局避让、带固定顶距或从窗口顶起时，分别保留位置与工具栏内容高度

## 何时使用

Android 工具栏迁为 ArkUI 全屏页自绘标题栏，需要决定消费顶部 inset 的节点及标题栏高度时。

## 适用情境

源端固定高工具栏可能由根布局 fitsSystemWindows 消费顶部 inset，也可能在透明状态栏下自行用固定 paddingTop 留位。另一种是强制 edge-to-edge 且无顶部消费，Toolbar 叠在满屏内容上。目标用窗口模型为固定高栏加 topInset，或把 inset 挂在同时包抽屉与主内容的共享基座。

## 例外与边界

- 目标宿主已经给这条前景链消费顶部 inset 时，标题栏只保留固定顶距中尚未体现的份额。从窗口顶起的抽屉或子页按各自的源布局位置处理。

## 原因

ArkUI 固定 height 包含内边距，直接把系统 inset 塞进固定高度会压缩标题内容。再套一层会重复避让，套到抽屉外层还会移动原本从窗口顶起的抽屉头部。

## 做法

1. 先确定源工具栏是由外层实际消费顶部 inset、自带固定顶距，还是从窗口顶起。Android 15 及以上且 targetSdk 至少 35 时，按参照系统是否接受主题退出设置确定强制 edge-to-edge。Android 16 及以上对 targetSdk 至少 36 禁用退出。源布局 fitsSystemWindows=false、无其他消费且参照图工具栏从 y=0 叠在状态栏下时，目标保留 y=0，规格标记该边不需前景避让。
2. 源顶部 inset 由根布局 fitsSystemWindows 承担时，把 topInset 加在包住工具栏的主内容列，内层工具栏保持源高度。根为 DrawerLayout 且 NavigationView 已处理顶部 inset、头部从窗口顶起时，只给主内容列留位。源实色带取生效主题的 colorPrimaryDark 日夜值，抽屉头部保留延伸并按源主题叠 insetForeground。使用已核 Material 默认样式且没有覆写时，日夜遮罩色均为 #44000000。
3. 源工具栏用固定 paddingTop 给透明状态栏留位时，顶距取 max(源 paddingTop, topInset)，同步把外框高度设为源高度减去源 paddingTop 再加新顶距。宿主已消费顶部时，把这段固定留位扣减为剩余部分。
4. 避让放进固定高栏时，外框总高用原工具栏高度加 inset，另有常规内距或边框时一并保留原盒模型。也可由外层加 padding、内层保持源高。从页面根到同一标题栏只应用一次状态栏避让。

来源支持：5 张卡 · 已知 4 次迁移（部分未记录） · 已知 4 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1 与 AOSP android-15.0.0_r1、android-16.0.0_r1；Material Components 1.4.0、1.8.0、1.13.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕Android 15（API 35）及以上运行的应用在目标版本至少 35 且应用没有另设可生效的 windowOptOutEdgeToEdgeEnforcement=true 时强制 edge-to-edge，Android 16 及以上对目标版本至少 36 禁用退出，目标 36 在 Android 15 仍可退出。
- 〔做法第 1 步〕强制 edge-to-edge 时 PhoneWindow 不接受 setStatusBarColor 的颜色，顶部没有任何 View 消费状态栏 inset 的内容可从窗口顶部开始。
- 〔做法第 1 步〕Android 目标版本 35、运行 Android API 36 的强制 edge-to-edge 窗口中，无顶部 inset 消费的叠放 Toolbar 从 y=0 画在状态栏下。
- 〔做法第 2 步〕Android 非嵌入 Activity 中，应用没有另设 WindowInsets 监听且 View 的 fitsSystemWindows 接受所收系统 inset 时，这一层应用并消费 padding，子 Toolbar 声明的固定高度由子布局决定。
- 〔做法第 2 步〕Material Components 1.4.0、1.8.0、1.13.0 的 Widget.Design.NavigationView 经 Widget.Design.ScrimInsetsFrameLayout 继承 insetForeground=#4000（ARGB #44000000），Widget.MaterialComponents.NavigationView 和 1.8.0、1.13.0 的 Widget.Material3.NavigationView 沿用该日夜默认，应用没有另设 insetForeground 时生效。
- 〔做法第 2 步〕Material NavigationView 位于状态栏下且收到顶部 inset 时，ScrimInsetsFrameLayout 在该顶边区绘制 insetForeground，在核过的 1.13.0 中 topInsetScrimEnabled 还决定是否绘制。
- 〔原因 / 做法第 2、3、4 步〕ArkUI 在固定 height 下把 padding 和 border 计入外框高度，内容可用高度为声明的 height 减去相应内距与边框。
- 〔做法第 2、3、4 步〕ArkUI CommonMethod.padding(value: Padding | Length | LocalizedPadding): T（API 7，LocalizedPadding 自 API 12 起）接受数字作为 vp 内距，固定高度以数字表示时也按 vp。
- 〔做法第 2、3 步〕@kit.ArkUI 的 UIContext.px2vp(value: number): number（API 12）将 getWindowAvoidArea 矩形高度的 px 转成布局使用的 vp。
