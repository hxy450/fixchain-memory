# 启动窗按源端实际启动画面映射：未自定义 SplashScreen 时图标取自适应图标前景层、底色取源主题背景，深色目录不留模板黑底

## 何时使用

资源前置与应用身份迁移阶段，为目标启动窗（module.json5 的 startWindowIcon / startWindowBackground）选定图标与底色资源时

## 适用情境

也包括源端用 windowSplashScreen* 声明了动画图标、图标底色或品牌图。源工程（如 targetSdk 35）未定义 windowSplashScreen* 主题属性，在 Android 12+ 设备上显示系统启动画面；启动器图标是 adaptive-icon（前景层加背景）；主题是没有夜间变体的 Light 系主题，或 AppCompat 等库的 DayNight 主题（窗口背景取库默认的浅、深两态）；目标工程仍是脚手架 startIcon 与 start_window_background（base 白、dark 黑），身份技能只写“复制前景或 ic_launcher”。“源主题”指启动器 Activity 的 android:theme，它没设时才取 application 的主题。#FAFAFA、#303030 只是 AppCompat 一系 DayNight 在主题链没有覆盖 windowBackground 时的默认值：Theme.MaterialComponents.DayNight 一系在 API 21 起默认为日间 #FFFFFF、夜间 #121212，Material3 等其他主题族也按应用依赖的库版本另行解析，不套 AppCompat 的值。

## 例外与边界

- 源端用 windowSplashScreen* 属性或 SplashScreen API 自定义了启动画面，按其声明映射：windowSplashScreenBackground（含 values-night 里同名主题的取值，常写成 ?attr 主题色）在浅、深两套主题下各自解析出颜色，写进启动窗实际引用的颜色资源名（API 20 起配了 startWindow 启动页 profile 时是 profile 里的 startWindowBackgroundColor，没配时是 module.json5 的 startWindowBackground；compatibleSdkVersion 低于 20 又配了 profile 时两处引用的颜色都写）的 base 与 dark 同名键；从色板批量生成深色资源时这个键不在色板令牌里，要单独补上，缺了深色下回落 base 的模板白底

## 原因

这类应用的 Android 12+ 启动画面由系统按主题背景与自适应图标绘制，旧版栅格 launcher 图不会出现，浅色主题也不会随系统深色变黑。把启动窗当作“替换模板图标”，会选到旧版栅格图、保留模板白底，并把“源端无夜间资源”误读成“保留模板夜间黑底”。

## 做法

1. 源端未自定义启动画面时（自定义的见末步），启动窗图标取自适应图标的前景层（最高密度的前景 PNG 或矢量），不用旧版栅格 launcher 图；底色取源主题的窗口背景色，base 与 dark 目录都写入：源主题无夜间变体时 dark 写同一浅色；DayNight 主题时 base、dark 分别取库默认的浅、深窗口背景（AppCompat DayNight 为 #FAFAFA 与 #303030）。
2. 主题底色来自 AppCompat 等库的默认值时，到库资源或构建产物（如 aapt2 dump）取确切色值；暂时取不到就在资源映射中登记待核项，不记为“模板保留”。
3. 目标启动窗按图片像素居中显示（来源观察），按源端启动画面中图标的显示尺寸（Android 12 规范中无图标底板为 288dp 见方）乘目标屏密度准备像素，不直接拷贝低分辨率栅格图。
4. 源端用 windowSplashScreen* 自定义启动画面时，逐属性各写目标落点，不只填图标和底色两格：windowSplashScreenAnimatedIcon（只播一次并停在终态的 animated-vector，静态图取末帧即各 objectAnimator 的 valueTo，不取基础矢量）、windowSplashScreenIconBackgroundColor、windowSplashScreenBrandingImage、windowSplashScreenBackground；做不到的项（如图标动画）单独登记差异。目标 API 20 及以上用 module.json5 UIAbility 的 startWindow 指向启动页 profile（startWindowAppIcon、startWindowBrandingImage、startWindowBackgroundColor），配置后 startWindowIcon/startWindowBackground 不生效；图标底板没有对应字段，合成进图标位图。

来源支持：5 张卡 · 5 次迁移 · 5 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 android-36、android-37.0 的平台资源；android-36.1 的源码；androidx.appcompat:appcompat 1.1.0、1.7.0、1.8.0；AOSP platform/frameworks/base 的 WM Shell 启动窗口源码 android-12.0.0_r1、android-16.0.0_r1、android-17.0.0_r1；2026-12-27 另核 androidx.core:core-splashscreen 1.0.1、1.2.0；AOSP frameworks/base android-16.0.0_r1（AssetManager2、WM Shell 启动窗口、ValueAnimator）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 原因〕源端 targetSdk 不低于 31、主题没有写 windowSplashScreen* 属性时，在 Android 12 及以上设备上启动画面由系统按主题窗口背景和自适应图标绘制，旧版栅格 launcher 图（如大尺寸 logo PNG）不会出现
- 〔例外与边界 / 做法第 1 步〕安卓主题属性 windowSplashScreenAnimatedIcon 替换启动窗中央的图标（动画 drawable 会播放动画）；windowSplashScreenBackground 是启动画面背景色，主题没有设置时系统从 windowBackground 计算
- 〔做法第 1 步〕安卓自适应图标的前景、背景两层都按 108×108dp 绘制，只有中央 72×72dp 出现在遮罩视口内，四周各 18dp 留给系统做遮罩和视觉效果
- 〔适用情境 / 做法第 1、2 步〕主题链上没有任何一层覆盖 windowBackground 时：平台 Theme.Material.Light 的 windowBackground 为 ?attr/colorBackground，解析到 background_material_light = material_grey_50 = #fffafafa；appcompat 的 Light 主题在 API 21 起经 Platform.V21.AppCompat.Light 继承 android:Theme.Material.Light.NoActionBar，取到同一个 #fffafafa（appcompat 1.1.0、1.8.0 相同）
- 〔适用情境 / 做法第 1、2 步〕应用主题是 Theme.AppCompat.DayNight 且主题链上没有覆盖 windowBackground 时（appcompat 1.7.0、平台 android-36 资源）：日间为 #fffafafa（Theme.Material.Light 的 background_material_light），夜间为 #ff303030（Theme.Material 的 colorBackground = background_material_dark = material_grey_850）
- 〔何时使用 / 做法第 1 步〕module.json5 abilities 里的 startWindowIcon（启动页面图标资源索引）和 startWindowBackground（启动页面背景颜色资源索引，如 $color:red）都不可缺省，取值不超过 255 字节；同一 UIAbility 配置了 startWindow 标签时这两项都不生效
- 〔做法第 1 步〕简易启动页的 startWindowIcon 用于展示应用图标，不会随窗口尺寸缩放
- 〔原因 / 做法第 1 步〕resources 下深色模式的限定词目录名为 dark：base/element/color.json 与 dark/element/color.json 里定义同名颜色时，深色模式下取 dark 里的值；dark 目录里没有这一项时回落到 base 里的值
- 〔例外与边界〕Android 12 起系统画启动画面时用的主题（WM Shell 启动窗口代码，android-12.0.0_r1、android-16.0.0_r1、android-17.0.0_r1 相同）：这次启动带了单独的启动主题（StartingWindowInfo.splashScreenThemeResId 非 0）时取它，否则取启动 Activity 的主题（ActivityInfo.getThemeResource：Activity 没设 android:theme 时为 application 的主题），都没有时用 Theme.DeviceDefault.DayNight。画启动画面的上下文按任务配置的日夜建：16、17 在任务 Configuration 的 uiMode 日夜位与包上下文不同时改用任务配置；12 在两者有任何公开差异、且按任务配置解析这套主题的 windowBackground 能取到 drawable 时才改用任务配置，取不到时仍用包上下文。所以系统处于深色时 values-night 里的同名主题和资源生效
- 〔例外与边界〕系统取启动画面背景色时，在上面那个带主题的上下文上 obtainStyledAttributes(Window 属性组) 读 windowSplashScreenBackground（format=color；平台 Theme 里默认 @color/transparent，即 #00000000，平台别的主题不另设）：主题里写成 ?attr/某主题属性 时按这套主题（深色时含 values-night 的取值）解析成颜色；读到的颜色值不为 0 时以它为准；为 0 时（没设、设成透明，或 ?attr 在主题里解析不到、getColor 抛异常后按默认透明处理）改从 windowBackground 的 drawable 估算颜色。windowBackground 没设（16、17 还包括取不到 drawable）时，或用来估算的那个颜色或 drawable 透明时（12：完全透明；16、17：完全不透明的像素不到一半，纯色即不透明度低于 50%），用 WM Shell 资源 splash_window_background_default：系统浅色时 #FFFFFF，系统深色时 #000000（values-night）。android-17.0.0_r1 另在强制反色功能打开（forceInvertColor 开关打开、UiModeManager 的反色状态为 FORCE_INVERT_TYPE_DARK）时，把得到的浅色背景反转明度成深色。以上 android-12.0.0_r1、android-16.0.0_r1、android-17.0.0_r1 相同，差别如括号里所注
- 〔做法第 4 步〕module.json5 abilities 的 startWindow（如 "$profile:start_window"，从 API 20 开始支持）指向 resources/base/profile 下的 json。字段：startWindowBackgroundColor（$color，不可缺省）；startWindowAppIcon（$media，窗口上部，展示区域由系统按窗口尺寸取 128vp、192vp 或 256vp 见方，图按宽高比缩放到完全显示）；startWindowIllustration（与图标同时配置时只显示图标）；startWindowBrandingImage（窗口下部，超出展示区域时保持宽高比缩小、否则原尺寸，窗口高度不足 300vp 时隐藏）；startWindowBackgroundImage 与 startWindowBackgroundImageFit（默认 Cover）；startWindowType（仅 PC/2in1 或平板自由多窗）。字段表和 SDK 的校验 schema 都没有图标底色字段
- 〔例外与边界 / 做法第 4 步〕启动页资源支持 base 与 dark 分别配置同名颜色和图片；文档写启动页深浅色模式仅跟随系统深浅色模式。SDK 的 startWindow.json 校验 schema 另列 startWindowColorModeType（FOLLOW_SYSTEM 为默认值、FOLLOW_APPLICATION），文档没有写这个字段的行为和起始版本
- 〔做法第 4 步〕windowSplashScreenBackground、windowSplashScreenAnimatedIcon、windowSplashScreenBrandingImage、windowSplashScreenIconBackgroundColor 都是 API 31 起的 android: 主题属性。AOSP 启动窗口代码（android-16.0.0_r1）里：品牌图作为 200dp×80dp 视图的背景铺满这个框（不保持宽高比），距底 60dp；自定义图标画在图标尺寸 1.5 倍的画布上、按系统图标蒙版裁切：图标底色非透明且与启动背景色不同时，画布 240dp、底色和可见范围是中央 160dp；图标底色没设、透明或与背景色相同时，画布 288dp、可见范围是中央 192dp；windowSplashScreenAnimatedIcon 给的是 adaptive-icon 时不画图标底色（画布和可见尺寸仍按这两种情形）
- 〔适用情境 / 做法第 4 步〕源启动主题继承 androidx.core:core-splashscreen 的 Theme.SplashScreen 时，应用按库的兼容属性写的是不带 android: 前缀的 windowSplashScreenBackground、windowSplashScreenAnimatedIcon（Theme.SplashScreen.IconBackground 变体另有 windowSplashScreenIconBackgroundColor），库没有品牌图的兼容属性。应用没写前两个兼容属性时，两段系统结果不同：API 31 以下取库 values 里的默认（底色 ?android:colorBackground、图标 @android:drawable/sym_def_app_icon，由库设的 windowBackground 画出）；API 31+ 命中库 values-v31 那份 Theme.SplashScreen，它只把同名 android: 属性指向兼容属性、不带这两个默认值，应用没写哪个，哪个 android: 属性就等于没设：没写图标的用应用图标；没写底色的按主题的 windowBackground 估算（应用主题另设了 android:windowBackground 时取它；没另设时沿父链到平台 Theme.DeviceDefault.DayNight 的 ?colorBackground：android-36 资源下浅色 #ffeeedf4、深色 #ff1e1f25，其他系统版本和设备上可以不同；应用主题另设 android:colorBackground 时以应用的为准）
- 〔适用情境 / 例外与边界〕同名 style 在 values 和 values-v31 里各有定义时，系统按设备配置只取最匹配的那一份，连同它写的 parent，两份的条目不合并：API 31+ 命中 values-v31 那一份时，只写在 values 那份里的 windowBackground（如 layer-list）不生效，窗口背景来自 v31 那份的条目或它的 parent 链；没有 values-v31 那一份时，API 31+ 仍用 values 里的主题，没设 windowSplashScreenBackground 时启动画面底色从它的 windowBackground（含 layer-list）估算；深色模式下另有同名 values-night 主题时，日夜限定优先于版本限定：没有 values-night-v31 那一份就取 values-night 的，不取 values-v31 的
- 〔做法第 4 步〕animated-vector 用 ObjectAnimator 按名字驱动 vector 的根、group、path、clip-path 上的属性，没被 animator 指向的属性保持 vector 里写的值；插值器在终点取 1 时（cycleInterpolator 这类终点回到起点的除外），repeatCount 为 0 的动画放完后属性停在 valueTo（同一属性顺序接了多段时是最后一段的 valueTo），所以基础矢量（没播放时的值）和放完后的画面可以不同；repeatMode 为 reverse 且重复奇数次时停在 valueFrom 一端
