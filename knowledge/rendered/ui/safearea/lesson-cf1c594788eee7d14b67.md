# 源端宿主 Scaffold 的顶栏、底栏已消费系统栏时，页签内容不再叠加窗口避让：同一边只由宿主栏承担一次

## 何时使用

规格提取、界面转换与宿主接线阶段，确定页签（Tab）目的地内容区的各边由宿主顶栏、底栏还是页面自己避让系统栏时

## 适用情境

源端外层 Scaffold 传了 topBar、bottomBar（TopAppBar、NavigationBar 一类按自身默认 windowInsets 让出状态栏、导航栏），把 innerPadding 交给 NavHost；各目的地的内层 Scaffold 把 contentWindowInsets 设为 0，只消费自己顶栏的高度，页面根布局可能另加 displayCutout 一类只针对挖孔的 inset。目标宿主在同一 Column 里依次排顶栏（加 topInset）、layoutWeight(1) 的 Navigation 与窄屏底栏（加 bottomInset）；子页模板、页面类型标记或通用沉浸式 skill 要求 NavDestination（含 Tab 内容）自行加前景避让，页面也能读到窗口避让值。

## 例外与边界

- 源端该分支没有底栏（宽屏改用侧栏等）时，底边不由底栏承担：外层 Scaffold 没有 bottomBar 时 innerPadding 底部取 contentWindowInsets 的底部（Material3 默认含导航栏），目标由伸到窗口底边的那一层承担一次

## 原因

宿主顶栏、底栏排在 Navigation 之外并各自加了避让值，Navigation 分到的内容区已经在系统栏之内；页面再读窗口避让值加 padding，同一边就让出两次，内容区多出一段系统栏高度的留白、可见区域变小。源端由栏组件自己的 windowInsets 消费系统栏、目的地 Scaffold 用零 contentWindowInsets 不再叠加，这层分工只写在外层与内层 Scaffold 的参数里；按“NavDestination 自行加前景避让”的通用模板或页面类型标记转换时，宿主已承担的边会被再加一次。

## 做法

1. 规格沿外层 Scaffold、目的地 Scaffold、页面根布局三层逐边写出状态栏、导航栏与挖孔 inset 由哪一层消费，宽窄屏（有底栏、改用侧栏）分支各写一份；目的地 Scaffold 的 contentWindowInsets 为 0、栏组件按默认 windowInsets 消费系统栏时，写明“顶边归宿主顶栏、底边归窄屏底栏，页内不避让系统栏”。
2. 接线和转换时先看宿主在分配 Navigation 高度之前已用 topInset、bottomInset 的栏：已承担的边，页内不再读窗口避让值，只保留源端的设计间距与为悬浮按钮（FAB）预留的底部留白；源页只加挖孔类 inset 的，只补挖孔那部分，不换成整套系统栏避让：鸿蒙用 getWindowAvoidArea(AvoidAreaType.TYPE_CUTOUT) 取挖孔区，按各边 Rect 算出窗口边到挖孔内边缘的距离（单位 px，用 px2vp 换成 vp），并用 on('avoidAreaChange') 跟随旋转和窗口模式变化；源端用整段挖孔 inset 的按这个距离补，源端取的是挖孔扣掉状态栏的部分（exclude(statusBars)）时，同一边再减去状态栏的避让值（即宿主顶栏已让出的那份；exclude(statusBars) 不扣导航栏，底栏让出的导航栏值不减），不足取 0。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 androidx.compose.material3:material3 1.0.0、1.0.1、1.1.0、1.1.1、1.1.2 与 material3-android 1.2.0、1.2.1、1.3.0、1.3.1、1.3.2、1.4.0、1.5.0（源码包）；androidx.compose.foundation:foundation-layout-android 1.10.0（源码包，compose-bom 2025.12.01 对应版本）；android-36.1 的源码。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 例外与边界〕Compose Material3 Scaffold 交给 content 的 innerPadding 逐边这样取：topBar 槽画了东西时顶部取 topBar 测得的高度，没画时取 contentWindowInsets 的顶部；bottomBar 槽画了东西时底部取 bottomBar 测得的高度，没画时（没传 bottomBar，或分支里什么都没画）取 contentWindowInsets 的底部；左右不论有没有栏都取 contentWindowInsets 的左右。TopAppBar、NavigationBar 放在 topBar、bottomBar 槽时，测得的高度里已含它们按自己 windowInsets 加的 inset（material3 1.0.0–1.5.0 都如此；「没画」的判据 1.4.0 是槽测得的宽高都为 0，1.0.0–1.3.2 与 1.5.0 是槽里没有子布局）
- 〔适用情境 / 例外与边界〕Scaffold 没传 contentWindowInsets 时用 ScaffoldDefaults.contentWindowInsets，即 WindowInsets.systemBarsForVisualComponents：在 Android 上 material3 1.0.0–1.3.2 是 WindowInsets.systemBars，1.4.0、1.5.0 是 systemBars.union(displayCutout)（逐边取两者较大值，即多算挖孔）；systemBars 对应 WindowInsetsCompat.Type.systemBars()，含状态栏、导航栏、标题栏等系统栏。所以外层 Scaffold 没有 bottomBar、也没另传 contentWindowInsets，窗口把内容画到导航栏后面（Window.setDecorFitsSystemWindows(false) 时系统不替内容避开系统栏、把 WindowInsets 原样传给内容；在 Android 15（API 35）及以上的系统上，targetSdk 35 及以上的应用强制按 false 处理，targetSdk 35 的应用可用主题属性 windowOptOutEdgeToEdgeEnforcement 退出，targetSdk 36 起这个属性被忽略），祖先布局也没有用 inset padding 修饰符或 consumeWindowInsets 消费掉导航栏 inset（material3 1.2.0 起 Scaffold 会扣掉祖先已消费的部分）时，innerPadding 底部含导航栏高度
- 〔适用情境〕material3 1.2.0 起（1.0.0–1.1.2 没有），Scaffold 会从 contentWindowInsets 里扣掉祖先布局已用 windowInsetsPadding 一类 inset padding 修饰符或 consumeWindowInsets 消费的部分；1.0.0–1.1.2 的 Scaffold 不看祖先消费，内层 Scaffold 没另传 contentWindowInsets 时，外层配了 consumeWindowInsets 也照样把系统栏再让一次。Modifier.padding 不消费 inset：外层只用 Modifier.padding(innerPadding) 往下传、没配 consumeWindowInsets，内层 Scaffold 又没另传 contentWindowInsets 时，不论哪一版内层都会把系统栏再让一次；内层 contentWindowInsets 传 WindowInsets(0) 时，它的 innerPadding 只剩自己 topBar、bottomBar 的高度，左右为 0
- 〔适用情境〕Material3 TopAppBar（含 CenterAlignedTopAppBar、MediumTopAppBar、LargeTopAppBar）没传 windowInsets 时用 TopAppBarDefaults.windowInsets = systemBarsForVisualComponents.only(Horizontal + Top)，在栏内用 windowInsetsPadding 让出顶边和左右两侧；NavigationBar 没传时用 NavigationBarDefaults.windowInsets、BottomAppBar 用 BottomAppBarDefaults.windowInsets，都是 systemBarsForVisualComponents.only(Horizontal + Bottom)，让出底边和左右两侧（material3 1.0.0–1.5.0 都取这几条边；systemBarsForVisualComponents 在 1.4.0 起含挖孔）
- 〔原因〕ArkUI layoutWeight(value: number | string)：在 Row、Column、Flex 里，没设 layoutWeight（或为 0）的子组件先按自身尺寸占位，剩下的主轴空间按权重分给 layoutWeight 大于 0 的子组件，分配时忽略这些子组件自己的 width、height，保留 minWidth、minHeight 约束；只在 Row、Column、Flex 里生效，默认 0
- 〔做法第 2 步〕Compose 的 a.exclude(b)（WindowInsets.exclude）逐边取 a − b，结果小于 0 时取 0；a.union(b) 逐边取两者较大值；WindowInsets.displayCutout 对应 WindowInsetsCompat.Type.displayCutout()，是显示屏挖孔（如前置摄像头）占的区域
- 〔做法第 2 步〕Window.getWindowAvoidArea(type: AvoidAreaType): AvoidArea（import { window } from '@kit.ArkUI'，API 9 起）取当前窗口某一类避让区，取到的值全为 0 表示这类避让区为空，窗口未创建或已销毁时抛 1300002；window.AvoidAreaType：TYPE_SYSTEM = 0 为状态栏和三键导航栏区域，TYPE_CUTOUT = 1 为挖孔区域，TYPE_SYSTEM_GESTURE = 2 为侧边返回手势区域（当前所有设备都没有），TYPE_KEYBOARD = 3 为固定态软键盘区域，TYPE_NAVIGATION_INDICATOR = 4 为底部导航区域（API 11 起，三键导航显示时始终存在）；全局悬浮窗、模态窗和系统窗口要先调 setSystemAvoidAreaEnabled 才取得到
- 〔做法第 2 步〕window.AvoidArea 有 leftRect、topRect、rightRect、bottomRect 四个 Rect（left、top、width、height，单位 px，以窗口左上角为原点；visible 字段没有实际含义）：系统界面元素矩形的中心落在窗口两条对角线分出的哪个三角区，就记在那一边的 Rect；挖孔区记的是挖孔本身的矩形（如 topRect(x1, y1, w1, h1)），不是整条边。窗口边到避让区内边缘的距离：顶为 topRect.top + topRect.height，底为窗口高 − bottomRect.top，左为 leftRect.left + leftRect.width，右为窗口宽 − rightRect.left，该边 Rect 的高或宽为 0 时取 0
- 〔做法第 2 步〕Window.on(type: 'avoidAreaChange', callback: Callback<AvoidAreaOptions>): void（API 9 起；AvoidAreaOptions 带 type 和 area，API 12 起）在窗口避让区变化时回调，常见于全屏、悬浮、分屏模式之间切换，窗口旋转，折叠屏折叠状态变化，跨设备流转
- 〔做法第 2 步〕UIContext.px2vp(value: number): number（API 12 起）把 px 值换算成 vp 值；ArkUI 的 Length 写 number 或不带单位的字符串时按 vp，写成 '10px' 这样带单位的才按 px
