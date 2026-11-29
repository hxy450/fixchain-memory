# 开启全屏布局前逐边核对源端系统栏：只沉浸状态栏（透明状态栏、未设 navigationBarColor、targetSdk≤34）时底部保留不透明导航栏底色；全屏后前景按测得的避让区逐边补 padding（顶部加在包住标题栏的层，底部加在伸到窗口底边的层）；expandSafeArea 只让背景越过安全区，预设系统标题栏也不会自动避让

## 何时使用

界面实现阶段，为调用 setWindowLayoutFullScreen(true) 的入口壳（根 Navigation + Tabs/NavDestination）落实状态栏与底部导航条避让、决定各边背景是否延伸时；转换承载内嵌子页的壳 NavDestination、移植 Android insets 代码，或入口根 Navigation 四向 expandSafeArea 后逐页核对时；编写交给各页面写者的公共安全区或标题栏契约（公共组件 exports、base 契约）时

## 适用情境

规格或 ui-manifest 标注全屏页、需要沉浸式安全区，并把 API 细节委托给具名 skill（如 arkts-immersive-safearea）；EntryAbility 开启全屏布局，页面标题由 NavDestination 标题栏或自绘标题承担；源端通常是 enableEdgeToEdge 加 safeDrawingPadding。也包括源端只用 SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN 加透明 statusBarColor，没有 navigationBarColor、windowTranslucentNavigation、HIDE_NAVIGATION，targetSdk≤34：导航栏是不透明黑底，应用内容止于其上。也包括页面只给标题栏补了顶部避让，伸到窗口底边的内容（如按 min(宽,高) 取边长的棋盘）没有底部避让。也包括公共组件契约写成“原生标题栏自行处理顶部区域、避免重复 inset”，各 NavDestination 只补底部与左右；用 BarStyle.STACK 把预设标题叠在全屏预览或图片上、顶部避让只加在内部内容列；或宿主路由给页面传入常量 0 作为顶部避让。 也包括壳页承载声明豁免安全区、自绘工具栏的内嵌子页，源端顶部 inset 由子 Fragment 的 AppBarLayout 或 Toolbar 根布局 fitsSystemWindows 隐式消费；或 NavDestination 页保留预设系统标题栏。

## 例外与边界

- 按做法第 5 步把预设系统标题栏换成 hideTitleBar(true) 加自绘工具栏时，原标题栏承担的标题文字、返回键及其返回行为、menus 菜单项都要在自绘工具栏里一并保留，只换载体和避让位置。

## 原因

setWindowLayoutFullScreen(true) 让窗口内容铺到系统栏下，expandSafeArea 只允许容器背景延伸进安全区，两者都不会给前景留出避让空间；既不测量避让区也不补 padding，标题与返回键就画进状态栏。只补顶部时，伸到窗口底边的内容落进导航条区（来源中横屏棋盘最下一行与重开按钮被盖住）。“透明状态栏”也不等于整窗沉浸：源端导航栏不透明时，全屏后让页面底色填进导航区就与源端不同。来源中规格模板要求所有全屏页按四层架构实现，却没问每条系统栏在源端是什么样；只照搬源 Activity 显式写出的 insets 代码会漏掉经 fitsSystemWindows 隐式消费的顶部；预设系统标题栏不会因根容器扩展而自动避让。

## 做法

1. 开全屏前逐边列出源端状态栏、导航栏的颜色与是否沉浸：只有源端让内容画到某条系统栏下（enableEdgeToEdge、LAYOUT_HIDE_NAVIGATION、透明 navigationBarColor 或 targetSdk≥35），或源窗口背景按整窗铺满（Material / AppCompat 系主题下按窗口尺寸拉伸或定位的位图背景，见 lesson-0e1c846868f2683cc280 第 1 步「窗口背景层」）时，才让该边背景延伸；源端导航栏不透明时，全屏后在底部避让区叠同色、不参与命中的占位，不让页面底色填充。
2. 规格把沉浸式实现委托给具名 skill 时，先完整加载该 skill，按其分层清单（窗口全屏、避让区测量、前景 padding）实现，不以自拟的最简方案代替；找不到 skill 时在实现记录中写明缺口。
3. 用 getWindowAvoidArea(TYPE_SYSTEM) 的 topRect.height 取顶部避让；底部取 TYPE_SYSTEM 与 TYPE_NAVIGATION_INDICATOR 两者 bottomRect.height 的较大值。经 UIContext 的 px2vp 换算后按边落实：顶部加在包住标题栏的那一层，底部加在伸到窗口底边的内容层（入口尚未开全屏时也接上；共享窗口模型在入口未开全屏时发布 0，因为非沉浸式布局下系统已替内容避开状态栏和导航区域），按 min(宽,高) 取边长的区域在避让之后测量；在 avoidAreaChange 时更新。背景需要延伸到系统栏下时，才在背景节点自身加 expandSafeArea。
4. 壳页承载声明豁免安全区的内嵌子页时，根容器同时补顶部与底部避让；移植 insets 时逐边核对四边各由谁负责，包括经 fitsSystemWindows 隐式消费的顶部。
5. 需要标题栏的全屏 NavDestination 页二选一：保留预设系统标题栏时，把顶部避让加在 NavDestination 本身（.padding({ top: 顶部避让 })，取第 3 步测得并经 px2vp 换算的值，入口未开全屏时为 0；标题栏、返回键、菜单和内容区随之一起下移），只给内部内容列加 top 移不动标题栏，BarStyle.STACK 叠加的标题同样如此；或 hideTitleBar(true) 自绘工具栏并给其所在容器加顶部避让。除非在根容器扩展状态下实测确认，不预设系统标题栏会自动避让；写给下游的公共契约也不写“原生标题栏自行处理顶部”这类未实测的结论，宿主向页面注入避让值时传测得的值，不传常量 0。

## 可选检查

- 工程开启了全屏布局，却找不到任何 getWindowAvoidArea 读取或基于避让高度的 padding 时，视为安全区未落实；有设备时截图核对标题与状态栏的纵向区间不重叠。
- 开启全屏的一方逐页 grep 顶部与底部避让的消费点：只处理了顶部或只处理了底部的页面不算完成，并在横屏下核对贴底内容不落进导航条区。

来源支持：9 张卡 · 已知 7 次迁移（部分未记录） · 已知 7 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 平台资源 android-34（另比对 android-30、33、35、36.1、37.0；windowOptOutEdgeToEdgeEnforcement 自 android-35 的 attrs.xml 起有）；源码 android-36.1；AOSP frameworks/base 的 android-13.0.0_r84、14.0.0_r1（themes_material.xml）与 14.0.0_r75、15.0.0_r1、15.0.0_r36、16.0.0_r1（PhoneWindow）；appcompat 1.1.0、1.8.0，material 1.4.0、1.8.0、1.12.0、1.14.0（查 navigationBarColor 是否覆写；AppBarLayout 看字节码）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1 步〕导航栏底色（应用主题与代码都没另设 navigationBarColor 时）：android-33 及以前，Theme.Material 系主题（含 Light、DarkActionBar、NoActionBar 变体，AOSP 里继承它们的 DeviceDefault 主题同值）直接给 navigationBarColor = @android:color/black（#FF000000）；android-34 起（到 android-37.0）这些主题给的是哨兵值 @color/navigation_bar_default（#00808080），PhoneWindow 在未强制 edge-to-edge、设备 config_navBarDefaultTransparent 为 false（平台值）时换成 navigation_bar_compatible = @android:color/black（#FF000000）。AppCompat 主题（appcompat 1.1.0–1.8.0）、MaterialComponents 主题（material 1.4.0–1.14.0）、Material3 主题（material 1.8.0–1.14.0；1.4.0 还没有 Material3 主题）都不覆写它，API 21 起取上面的平台值；这个黑色没有 values-night 变体，浅色、深色下都是 #FF000000；应用主题另设 navigationBarColor 时以应用的为准；目标侧照这个解析结果用颜色资源承载（浅色、深色同值），不写死成字面值。强制 edge-to-edge 至少从 Android 15（API 35）的系统起、在 targetSdk ≥ 35 时发生（更早的后期补丁未核：android-14.0.0_r75 里这段判断还受一个功能开关控制）：状态栏色置透明，getNavigationBarColor() 返回透明，decorFitsSystemWindows 置 false、内容不按 insets 适配；这时导航栏区域不一定完全透明——主题没把 enforceNavigationBarContrast 设为 false（缺省 true）、系统也没给导航栏免遮罩时，DecorView 在导航栏后画遮罩：主题给的是透明色（如上面的哨兵值）时画 system_bar_background_semi_transparent（系统动态色 system_neutral2_900 取 50% 透明度；AOSP 资源里浅色、深色都是 #80191B23，设备的动态配色可另给值；浅色导航栏外观时改画 #E6FFFFFF），应用另设了不透明色时画成该色的 80% 不透明度版本；enforceNavigationBarContrast 为 false 或系统给了免遮罩时完全透明。退出强制：Android 15 的系统上，窗口主题设 windowOptOutEdgeToEdgeEnforcement=true 即可退出（不论 targetSdk）；Android 16（API 36）起的系统上只对 targetSdk 为 35 的应用有效，targetSdk ≥ 36 时这个属性被忽略、照样强制。
- 〔做法第 1 步〕SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN：窗口按已请求 SYSTEM_UI_FLAG_FULLSCREEN 的方式布局，内容可被状态栏盖住；导航栏一侧对应的是另一个标志 SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
- 〔做法第 1 步〕hitTestBehavior(value: HitTestMode): T；HitTestMode.None：自身不响应触摸测试，也不阻塞子节点、兄弟节点和祖先节点
- 〔做法第 1 步〕SystemBarProperties.navigationBarColor 在 OpenHarmony 文档里是三键导航栏底色；设备上一次试设 navigationBarColor 没有生效（卡里上机）
- 〔原因 / 做法第 3 步〕setWindowLayoutFullScreen(true) 时布局不避让状态栏与三键导航栏、组件可能与其重叠；非沉浸式布局下界面内容默认避开状态栏和导航区域；进出沉浸式不改变窗口尺寸和位置；isImmersiveLayout(): boolean（API 20）可查当前状态
- 〔做法第 3 步〕getWindowAvoidArea(type: AvoidAreaType): AvoidArea；TYPE_SYSTEM = 0（文档：含状态栏和三键导航栏）、TYPE_NAVIGATION_INDICATOR = 4（底部导航区，三键导航显示时也存在）；状态栏在 topRect、底部导航区在 bottomRect
- 〔做法第 3 步〕Rect 的 width、height 单位 px、整数；UIContext.px2vp(value: number): number 把 px 换成 vp
- 〔做法第 3 步〕on(type: 'avoidAreaChange', callback: Callback<AvoidAreaOptions>): void，AvoidAreaOptions = { type: AvoidAreaType; area: AvoidArea }；off(type: 'avoidAreaChange', callback?) 注销
- 〔做法第 3 步〕横屏时系统隐藏状态栏，避让区的变化晚于 windowSizeChange 到达：在 windowSizeChange 回调里读 getWindowAvoidArea 得到的是旋转前的旧值，新值随之后的 avoidAreaChange 送达
- 〔原因 / 做法第 3 步〕expandSafeArea(types?, edges?) 默认 types [SYSTEM, CUTOUT, KEYBOARD]、edges 四边；只扩展绘制区域、不改变布局；只作用于当前组件、不向父子传递；组件边界与安全区重合时才延伸；固定宽高时只支持 TOP、START 方向
- 〔做法第 3 步〕固定 width/height 的组件，内容区 = 设定尺寸减 padding 与 border：避让 padding 加在固定高度的标题栏自身会挤占内容高度，加在外层容器则不会
- 〔适用情境 / 做法第 5 步〕NavDestination 自 API 11 默认 expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM])，Navigation 默认 expandSafeArea([SYSTEM, KEYBOARD, CUTOUT], [TOP, BOTTOM])：扩展的只是绘制区，不替前景避让
- 〔做法第 4 步〕fitsSystemWindows=true 时（视图没设 OnApplyWindowInsetsListener、类本身也没改写 insets 处理），View 缺省的 onApplyWindowInsets 把收到的系统窗口 insets 直接设成自己的四边 padding（取代布局里写的 padding）并把它消费掉；属性注释另注明只在非嵌入的 activity 中生效。视图能不能收到非零的 insets 取决于上游：窗口 decorFitsSystemWindows 为 true、且没有 SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN / SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION（透明状态栏、透明导航栏的窗口标志也隐含它们）时，框架的内容根已把系统栏 insets 消费掉，应用布局里的这个属性不起作用；窗口带这些标志、代码调了 setDecorFitsSystemWindows(false)，或在 Android 15（API 35）起的系统上 targetSdk ≥ 35 被强制 edge-to-edge 时，insets 往下传，第一层带这个属性的视图把它变成 padding，它的子视图收到的是消费后的。targetSdk < 30 时一个子视图消费后，排在它后面的兄弟视图也收不到；targetSdk ≥ 30 时兄弟视图各自收到父视图的 insets。material 的 AppBarLayout（1.4.0、1.14.0）在构造时设了自己的 OnApplyWindowInsetsListener，不走这套缺省 padding 逻辑。源端顶部 inset 可能由布局里带这个属性的那一层隐式消费
- 〔做法第 5 步〕hideTitleBar(value: boolean): NavDestinationAttribute，默认 false；API 13 起另有 hideTitleBar(hide: boolean, animated: boolean)，animated 默认 false
- 〔做法第 5 步〕全屏布局下根 Navigation 四向 expandSafeArea 时，NavDestination 的预设标题栏画进状态栏区域，不会自动避让
- 〔做法第 5 步〕NavDestination 未设置主副标题并且没有返回键时不显示标题栏；文档页首说明不建议在 NavDestination 上设位置、大小等布局相关属性，可能造成页面显示异常（举的例子是 zIndex 会覆盖系统设置的层级），没有单独点名 padding
- 〔例外与边界 / 做法第 5 步〕NavDestinationAttribute.title(value: string | CustomBuilder | NavDestinationCommonTitle | NavDestinationCustomTitle | Resource, options?: NavigationTitleOptions)，options 自 API 12；NavigationTitleOptions.barStyle?: BarStyle（API 12）默认 BarStyle.STANDARD，标题栏与内容区上下布局；BarStyle.STACK（API 12）时标题栏层叠在内容区上层；BarStyle.SAFE_AREA_PADDING（API 14）时标题栏高度作为内容区的 safeAreaPadding；NavDestination 的工具栏不支持设 barStyle
- 〔做法第 5 步〕Navigation 内部默认包含标题栏、内容区和工具栏，非首页的内容区显示 NavDestination 的子组件；padding(value: Padding | Length | LocalizedPadding)（默认 0，单位 vp）在组件内容和边框之间留出空间、影响组件内部内容的布局区域，设在内容区里某个子组件上时只影响这个子组件内部的布局
- 〔做法第 5 步〕全屏布局窗口（setWindowLayoutFullScreen(true)）里根 Navigation 四边 expandSafeArea、NavDestination 保持默认 expandSafeArea 并显示预设标题栏时，标题栏从窗口顶边排起、被状态栏盖住，返回键和菜单只剩底边几十 px 可点，BarStyle.STACK 叠在全屏内容上的标题栏也是这样；同样条件下只给内容区里的列设 top padding 时，标题栏位置不动；给 NavDestination 本身设 padding({ top: 状态栏避让高度 }) 时，标题栏、返回键和菜单整体排到状态栏以下（布局 bounds 里返回键的 top 不小于状态栏高度）
