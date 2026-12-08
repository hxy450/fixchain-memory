<!-- lesson-d4bcd4d8be0a94d9c90b · 由 lesson-0e1c846868f2683cc280 那组卡重新归并 · 新建 -->

# 源端仅去标题栏、仅藏状态栏或启用 edge-to-edge 时，逐边还原栏显隐、内容起点与应用窗口尺寸

## 何时使用

规格提取或主窗口实现阶段，Android 普通 Activity、全屏旗标窗口或 edge-to-edge 窗口被统一套成 ArkUI 沉浸布局，或源几何公式被换算成整屏尺寸减底栏时。

## 适用情境

从生效主题和运行时代码读取窗口标志，从构建配置读取 targetSdk，再按参照机运行版本分别确定状态栏、导航栏是否显示，背景和前景是否延伸，以及 Activity 内容区的大小和偏移。

## 例外与边界

- 浮动窗口、多窗口和设备覆盖策略下按参照窗口的实测区域定几何，主窗口全屏或最大化模式的栏显隐接口有生效范围。
- 源端导航栏另有独立的显隐调用时按该调用切换，状态栏沿用自己的显隐规则。
- 源布局或宿主确实消费了顶部 inset 时，把该份 inset 放回源端的消费层并保持工具栏内容高度，若由固定高标题栏承接则加高外框或把 inset 放在外层。

## 原因

去标题栏、隐藏一条系统栏以及把布局铺进系统栏是三个独立的窗口状态，Android 的挖孔策略和旧应用宽高比还能让应用窗口比屏幕更小。

## 做法

1. 源窗口止于两栏时保持非沉浸，包含仅用 FEATURE_NO_TITLE 或 windowNoTitle 去标题的情况。源只用 FLAG_FULLSCREEN、windowFullscreen 或 hide(statusBars()) 隐藏状态栏时保留导航栏及其边界，源实际逐边延伸或启用强制 edge-to-edge 时复现各边背景与前景的位置。
2. 窗口就绪后，普通非沉浸分支用 setWindowLayoutFullScreen(false) 和 setWindowSystemBarEnable(['status', 'navigation']) 明确两栏可见，横屏也核对显示。用 setWindowSystemBarProperties 按生效源主题设置栏色与图标色，页面根承接源窗口底色，已经由窗口避让的边去掉根节点扩展和页面 inset。
3. 源只藏状态栏时用 setSpecificSystemBarEnabled('status', false)，让内容框止于仍可见的导航栏内缘。源端运行中只切换导航栏时，绑定源状态，窗口就绪后重放一次，当只控制三键栏时用 setSpecificSystemBarEnabled('navigation', visible)，手势指示条有独立源行为且设备支持时才用 navigationIndicator。
4. 有逐边延伸时按源把需要延伸的边落实到背景或内容层，同时用运行 API、targetSdk 与生效主题的 windowOptOutEdgeToEdgeEnforcement 判定平台强制规则。强制 edge-to-edge 且根 fitsSystemWindows=false、祖先和页面不消费顶部 inset 时，让透明栏下工具栏从 y=0 开始，结构检查强制顶避让时将该分支登记为豁免，例如标记 needs_immersive_safearea=false。
5. 旧全屏 Activity 以 Activity Resources 的 DisplayMetrics、该 Activity 的 Display.getSize 或 getMetrics 定几何，或参照机出现挖孔留边或长边截窗时，从参照机 dumpsys window 的 Activity 窗口配置（含 mAppBounds）和实际读到的宽高确认内容框，同时解析主题和代码的挖孔模式、清单的 resizeableActivity、maxAspectRatio 和 android.max_aspect。
6. 以 getWindowProperties().windowRect 和 getWindowAvoidArea 的 TYPE_CUTOUT、TYPE_SYSTEM、TYPE_NAVIGATION_INDICATOR 构建内容框。只扣除窗口框尚包含且源对应位置不绘制的边，同边重叠范围扣一次，源实测受最大宽高比约束时将长边截到短边乘上限并按实测对齐，由窗口底色承接留边。
7. 把所有依赖源宽高的几何公式接到内容框的像素宽高，保留取整顺序和原点，再把派生尺寸换成布局单位。验收时用参照机内容框代入公式对照格径、行数等整数。

来源支持：5 张卡 · 已知 2 次迁移（部分未记录） · 已知 2 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 android-36.1 框架源码；AOSP 窗口策略；平台资源 android-30/34/36；参照机运行表现见卡。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 做法第 1、3 步〕Window.FEATURE_NO_TITLE 关闭窗口标题装饰；WindowManager.LayoutParams.FLAG_FULLSCREEN 隐藏状态栏，PhoneWindow 将生效主题 windowFullscreen 映射为同一旗标；WindowInsetsController.hide(Type.statusBars()) 也只指定状态栏，导航栏另有显隐和布局标志。
- 〔做法第 1、4 步〕SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN 与 SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION 分别允许按状态栏、导航栏隐藏时的几何布局；显示相应系统栏本身不等于把布局收回到栏内。
- 〔做法第 2、4 步〕从 @kit.ArkUI 导入 window，Window.setWindowLayoutFullScreen(isLayoutFullScreen: boolean): Promise<void> 自 API 9 起用于应用主窗口或子窗口；生效时 true 允许布局与状态栏和三键栏重叠，false 使布局避让这两栏；OpenHarmony 5.1.1 起的 PC/2in1 和电脑模式有不生效限制。
- 〔做法第 2、3 步〕从 @kit.ArkUI 导入 window；主窗口在全屏或最大化模式可调用 API 9 起的 Window.setWindowSystemBarEnable(names: Array<'status' | 'navigation'>): Promise<void>，['status', 'navigation'] 显示状态栏和三键栏，['navigation'] 只列出三键栏，[] 两栏均隐藏；API 11 起 Window.setSpecificSystemBarEnabled(name: SpecificSystemBar, enable: boolean, enableAnimation?: boolean): Promise<void> 仅设置指定栏，动画参数自 API 12 起可选、缺省 false，完成回调早于实际显隐完成。
- 〔例外与边界 / 做法第 3 步〕SpecificSystemBar 自 API 11 起声明 'status'、'navigation' 与 'navigationIndicator'；前两项分别控制状态栏和三键栏，最后一项为底部导航，OpenHarmony 文档注明设备不支持该项；具体设备能力需以实测为准。
- 〔例外与边界 / 做法第 4 步〕Android 15 起 targetSdk 至少为 35 的普通非浮动 Activity 在主题未设置有效豁免时强制 edge-to-edge，生效时 decor 不自动为系统栏缩内容区，状态栏背景透明且 statusBarColor 无效，挖孔按 ALWAYS 处理；Android 15 的 windowOptOutEdgeToEdgeEnforcement 可退出强制，Android 16 起在 targetSdk 至少为 36 时该属性失效。
- 〔做法第 4 步〕强制 edge-to-edge 的 Activity 根布局未消费顶部 inset，叠放在满铺内容上的工具栏在参照机从窗口顶 y=0 起绘制，状态栏透明。
- 〔做法第 5、6 步〕Android 9 起，主题和代码未设 layoutInDisplayCutoutMode 时取 DEFAULT；未强制 edge-to-edge 时，DEFAULT 会随系统栏对挖孔的覆盖条件调整可用范围，顶部 FLAG_FULLSCREEN 隐藏状态栏的窗口不能据 DEFAULT 假定可伸入顶部挖孔；SHORT_EDGES、ALWAYS 与 NEVER 各有独立策略。
- 〔做法第 5、6 步〕Android 8.0 起，按清单解析且不可调整大小的 Activity，若 Activity 与 application 均无有效 maxAspectRatio 或 android.max_aspect，targetSdk < 26 时最大长短边比缺省为 1.86，targetSdk ≥ 26 无此缺省上限；可调整大小的 Activity 忽略该上限。
- 〔做法第 5、7 步〕Activity 上下文关联的 Display.getSize(Point) 和 getMetrics(DisplayMetrics) 读取应用指标，配置里有 appBounds 时 DisplayInfo 用其像素宽高；Activity Resources 的 DisplayMetrics 也经资源配置取应用指标，并可能受兼容性缩放影响，非 Activity 上下文和真实屏幕尺寸走不同分支。
- 〔做法第 5、6 步〕从 @kit.ArkUI 导入 window；API 9 起 Window.getWindowProperties(): WindowProperties 返回 windowRect，Window.getWindowAvoidArea(type: AvoidAreaType): AvoidArea 返回四边 Rect，Rect 的位置及宽高使用整数 px；TYPE_SYSTEM 包含状态栏及三键栏，TYPE_CUTOUT 是挖孔区域，API 11 起 TYPE_NAVIGATION_INDICATOR 是底部导航区域。
- 〔标题 / 做法第 5、6 步〕旧 targetSdk 的非 edge-to-edge Activity 仅以 FLAG_FULLSCREEN 隐藏状态栏、默认挖孔策略且受 1.86 上限时，参照机竖屏 1080 px 宽的应用框为 1080×2009 px，顶端挖孔留黑且底部导航可见。
- 〔做法第 6、7 步〕全屏目标窗口只扣除底部导航占用时，整数行数公式在参照窗口和目标窗口分别得到 7 与 8；目标内容区再计挖孔和 1.86 上限的实测高度为 2455 px（宽 1320 px），公式得到 7。
- 〔例外与边界 / 做法第 2 步〕普通固定 height 的组件内容高度为 height 扣除 padding 和边框，上下 inset 放进同一个固定高度时占用原有内容高度。
- 〔做法第 2 步〕API 9 起，@kit.ArkUI 的 Window.setWindowSystemBarProperties(systemBarProperties: SystemBarProperties): Promise<void> 接受 statusBarColor、statusBarContentColor、navigationBarColor 与 navigationBarContentColor，显式内容色优先于对应高亮标志，导航属性作用于三键栏。
