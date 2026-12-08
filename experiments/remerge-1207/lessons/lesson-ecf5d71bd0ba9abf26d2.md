<!-- lesson-ecf5d71bd0ba9abf26d2 · 由 lesson-9886f489045488c8b454 那组卡重新归并 · 新建 -->

# 同任务 Activity 转场随路由迁移，双零覆盖关闭当次动画，沿用窗口样式时还原打开与返回的进退场

## 何时使用

规格提取和页面实现阶段，Android 同任务的 startActivity 或 finish 映射成 router 页面或 Navigation 路由，且契约漏写转场、只在部分入口写了禁用，或目标仍沿用平台默认效果时。

## 适用情境

源 Activity 或执行到的基类 onCreate 可以覆盖进入转场，启动或结束的调用点也可以覆盖相应一次转场。普通同任务启动和返回没有生效的覆盖时，窗口动画样式仍可提供进退场效果。目标对应的是已有的 @Entry router 页面，或 Navigation 下的 NavDestination。

## 例外与边界

- 源端用了跨任务跳转、ActivityOptions 场景共享元素或预测性返回预览时，按该机制单独写契约，预测性返回提交后的普通关闭动画单独判断。
- 目的页 onCreate 的双零只归到实际执行并被系统采用的进入操作，返回、实例复用和未进入该分支的路径分别按实际行为立约。
- router 的规则按页面、Push 或 Pop、进或退场匹配，同页同角色在不同连线上取不同值时，把差异保留在导航契约，不能用一条页面级配置覆盖所有连线。

## 原因

只传页面名和栈操作会丢掉当次有效的动画覆盖，也会丢掉无覆盖时按参照设备解析的窗口样式。目标宿主随之补上自己的默认效果，导致应直接切换的入口滑动，或用不同的动效替代源端的进退场。

## 做法

1. 对照源端同任务 startActivity/finish 和目标的裸路由，只改转场缺失或不符的连线。跟进实际执行的目的页或基类 onCreate 及启动、结束调用点，生效的 overridePendingTransition(0,0) 或启动 Intent 的 FLAG_ACTIVITY_NO_ANIMATION 关闭相应一次转场，overrideActivityTransition 按 OPEN/CLOSE 分开，其余普通切换取窗口样式。
2. 有资源覆盖时按当次 enter/exit 取值，走窗口样式时按参照设备的 API 和配置，沿 Activity／应用主题、各 values* 变体及 parent 链解析 windowAnimationStyle，优先采用运行时有效设置。分别记录 activityOpenEnterAnimation、activityOpenExitAnimation、activityCloseEnterAnimation、activityCloseExitAnimation 对应的时长、延迟、曲线、起止变换和层次，有逐帧观测时以该设备的可见效果定值。
3. 把打开、返回及两侧动效写进页面规格和各条导航契约。目的页新建时确认无进入动画的，把约束写到每条经过这个新建路径的按钮、启动分流、抽屉和替换入口，继承平台动画的连线则写明所属主题和四段取值，图谱允许该取值时标记为 platform-default(主题名)。
4. Navigation 的单次操作两侧都无动画时，API 11 起给 pushPathByName 或 replacePathByName 的第三参传 false，有 onPop 的 pushPathByName 把 false 放第四参，pushPath/replacePath 的布尔重载传第二参 false，API 12 起的 NavigationOptions 重载则在现有选项里加 animated: false。已确认关闭无动画且由显式 pop 承接时传 pop(false) 或 pop(result, false)，只在整栈的转场都应关闭时使用 disableAnimation(true)。
5. 已有 router 的 @Entry 页面按打开时新页 Push Enter、旧页 Push Exit，返回时露出页 Pop Enter、顶页 Pop Exit 写匹配的 pageTransition，同一组参数抽成共用常量。缩放、平移、透明度分别写入 scale、translate、opacity，通道时序不同时用对应逐帧回调按线性进度分别求值，确认某次两侧都无动画且可用页面级规则表达时，两侧匹配项都用 duration: 0。
6. Navigation 中应播放的转场按来源页、目的页及栈操作在 customNavContentTransition 返回协议，在 transition 中为两侧内容绑定起点值，用带时长、延迟和曲线的 UIContext.animateTo 写入各轨道终点。接入宿主已有代理，等各轨道完成再调用 finishTransition()，协议 timeout 留出最长轨道的延迟与时长。
7. 用相同入口和返回方式对照参照设备的连续帧，逐项核对两侧的位移、缩放、透明度和时序。无动画连线确认没有过渡帧，动画取值缺证据时将该边记为规格缺口。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1；平台资源 android-30、33、34、35、36、36.1、37.0，另核 AOSP android-12.0.0_r34 与 android-16.0.0_r1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 例外与边界 / 做法第 1、3 步〕同任务的有效 Activity.overridePendingTransition(int enterAnim, int exitAnim) 覆盖当次待执行的启动或关闭，0 使对应一侧无动画，双零使两侧无动画，框架文档指定紧接 startActivity 或 finish 调用，Android 12 与 Android 16 的控制器分别核到 RESUMED 或 PAUSING 才接受调用，源自 onCreate 的调用是否生效取决于实际执行与接收时机。
- 〔例外与边界 / 做法第 1 步〕同任务 Activity 自 Android API 34 可用 overrideActivityTransition(int overrideType, int enterAnim, int exitAnim) 对栈顶期间的 OVERRIDE_TRANSITION_OPEN 或 OVERRIDE_TRANSITION_CLOSE 分别设置两侧资源，0 关闭对应侧，待执行的 overridePendingTransition 优先，makeSceneTransitionAnimation 接管相应启动时窗口与这两类覆盖被忽略，预测性返回的系统预览可先于提交后的自定义关闭动画。
- 〔适用情境 / 原因 / 做法第 1、2 步〕普通同任务打开或关闭走窗口样式时，PhoneWindow 在 attrs.windowAnimations 为 0 的装载点从主题读取 windowAnimationStyle，运行时 Window.setWindowAnimations(int resId) 写入窗口属性，Android 12 的普通 Activity 转场按打开或关闭、进入或退出从所选窗口样式分别取四个 activity*Animation 属性。
- 〔做法第 2、3 步〕应用未覆盖 windowAnimationStyle 且普通 Activity 切换走主题窗口样式时，已核的 Android 12 AOSP 与本机 android-30、33、34、35、36、36.1、37.0 中，Theme.Holo、Theme.Holo.Light 和继承后者的 Theme.Holo.Light.DarkActionBar 取 Animation.Holo.Activity，再继承 Animation.Activity，Theme.NoTitleBar.Fullscreen 经 Theme.NoTitleBar 与 Theme 取 Animation.Activity，四段分别引用 activity_open_enter、activity_open_exit、activity_close_enter、activity_close_exit。
- 〔做法第 2、7 步〕窗口样式取 Animation.Activity 且实际装载其普通 anim 资源时，android-30 与 AOSP Android 12 r34 的打开新页、打开旧页、关闭时露出页与关闭顶页都绕中心缩放 400 ms，依次取 0.85→1、1→1.05、1.1→1、1→0.9，曲线为 fast_out_extra_slow_in，同顺序的透明度轨道为延迟 50 ms 后 50 ms 从 0→1、延迟 83 ms 后 167 ms 从 1→0.4、无透明度轨道、延迟 33 ms 后 50 ms 从 1→0，三个透明度轨道均为线性。
- 〔做法第 2、5、6 步〕窗口样式实际装载 Animation.Activity 的普通 Activity 动画资源时，已核 android-33、34 的平移量是页面宽度的 10%，android-35、36、36.1、37.0 的平移量为 96dp，从左到右布局的打开新页由右偏移到 0、打开旧页由 0 向左、关闭时露出页由左偏移到 0、关闭顶页由 0 向右，从右到左用 anim-ldrtl 镜像，平移轨道均为 450 ms，曲线为 fast_out_extra_slow_in，打开新页和关闭顶页各有 83 ms 的线性透明度轨道，分别延迟 50 ms 从 0→1 和延迟 35 ms 从 1→0。
- 〔做法第 2、7 步〕Android 12 参照机上，同主题普通全屏 Activity 的默认切换实测为打开新页约 0.95→1、缩放约 250～300 ms，且在 1～2 帧内变为不透明，旧页放大到约 1.05，返回时顶页约 50～60 ms 淡出缩小，露出页约 1.05→1，该设备的可见时序和起点与 AOSP Android 12 r34 资源的标称值有差异。
- 〔原因 / 例外与边界 / 做法第 5 步〕已有 router 的页面按本页及路由操作选动画，PageTransitionEnter 和 PageTransitionExit 分别选最后一个匹配项，RouteType.Push 与 RouteType.Pop 区分各自的栈操作，RouteType.None 匹配两者，缺少匹配项的页面使用设备的系统默认转场样式，两侧页面可分别配置。
- 〔做法第 5 步〕ArkUI 全局 PageTransitionEnter(value: PageTransitionOptions): PageTransitionEnterInterface 与 PageTransitionExit(value: PageTransitionOptions): PageTransitionExitInterface 自 API 7 可在 pageTransition() 定义本页入场、退场，options 的 type?: RouteType 缺省为 None，duration?: number 缺省 1000 ms，delay?: number 缺省 0 ms，curve?: Curve | string | ICurve 缺省 Curve.Linear，其中 ICurve 自 API 10 可用。
- 〔做法第 5 步〕API 7 起 PageTransitionEnter 和 PageTransitionExit 继承 CommonTransition<T> 的 scale(value: ScaleOptions): T、translate(value: TranslateOptions): T 与 opacity(value: number): T，配置入场起点或退场终点，透明度值在 0 到 1，缩放中心缺省为双轴 50%，与 slide 同设时位置优先由 slide 决定。
- 〔做法第 5 步〕API 7 起 PageTransitionEnterInterface.onEnter 与 PageTransitionExitInterface.onExit 各接收 (type: RouteType, progress: number) => void，返回对应的组件接口，只在匹配的转场逐帧调用，progress 从 0 到 1，自 API 18 起 SDK 以具名类型 PageTransitionCallback 声明此签名。
- 〔做法第 5 步〕router 页面上命中的 PageTransitionEnter 或 PageTransitionExit 的 duration: 0 使该页对应角色无转场动画，另一页按它自身匹配的规则执行。
- 〔原因 / 做法第 3、4 步〕ArkUI 全局 NavPathStack 的 pushPathByName(name: string, param: unknown, animated?: boolean): void 与 replacePathByName(name: string, param: Object, animated?: boolean): void 自 API 11 支持第三参，省略 animated 时为 true，传 false 保留该次入栈或替换的栈操作并关闭其转场。
- 〔做法第 4 步〕API 11 起 NavPathStack.pushPathByName(name: string, param: Object, onPop: Callback<PopInfo>, animated?: boolean): void 的第三参是回传回调、第四参是转场开关，Callback 来自 @ohos.base，第四参省略为 true，传 false 关闭本次入栈转场且保留之后返回时的回调。
- 〔做法第 4 步〕NavPathStack.pushPath(info: NavPathInfo, animated?: boolean): void 与 replacePath(info: NavPathInfo, animated?: boolean): void 自 API 11 支持第二参 false 关闭本次转场，两者在 API 12 起另有 (info: NavPathInfo, options?: NavigationOptions): void 重载，NavigationOptions.animated?: boolean 省略为 true，写 false 只控制本次转场，launchMode 仍由选项决定。
- 〔做法第 4 步〕API 11 起 NavPathStack.pop(animated?: boolean): NavPathInfo | undefined 与 pop(result: Object, animated?: boolean): NavPathInfo | undefined 省略 animated 默认允许转场，指定 false 关闭本次转场且仍弹栈，带 result 的重载仍经 onPop 回传，自身返回被弹出的路径信息或空栈的 undefined。
- 〔做法第 4 步〕API 11 起 NavPathStack.disableAnimation(value: boolean): void 的作用范围是当前栈的全部转场，缺省处于 false，置 true 关闭该栈转场，单次栈操作的 animated: false 仅作用于那一次操作。
- 〔原因 / 做法第 6 步〕API 11 起全局 NavigationAttribute.customNavContentTransition(delegate: (from: NavContentInfo, to: NavContentInfo, operation: NavigationOperation) => NavigationAnimatedTransition | undefined): NavigationAttribute 按起止内容与 NavigationOperation.PUSH、POP、REPLACE 选择协议，NavContentInfo.name 为路由名，根 NavBar 时为 undefined，仅用此代理时返回 undefined 走系统默认动画。
- 〔做法第 6 步〕API 11 起 NavigationAnimatedTransition.transition: (transitionProxy: NavigationTransitionProxy) => void 是运行自定义转场的回调，NavigationTransitionProxy.finishTransition(): void 结束本次转场，非交互协议未设置 timeout 时 1000 ms 超时，设置的超时到达时系统自动结束。
- 〔做法第 6 步〕API 10 起 UIContext.animateTo(value: AnimateParam, event: () => void): void 使闭包内可动画状态的变化产生插值过渡，非弹簧曲线下可指定毫秒时长和延迟，onFinish 是该动画的完成回调。
- 〔做法第 4、7 步〕在 HarmonyOS API 23 的 Navigation 中，pushPathByName 和 replacePathByName 两条按名路由带第三参 false 时，设备连续截图均未出现滑入中间帧。
- 〔例外与边界 / 做法第 1、3 步〕普通同任务启动的新 Activity 使用带 Intent.FLAG_ACTIVITY_NO_ANIMATION 的 Intent 时，该次启动不播放 Activity 转场，后续独立的启动或关闭可产生自己的转场，Android 12 AOSP 在启动分支准备 TRANSIT_NONE，Android 16 AOSP 在启动分支把该 Activity 标为无动画。
