# 启动窗按源端实际启动画面映射：未自定义 SplashScreen 时图标取自适应图标前景层、底色取源主题背景，深色目录不留模板黑底

ID：`lesson-c4af68b3ee1456525e8e` · 版本：7

[本主题](index.md)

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

## 来源（按需复核）

- [case-0405ee7ad27947343068](../../../store/cases/case-0405ee7ad27947343068/7a02714b57aad7023b1f8a9479913e94b7d64f8e791caf6ac8834ffdae4b6de4.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`7a02714b57aad7023b1f8a9479913e94b7d64f8e791caf6ac8834ffdae4b6de4`
- [case-1f6d95134bba8edf5ba6](../../../store/cases/case-1f6d95134bba8edf5ba6/c1e251150770f4eee29b32d5cf779b3368d8a877e4f10bff68e8ff1dc6bfe1b6.json) · 结论：recommendation:2
  卡片版本：`c1e251150770f4eee29b32d5cf779b3368d8a877e4f10bff68e8ff1dc6bfe1b6`
- [case-27bdab6de8666af39677](../../../store/cases/case-27bdab6de8666af39677/8957dc0a707f1166139af9654008dc670ac558b60b9ead6bebb7c87d06ace4ff.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`8957dc0a707f1166139af9654008dc670ac558b60b9ead6bebb7c87d06ace4ff`
- [case-4f7163b95249e9ede2ca](../../../store/cases/case-4f7163b95249e9ede2ca/b142eabf33ed68292a50639157304ff759f392b5bbe3a42386348fe39cef243f.json) · 结论：diagnosis, recommendation:3
  卡片版本：`b142eabf33ed68292a50639157304ff759f392b5bbe3a42386348fe39cef243f`
- [case-705faaa9735ba4196ea9](../../../store/cases/case-705faaa9735ba4196ea9/5eba2685ab6590f45718b8d5b35b1513725e2dfa354855ef2cbf2b180a9adaac.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`5eba2685ab6590f45718b8d5b35b1513725e2dfa354855ef2cbf2b180a9adaac`
