# 源主题或页面决定系统栏前景时，在已取得的同一个主窗按生效模式逐栏更新

ID：`lesson-44fb8a61c810c81c6b1b` · 版本：7

[本主题](index.md)

## 何时使用

应用或 Activity 的窗口主题在 values-vNN 重定义，却从 values/ 回落样式写规格，Stage 页面沿用模板底色或只开启系统栏。源 theme、基类或运行时改背景、浅底外观、三键栏着色，目标把两栏当成同一套配置时也适用。 Compose 将 isAppearanceLightStatusBars 绑定到有效主题，目标壳写死白色，或在 UIAbility.onCreate 用 getLastWindow 设置极性、隐私窗时也适用。

## 适用情境

用于窗口主题规格及 Stage 主窗系统栏和可透出的内容底。覆盖保留系统栏避让与铺到栏下两种布局，实际可见栏、色值和前景分别决定。框架窗口栏仍按有效 actionBarStyle 在共享栏承载。

## 例外与边界

- 主窗口处于自由悬浮、分屏等既非全屏也未最大化的模式，或承载者为子窗时，系统栏属性按窗口能力和实际生效分支。窗口是全屏或最大化模式但内容保留避让时，仍为主窗设置系统栏属性。源隐藏某栏时保留显隐，手势指示条依手势分支。
- 实例已有效设置背景、图标和全部显隐时保留现有承载。源透明、图案或特别遮挡视图按实得图层保留。

## 原因

同名 style 由设备配置选出一个有效资源，再从该父链取窗口属性。只读回落主题会漏页面底、状态栏底或栏体属性；前景另由各栏的标志和覆盖决定。

## 做法

1. 同名 Activity 或应用主题在 values-vNN 重定义，或目标只开启系统栏、凭主题名选图标前景时，按参照 API、日夜和设备配置取实际 style，展开 parent 与运行时覆盖。规格写出每一栏显隐、底色、前景来源和导航模式分支，把栏设置交主窗、windowBackground 交露底根容器，窗口 ActionBar 的栏底、标题和 elevation 交共享栏。 读到随主题写 isAppearanceLightStatusBars 时，把源浅底深前景和深底浅前景两支交同一个主窗设置入口。
2. API 9 起，在正常全屏或最大化的手机主窗用 window.Window.setWindowSystemBarProperties，状态栏前景用 statusBarContentColor，三键栏用 navigationBarContentColor，显式内容色覆盖对应 isStatusBarLightIcon 或 isNavigationBarLightIcon。源要求透出页内背景的栏将对应 statusBarColor 或 navigationBarColor 设为 #00000000，其他栏用源实际背景色。窗口内容可保留避让，也可铺到栏下。自 API 9 起在全屏手机主窗用 getWindowAvoidArea(TYPE_SYSTEM) 读取系统区域。只在本设备与窗口已确认底部矩形专属可见三键栏时，以 bottomRect.height > 0 触发源着色，以当前浅深主题底色按源的赋值或合成方式取 alpha（源 .copy(alpha = a) 就替换 alpha）写 navigationBarColor，源手势分支透明时继续用 #00000000。不能区分时采用能区分的已验证信号或保留该条件待映射。
3. 源确认为黑白两档时，生效浅底标志的深前景用 #FF000000，默认浅前景在源为白色时用 #FFFFFFFF。源主题或页面单独规定图标颜色时按实际浅深两值配置资源，在栏样式更新时解析成 ARGB 字符串，静态一档时取同一色。 逐栏沿源的 windowLightStatusBar、windowLightNavigationBar、SYSTEM_UI_FLAG_LIGHT_STATUS_BAR、SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR 或 WindowInsetsController LIGHT 外观位及最终覆盖定前景；透明栏同时记录后方可见的底色。 普通窗口只改底色且实际没有浅底外观位时保留浅前景。
4. 从首次取得主窗和有效主题开始应用第 2、3 步。主题偏好、实际页面栏底或系统配置生效切换时，复用同一个逐栏设置函数，系统跟随并收到 UIAbility.onConfigurationUpdate 时用新配置，应用覆写时用应用生效模式与当前实际栏底。 导航区域变化以同一主窗 avoidAreaChange 重新取当前系统区域和主题色，再应用实际分支。 UIAbility.onCreate 只备有效主题与待执行窗口状态，从 onWindowStageCreate(windowStage) 取得 getMainWindowSync() 后注入服务，按已有窗口和最新值进行首次应用或补应用。壳层也用同一入口，应用隐私模式时按受支持和已授权的窗口调用；配置回调沿同一状态重放，值未变且同窗已应用时跳过。
5. 常规框架 Theme.Material／Material.Light／Material.Light.DarkActionBar 未覆写时，状态栏底由 statusBarColor → colorPrimaryDark，窗口底由 windowBackground → colorBackground，浅色窗口底 #FFFAFAFA、深色窗口底 #FF303030。应用变体改了 colorPrimaryDark 或 windowBackground 时取实际值，色块用相应浅深资源绑定 Navigation、NavDestination 或实际露底根节点，主窗解析色串后写 statusBarColor 和 statusBarContentColor。

## 可选检查

- 按本次受影响的主题和栏分别对照源前景、栏底和透明度，重点比对两栏底色不同的页面。
- 源只设底色时，同时比对前景明暗和背景 RGBA，分别记录主题或运行时外观位以及源侧对应结果。
- 有 API 限定覆盖时，在实际主题条件下核状态栏底和前景以及内容空白点，并确认共享栏下缘有源要求的投影。

来源支持：7 张卡 · 已知 6 次迁移（部分未记录） · 已知 6 个应用（部分未记录）

## 来源（按需复核）

- [case-01833db0536ba02ed2ce](../../../store/cases/case-01833db0536ba02ed2ce/19be163e103f323f9d0fb55e1aa2516564a0df2af7f113771337fa3e7f3c8f79.json) · 结论：diagnosis, recommendation:1
  卡片版本：`19be163e103f323f9d0fb55e1aa2516564a0df2af7f113771337fa3e7f3c8f79`
- [case-0a77d32c850d4767a2d4](../../../store/cases/case-0a77d32c850d4767a2d4/f1b0f704ea098891e19e7e62141a77777b9fac05a89eb4bc2d242d1b6b17917f.json) · 结论：diagnosis, recommendation:4
  卡片版本：`f1b0f704ea098891e19e7e62141a77777b9fac05a89eb4bc2d242d1b6b17917f`
- [case-1a1c2ec5cf0140821002](../../../store/cases/case-1a1c2ec5cf0140821002/f7ad383b455028dd14e5e685d58d0d26d304a4710f751c0ad5de4cc6f6c44103.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5, recommendation:7
  卡片版本：`f7ad383b455028dd14e5e685d58d0d26d304a4710f751c0ad5de4cc6f6c44103`
- [case-436d1b16d79796c667d6](../../../store/cases/case-436d1b16d79796c667d6/fc0a6307eebf5b3bce1a7c1f60a97bf1685ed3251e7fcbb0728afeab5ff1ac70.json) · 结论：diagnosis, recommendation:1
  卡片版本：`fc0a6307eebf5b3bce1a7c1f60a97bf1685ed3251e7fcbb0728afeab5ff1ac70`
- [case-b3c176b95cabcc03a434](../../../store/cases/case-b3c176b95cabcc03a434/acbf9ff15291867da7f28e180e80f8cb9c7277b41e553e0de94f4f92a056e637.json) · 结论：diagnosis, recommendation:5, recommendation:6
  卡片版本：`acbf9ff15291867da7f28e180e80f8cb9c7277b41e553e0de94f4f92a056e637`
- [case-e1b1f9786e31a8d527cc](../../../store/cases/case-e1b1f9786e31a8d527cc/6698c0a41d8fb37c50b17d0fd1b124c9355c5b017e921353b28fbb208a63b460.json) · 结论：diagnosis, recommendation:3
  卡片版本：`6698c0a41d8fb37c50b17d0fd1b124c9355c5b017e921353b28fbb208a63b460`
- [case-e2bca560f2a4516d2fb5](../../../store/cases/case-e2bca560f2a4516d2fb5/c5d1ade3d67401744498b3b69a428e610726700ac51a53b5cf2a71af81491087.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`c5d1ade3d67401744498b3b69a428e610726700ac51a53b5cf2a71af81491087`
