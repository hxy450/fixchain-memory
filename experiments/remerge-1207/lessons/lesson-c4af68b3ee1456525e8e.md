<!-- lesson-c4af68b3ee1456525e8e · 由 lesson-74d535afb21b2270119e 那组卡重新归并 · 改写库里的 lesson-c4af68b3ee1456525e8e -->

# Android 系统启动窗使用自适应图标时，按底板可见性生成启动 PNG，底色跟随入口主题

## 何时使用

迁移 Android 12+ 的图标型系统启动画面时，源端未自定义启动图标且使用 adaptive-icon，目标 UIAbility 的简易启动页还引用模板 startIcon 或底色。

## 适用情境

源入口 Activity 使用自己的主题，未设时继承应用主题。源启动画面可以显示自适应图标的前景或带遮罩底板的整图；目标简易启动页独立取 startWindowIcon、startWindowBackground，浅色与深色都可能留着模板资源。

## 例外与边界

- 源端用 windowSplashScreen* 或 SplashScreen API 自定义启动视觉时按实际启动配置迁移；仅自定义底色时，图标仍按该生效底色下的可见分支取。
- 目标 UIAbility 已配置增强 startWindow 时改其生效的 profile。

## 原因

系统启动窗的图标与底色分别受 Android 启动逻辑和入口主题决定。鸿蒙简易启动页使用独立资源并按实际大小居中，桌面图标或页面背景的更新不会同步到启动窗。

## 做法

1. 源端是自适应图标的系统启动画面、且目标 startWindowIcon 或 startWindowBackground 仍指模板时，以入口 Activity 的主题与启动图标为源，替换简易启动页仍指向模板的引用。主题优先取 Activity 的配置，未设则取 application 主题。
2. 图标只显示前景时取自适应图标的前景矢量或最高密度前景 PNG，可见底板时保留前景与底板并按源遮罩裁切。已核 AOSP Android 12、16 中，前景存在、底板简单且未指定图标底板色，并且底板接近启动底色或底板为灰色而前景与启动底色有对比时，取前景，其余取带底板的整图。
3. 启动底色取生效的 windowSplashScreenBackground，未设且实际窗口背景为不透明纯色时取 windowBackground。用 base、dark 同名颜色资源承载浅深两态，固定浅色主题两处同值；标准 AppCompat DayNight 在主题链未覆写且落在已核 Material 平台主题链时为浅 #FAFAFA、深 #303030，标准 MaterialComponents DayNight 在已核 1.12.0、1.14.0 非 Bridge 同条件下为浅 #FFFFFF、深 #121212。其他父主题、版本或有覆写时取该版本的实际颜色，暂缺时在资源映射中登记缺口。
4. 按源启动图标的显示尺寸和目标屏密度生成独立启动 PNG。按 Android 启动图标标准取设计画布时，有图标底板为 240dp 见方、圆形可见区直径 160dp，无底板为 288dp 见方、圆形可见区直径 192dp；以源端实际可见区校准成品，保留原有圆形或其他遮罩。

来源支持：3 张卡 · 3 次迁移 · 3 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台资源 android-36.1、android-37.0（标准手机主题）；AOSP Android 12、16；appcompat 1.0.0、1.8.0；Material Components 1.0.0、1.12.0、1.14.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 例外与边界 / 原因 / 做法第 1、4 步〕简易启动页的 startWindowIcon 是媒体索引，图标按实际大小居中且不随窗口尺寸缩放；startWindowBackground 是背景颜色索引。从 API 20 起配置增强 startWindow 的 UIAbility，由 profile 控制这两项视觉表现，简易字段不生效。
- 〔适用情境 / 原因 / 例外与边界 / 做法第 1、3 步〕在 AOSP Android 12、16 的图标型系统启动画面中，主题的 windowSplashScreenAnimatedIcon 优先；没配置时从启动 Activity 取得图标。windowSplashScreenBackground 优先提供启动底色，没设时从 windowBackground drawable 估算底色，不透明纯色窗口背景给出其原色。
- 〔适用情境 / 做法第 1、3 步〕Android Activity 未指定主题时使用应用主题；指定主题时使用自身主题。
- 〔适用情境 / 做法第 2、4 步〕Android 8.0（API 26）起的 adaptive-icon 以前景、背景作为两层，每层设计为 108×108dp，中央 72×72dp 是遮罩的视口，四周各 18dp 留给系统效果；具体遮罩轮廓由设备配置决定。
- 〔原因 / 做法第 2 步〕AOSP Android 12 和 16 的图标型系统启动画面在使用自适应图标时，当前景存在、底板简单、未设自定义图标底板色，且底板接近启动底色或底板为灰色而前景与启动底色有对比时绘制前景；条件不成立时绘制带底板的整张自适应图标。
- 〔做法第 3 步〕普通手机的主题链没有覆盖 windowBackground 或 colorBackground 时，appcompat 1.0.0、1.8.0 的 Theme.AppCompat.DayNight 及其 NoActionBar、DarkActionBar 变体在 android-36.1、android-37.0 的标准框架主题中，日间通过 Theme.Material.Light → background_material_light → material_grey_50 得到 #FFFAFAFA，夜间通过 Theme.Material → background_material_dark → material_grey_850 得到 #FF303030；Light 变体昼夜为同一浅色。
- 〔做法第 3 步〕普通手机的主题链未覆盖 windowBackground 或 colorBackground 时，Material Components 1.12.0 与 1.14.0 的标准非 Bridge Theme.MaterialComponents.DayNight 及其 NoActionBar、DarkActionBar 变体日间以 design_default_color_background 得 #FFFFFF，夜间以 design_dark_default_color_background 得 #121212；1.0.0 未定义 DayNight 主题，Light 和暗色标准父主题各继承 AppCompat 的背景链。
- 〔做法第 3 步〕HarmonyOS 色彩模式或语言限定资源与设备配置一致时优先匹配该目录；若目录或资源项无匹配便从 base 取值，base 和 dark 可以配置同名颜色索引的两种取值。
- 〔做法第 4 步〕Android 系统启动图标设计规格中，有图标底板的图为 240×240dp，内容适配直径 160dp 的圆；无图标底板时为 288×288dp，内容适配直径 192dp 的圆。实际显示会受图标绘制分支和系统缩放影响。
