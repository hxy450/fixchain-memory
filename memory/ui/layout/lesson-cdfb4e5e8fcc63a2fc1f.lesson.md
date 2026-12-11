# 源逐边铺到系统栏或只隐藏状态栏时，按实际内容原点、挖孔和同步后的避让区布局

ID：`lesson-cdfb4e5e8fcc63a2fc1f` · 版本：5

[本主题](index.md)

## 何时使用

源 Activity 的内容在状态栏与导航栏之间，主题或代码只隐藏标题（FEATURE_NO_TITLE、NoActionBar），规格却从页面类型给 needs_immersive_safearea=true，或主窗开启全屏、透明栏、根扩展与逐页避让。源只设 LAYOUT_FULLSCREEN 与透明 statusBarColor，未让布局跨底边，而目标沉浸模板把 TOP、BOTTOM 都扩展、页面背景画进导航区时也适用。源只设 FLAG_FULLSCREEN 或 windowFullscreen，目标却隐藏全栏、四边扩展或仅用整窗高减底栏。源 Activity 的 Resources.getDisplayMetrics 或 Display.getSize/getMetrics 同时参与位图、网格或留白计算时也适用。Android 15+ 的实际非浮动源窗启用强制 edge-to-edge，根或祖先未消费顶 inset，Toolbar 沿 y=0 起而目标模板统一加 windowTopPadding 时也适用。源主题始终隐藏状态栏且运行时只切换导航栏，目标退出沉浸时同时打开两栏，也命中。

## 适用情境

用于决定 Stage 主窗是否跨系统栏布局，以及按源显隐、栏底、前景和内容原点落实同窗页面规格。覆盖上沿沉浸而底栏仍保留独立底色与内容边界的全尺寸或最大化 Stage 主窗。几何以实际 Activity 窗口和该取值 API 的尺寸为准，兼容挖孔避让、宽高比信箱边及参照原点。

## 例外与边界

- 源显示或隐藏哪条栏，与内容是否延伸到该栏下分别处理。实际 edge-to-edge 页、刻意隐藏系统栏的页和源有自绘栏背景的页走各自分支。已经等效的内容原点、颜色、图标和显隐沿用。
- 系统栏显隐和属性用受支持的全尺寸或最大化主窗配置，分屏、自由悬浮窗或子窗口沿用系统表现。手势指示条与三键导航栏分别按各自可配置能力处理。
- 已有实测窗口矩形，或源开启 edge-to-edge、自定义挖孔模式、可调整尺寸或设备宽高比覆盖时，使用实际边界。1.86 仅用于系统确实采用旧应用默认上限的分支。

## 原因

标题和 ActionBar 属于窗口装饰，系统栏布局与显隐由另一组配置控制。把无标题当沉浸会让棋盘钻到屏顶、标题栏吃掉内距，或把业务按钮额外推离底边。上沿跨过状态栏并不会同时把内容放进底栏。目标统一扩边会把页面底色泄到手势条后面。隐藏状态栏也可能使默认挖孔模式在该边留出窗口外区域，兼容截窗还会改变可用长边，因此只扣底栏会改变派生行数和位置。

## 做法

1. 先按实际 Activity 主题、Window 标志、WindowInsets 与参照窗口逐边决定显隐、铺展、底色和内容原点。只有 FLAG_FULLSCREEN/windowFullscreen 时隐藏状态栏，导航保持源模式且内容止于导航区内侧。几何读 Activity 的 app bounds 时走第 7、8 步。只有 FEATURE_NO_TITLE、NoTitleBar 或 NoActionBar 且两边仍由系统排布时为非沉浸，needs_immersive_safearea=false。将 LAYOUT_FULLSCREEN、windowTranslucentStatus/Navigation、透明底色、setDecorFitsSystemWindows(false) 与 enableEdgeToEdge 分别落实，单独 LAYOUT_FULLSCREEN＋透明状态栏只允许上边跨栏。Android 15 起读取实际构建变体的 targetSdk（含间接配置）及运行 API，默认强制路径要求 targetSdk≥35，并应用有效 opt-out。非浮动窗启用强制 edge-to-edge 时状态栏透明，旧 statusBarColor 与 colorPrimaryDark 不再决定该栏底。Android 16 且 targetSdk≥36 的非浮动路径不能靠旧 opt-out 退出。源全屏主题一直隐藏状态栏而运行时只切导航时，分别记录两个状态的可见栏，第 3 步按当前窗口和导航模式重放。
2. 主窗内容由系统栏边界排布时，用实际 WindowStage 主窗的 `setWindowLayoutFullScreen(false)`（API 9+），页面根保留 SafeAreaType.SYSTEM 的避让，源挖孔在窗口外时同时保留 SafeAreaType.CUTOUT 的避让，移除这条路径为沉浸新增的上下 inset 和专用桥接，内容根使用源有效窗口背景。确实跨栏的前景只在承载它的层消费实际剩余避让。
3. 逐栏还原可见性和有效前景。在支持相应配置的全尺寸或最大化手机主窗，源横竖屏均显示两栏且导航为三键时，用 `setWindowSystemBarEnable(['status','navigation'])` 显式保持两栏。源只隐藏状态栏的可配置主窗，API 11 起调用 setSpecificSystemBarEnabled('status', false)，维持现行导航模式的三键栏或手势提示。API 9–10 的可配置三键模式可用 setWindowSystemBarEnable(['navigation'])。空数组会同时隐藏状态和三键栏，手势指示条按实际设备能力单独对齐。源实为不透明黑栏白字时，用 `setWindowSystemBarProperties` 为受支持的两栏写 #FF000000 底及 #FFFFFFFF 前景。其它主题或模式使用其实际值。把窗口级设置接到已就绪主窗，例如 loadContent 完成回调。源常隐状态栏且沉浸开关只切三键导航时，API 9 起的受支持主窗进入时传 []、退出时传 ['navigation']，窗口晚到时对实际主窗应用最后请求的状态。源控制的是手势指示条且设备支持时，API 11 起按该状态单独设 navigationIndicator，状态栏继续关闭。
4. 源固定高标题栏在系统提供的内容区内时，直接用源高度。在实际沉浸并需保住栏内容高度时，把顶部避让加到栏外，或将外高增加同量再设顶部 padding。处于实际跨栏窗且源根或祖先未消费顶部 inset，叠放 Toolbar/业务前景从窗内实际 y=0 起时，撤掉该前景的 windowTopPadding。有需要前景避让的结构标记时将该页标为 needs_immersive_safearea=false，保留窗的全屏以及源确实消费 inset 的其它层。
5. 需要 Stage 主窗跨栏时，在已就绪主窗用 setWindowLayoutFullScreen(true) 并仅将页面背景铺到源确实覆盖的边，前景在对应层避让。若源底边保留独立不透明栏，保持内容和业务背景在其上，在支持三键导航栏着色的模式写实际 navigationBarColor。手势模式或窗口配置不能给底栏独立着色且目标仍铺到底时，在全窗根叠一个与实测底部避让等高、取源栏底色、无手势处理且 HitTestMode.None 的装饰层，并让业务内容止于其上。
6. 源低目标 SDK、未设 navigationBarColor、未强制 edge-to-edge 且设备 config_navBarDefaultTransparent=false 并命中平台兼容黑底时，导航栏浅深同用 #FF000000。主题已覆写或手势/三键模式表现不同，用该模式的实际值和对应 base、dark 资源。源底栏确实透明且内容在其下绘制时，让实际背景延伸到底，同时按源范围避让可点前景。
7. 源几何经 Activity 上下文取尺寸时，用参照机实际调用值与 adb shell dumpsys window windows 中的活动窗 frame／可得的 app bounds、状态／导航模式和挖孔位置相互对照。源没有显式挖孔模式而 DEFAULT 兼容窗口确实避开挖孔时，把该边留在内容区外。源 targetSdk<26、不可调整尺寸且应用和活动均无 android:maxAspectRatio 或 android.max_aspect 覆写时，若设备实际执行默认兼容限制，长边以短边 × 1.86 为上限。另有有效上限时用实得值与对齐，外留区用实测源色。
8. Stage 从同一个已就绪主窗读取 getWindowProperties().windowRect 和 getWindowAvoidArea 的 TYPE_CUTOUT、TYPE_SYSTEM、TYPE_NAVIGATION_INDICATOR，统一成窗口 px。对同边重叠取最大，只扣源要求避让且当前内容框仍覆盖的部分，再按源有效宽高比和对齐限制剩余区域的长边。同一个内容矩形驱动背景、画布、触点偏移、留白和源尺寸公式，布局换算为 vp。从已就绪主窗在 windowSizeChange 和 avoidAreaChange 两处触发同一重算，再依最新区域发布，不将先到的窗口尺寸当成栏显隐已经生效。解绑用原回调。

## 可选检查

- 核源与目标上沿内容起点，并按实际导航模式比较底栏色和底部首个可操作元素。
- 对照源参照机窗口测量与实际几何取值，核顶/底挖孔或导航边、截窗轴和偏移，并比依整数截断得到的格数、空行或首末位置。

来源支持：6 张卡 · 已知 3 次迁移（部分未记录） · 已知 3 个应用（部分未记录）

## 来源（按需复核）

- [case-0a77d32c850d4767a2d4](../../../store/cases/case-0a77d32c850d4767a2d4/f1b0f704ea098891e19e7e62141a77777b9fac05a89eb4bc2d242d1b6b17917f.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`f1b0f704ea098891e19e7e62141a77777b9fac05a89eb4bc2d242d1b6b17917f`
- [case-0ad4c0a7a8504a2d412a](../../../store/cases/case-0ad4c0a7a8504a2d412a/b239a61131dcc4ce2e23ba1520c774a69fd77781af70cef6a63d934e18f095c9.json) · 结论：diagnosis, recommendation:4
  卡片版本：`b239a61131dcc4ce2e23ba1520c774a69fd77781af70cef6a63d934e18f095c9`
- [case-11e45f7bea96bac1c5b5](../../../store/cases/case-11e45f7bea96bac1c5b5/263a41a9f4b0938d139f6cc94479f8613606ed593358dc8c1d8e420101b7f820.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`263a41a9f4b0938d139f6cc94479f8613606ed593358dc8c1d8e420101b7f820`
- [case-af09311d7897ca1af0cd](../../../store/cases/case-af09311d7897ca1af0cd/7fde16139bd54aa34665e50092f9effbfc31099aa437f126371778695bf3704c.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5, recommendation:6
  卡片版本：`7fde16139bd54aa34665e50092f9effbfc31099aa437f126371778695bf3704c`
- [case-bbb49cc9ec510f04eb33](../../../store/cases/case-bbb49cc9ec510f04eb33/30bc8c5f48ca1bb3364ca8cd4bb74dad4fe323222a7076820e9bc64230cf4f1b.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4, recommendation:5
  卡片版本：`30bc8c5f48ca1bb3364ca8cd4bb74dad4fe323222a7076820e9bc64230cf4f1b`
- [case-c4e98fefcf3a1a74e62e](../../../store/cases/case-c4e98fefcf3a1a74e62e/843c7274d8afd8a4554b447f768fec19e69332ec008b26b9e81c1032db2d4322.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4, recommendation:5
  卡片版本：`843c7274d8afd8a4554b447f768fec19e69332ec008b26b9e81c1032db2d4322`
