<!-- lesson-3afdfe1ef6b520a63d37 · 由 lesson-a8452bfea5d42d3dcae3 那组卡重新归并 · 新建 -->

# Android 只铺到状态栏或按导航方式着色时，窗口逐边还原背景并分别测量底部避让

## 何时使用

提取 Activity 的窗口契约、配置手机主窗沉浸式布局或装配入口背景时。

## 适用情境

源端只用 LAYOUT_FULLSCREEN 配透明状态栏，或用双边 edge-to-edge，或根据三键、手势分支给导航栏着色。目标准备打开全窗沉浸式布局，代码把两条栏一并置透明、把背景扩到上下两边，或只读手势指示区来算底部留白。

## 例外与边界

- 导航栏在横屏贴侧边、未显示或窗口处于分屏时，底部高度只能说明有没有底部避让，颜色分支以该窗口实际可见的导航栏位置和模式为准。
- 本条的主窗颜色与布局接口用于非自由窗口的手机全屏主窗，分屏、自由窗口和其他不支持该配置的窗口按各自窗口布局实现。

## 原因

系统栏颜色、页面是否画到栏下面和前景 inset 是三项独立的行为。全窗沉浸会让原本止于导航栏上方的页面铺到底，单一底部避让类型也会漏掉另一种导航方式。

## 做法

1. 解析构建配置或间接属性里的 targetSdk，结合参照系统与生效主题按边登记延伸、背景和前景避让。只有 LAYOUT_FULLSCREEN 和透明状态栏、没有布局到导航栏下的标志或配置时，保留底栏实际底色与内容边界。有 LAYOUT_HIDE_NAVIGATION、enableEdgeToEdge() 或实际强制 edge-to-edge 时，按每栏实际背景与源端 inset 消费分别实现。
2. Android 15 及以上、targetSdk 至少 35 时默认生效强制 edge-to-edge，主题设置 windowOptOutEdgeToEdgeEnforcement=true 且参照系统仍接受时退出。Android 16 及以上对 targetSdk 至少 36 禁用退出。强制布局时状态栏颜色调用失效。源布局没有处理顶部 inset、参照图也显示工具栏从 y=0 绘制时，工具栏继续从窗口顶起。
3. 手机主窗采用 setWindowLayoutFullScreen(true) 时，背景只向源端确实延伸的边绘制。保留实色底栏时，在入口 Stack 的底边叠与底部 inset 等高、取源日夜主题对应底色且设 hitTestBehavior(HitTestMode.None) 的占位带，并让应避让的内容止于占位带上方。三键导航栏本身用 navigationBarColor 设置其源色。兼容主题在日夜都解析为黑底时取 #FF000000。显式主题或系统覆盖取生效色，手势区按源端实际色带或透底分支绘制。
4. 主窗初次布局及 avoidAreaChange 时重读 TYPE_SYSTEM 和 TYPE_NAVIGATION_INDICATOR 的 bottomRect.height，取较大值，换成 vp 下发。已有 windowSizeChange 可沿用作为重测时机。状态栏顶部从 TYPE_SYSTEM.topRect.height 取当前可见值，状态栏晚于尺寸变化隐藏时由避让回调再更新。
5. 源端以隐藏资源区分导航模式并只在三键分支着色时，把条件和效果写成可见契约。在已验证三键栏位于底边的手机全屏主窗上，用 TYPE_SYSTEM.bottomRect.height > 0 匹配可见底部三键栏，通过 setWindowSystemBarProperties 写源主题在该分支的颜色。源端若以背景色的 0.8 作为 alpha，日夜分别取生效背景 RGB 并用 #CC alpha。手势分支按源端透明或实色行为处理，收到避让变化时重新计算。

## 可选检查

- 有参照设备时，分别在手势、三键及旋转后对比上下栏底色、工具栏起点与底部操作区是否可见。

来源支持：3 张卡 · 已知 2 次迁移（部分未记录） · 已知 2 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台资源 android-34、android-36.1，源码 android-36.1，AOSP android-15.0.0_r1、android-16.0.0_r1，AndroidX Activity 1.8.0、1.12.4。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 做法第 1 步〕Android 未启用双边布局且 DecorView 仍适配系统窗体时，SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN 扩展上边，单独使用这一标志不会解除 DecorView 对可见导航栏的 inset 消费，SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION 或 decorFitsSystemWindows=false 会改变底边布局。
- 〔做法第 1 步〕在 Android 10 及以上的非浮动窗口，AndroidX Activity 的 enableEdgeToEdge() 在应用没有另设两栏样式时请求透明状态栏与手势导航栏，并由系统为三键导航栏提供对比底色，更早系统按 API 分支使用库预设的栏遮罩或半透明标志。
- 〔做法第 1、2 步〕Android 15（API 35）及以上运行的应用在目标版本至少 35 且应用没有另设可生效的 windowOptOutEdgeToEdgeEnforcement=true 时强制 edge-to-edge，Android 16 及以上对目标版本至少 36 禁用退出，目标 36 在 Android 15 仍可退出。
- 〔做法第 2 步〕在 Android 15 及以上的强制 edge-to-edge 分支中，PhoneWindow 忽略 setStatusBarColor 和 setDecorFitsSystemWindows，请求沿用铺满系统栏的布局，状态栏底色通常透明，主题对比保护另按系统规则绘制。
- 〔做法第 2 步〕目标版本为 35、运行在 Android API 36 且启用强制 edge-to-edge 时，根布局没有消费顶部 inset 的叠放工具栏从 y=0 画在透明状态栏下。
- 〔做法第 3 步〕Android 平台 Theme.Material.Light 与 Theme.Material 未覆写 navigationBarColor 时都取 @color/navigation_bar_default（平台 android-34、android-36.1 的 #00808080），在未强制 edge-to-edge 且设备 config_navBarDefaultTransparent=false 的兼容分支中 PhoneWindow 解析为 navigation_bar_compatible（@android:color/black，#FF000000），显式颜色或设备覆盖可改变结果。
- 〔做法第 3 步〕Android 源 Activity 目标版本为 34、仅给状态栏透明布局且没有设置底栏颜色时，参照设备取色显示底栏为不透明黑色。
- 〔原因 / 做法第 3 步〕非自由窗口模式的应用主窗可用 @kit.ArkUI 的 window.Window.setWindowLayoutFullScreen(isLayoutFullScreen: boolean): Promise<void>（API 9）切换沉浸式布局，true 允许内容与状态栏和三键导航栏重叠，false 由布局避让这两栏，窗口尺寸和位置不随该调用改变。
- 〔原因 / 做法第 3 步〕Stage 模型下 CommonMethod.expandSafeArea(types?: Array<SafeAreaType>, edges?: Array<SafeAreaEdge>): T（API 10，ArkUI 声明式组件通用属性）在边界与避让区重合时以 SafeAreaType.SYSTEM 和 SafeAreaEdge.TOP 或 BOTTOM 扩展所设节点的绘制区域，布局和父子节点的属性不被改写，固定尺寸或 auto 的节点仅能向 TOP 或 START 扩展。
- 〔做法第 3 步〕@kit.ArkUI 的 window.Window.setWindowSystemBarProperties(systemBarProperties: SystemBarProperties): Promise<void>（API 9）设置主窗状态栏和三键导航栏属性，在自由窗口及未处于全屏或最大化的模式有生效限制，子窗调用不生效。
- 〔做法第 3、5 步〕window.SystemBarProperties.navigationBarColor?: string（API 6）接受 RGB 或 ARGB 并控制三键导航栏的背景，窗口按沉浸式布局铺入手势指示区时，背景取该区域下方实际绘制的颜色。
- 〔做法第 3 步〕在入口叠层中，ArkUI 的 CommonMethod.hitTestBehavior(value: HitTestMode): T（API 9）取 HitTestMode.None 时组件自身不参与命中，也不会阻塞子节点、兄弟节点与祖先节点，无子项的装饰带因此不拦截周围触摸测试。
- 〔做法第 4 步〕@kit.ArkUI 的 window.Window.getWindowAvoidArea(type: AvoidAreaType): AvoidArea（API 9）返回四向 px 矩形，TYPE_SYSTEM（API 7）含状态栏和三键导航栏，TYPE_NAVIGATION_INDICATOR（API 11）描述底部导航避让区，文档注明三键显示时该避让区始终存在。
- 〔做法第 4 步〕@kit.ArkUI 的 UIContext.px2vp(value: number): number（API 12）将 getWindowAvoidArea 矩形高度的 px 转成布局使用的 vp。
- 〔做法第 4 步〕@kit.ArkUI 的 window.Window.on(type: 'avoidAreaChange', callback: Callback<AvoidAreaOptions>): void 与 off(type: 'avoidAreaChange', callback?: Callback<AvoidAreaOptions>): void（API 9）按避让区变化通知并注销回调，windowSizeChange 的 on/off（API 7）则使用 Callback<Size> 传递窗口尺寸。
- 〔做法第 4 步〕在手机全屏主窗的旋转测量中，状态栏显隐引起的避让区更新可晚于窗口尺寸变化。
- 〔做法第 5 步〕安卓框架资源 config_navBarInteractionMode 将 0、1、2 分别定义为三键、两键和纯手势，源端用值 2 区分手势时，其他值的含义取系统实际采用的交互模式。
