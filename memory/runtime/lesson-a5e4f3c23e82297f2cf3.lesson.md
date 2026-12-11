# Android 12 以上系统启动画面使用生效主题与图标时，把 Stage 启动窗资源按实际冷启图重建

ID：`lesson-a5e4f3c23e82297f2cf3` · 版本：2

[本主题](index.md)

## 何时使用

Android 12 以上冷启使用系统 SplashScreen，目标实际 UIAbility 的启动窗还用模板白黑底或旧系统才命中的栅格 logo。固定浅色主题没有夜间覆盖而目标 dark 仍是模板黑底，也命中。 已确定源启动窗口沿用日夜主题的单色 windowBackground，而目标仍为模板白／黑时也适用。

## 适用情境

用于 Android 系统启动画面的静态图标与底色。有效启动主题及夜间限定、窗口类型和冷启时实际显示的图标底板均参与选择。

## 例外与边界

- Android 12 以下的旧式启动窗、应用自己绘制的中间页和退场动效分别按各自路径呈现。已有等效启动窗资源时沿用。
- 设备的简易启动窗按原始像素居中时才按目标密度烘焙像素。启用增强启动窗或系统对图像另行缩放时，按实际显示框校准。

## 原因

系统启动画面独立解析启动 Activity 的有效主题和图标。复用旧图或模板底色，会在首屏可交互前闪出错误颜色或错误图形。

## 做法

1. Android 12 以上先从实际启动 Activity 的主题和限定变体解析 windowSplashScreenBackground、windowSplashScreenAnimatedIcon 和 windowSplashScreenIconBackgroundColor。未设背景且 windowBackground 是不透明单色时用该颜色，未设图标时取当前系统实际命中的启动器图标及其遮罩。 仅启动窗底色卡在模板且已知走主题单色回退时，按第 4 步恢复实际浅深背景。
2. 生效图标是 adaptive-icon 时保留冷启画面中实际显示的构成。源画面只显示前景时用透明前景，源显示底板时把底板、前景及源蒙版按实际构图导出。以实际冷启动画面校准大小，无底板的 Android 规范画布为 288dp、蒙版内圈 192dp，有底板为 240dp、内圈 160dp。
3. 普通启动窗在实际 abilities 条目用 startWindowIcon 引用图像，用 startWindowBackground 引用颜色资源。目标按原始像素居中时按匹配源显示所需的逻辑画布尺寸乘目标密度导出，有不同设备密度时选对应资源。已启用 API 20 起的 startWindow profile 时在 profile 中用 startWindowAppIcon 与 startWindowBackgroundColor。
4. 按源启动主题的生效浅深值写颜色资源。固定 Theme.AppCompat.Light.NoActionBar 且继承未覆写的 Material 浅色单色背景时，base 与目标可能命中的 dark 都用 #FFFAFAFA。有效深色 Material 基线用 #FF303030，有主题或资源覆盖时取覆盖值。 实际启动主题为未覆写的 AppCompat DayNight.NoActionBar、且已核当前 Material 父主题单色回退时，目标 base 用 #FFFAFAFA、dark 用 #FF303030。源显式 SplashScreen 背景或动态主题覆盖时仍按实际生效值，启动窗色独立于启动器图层底色。

## 可选检查

- 分别对照源的浅深冷启动画面，检查启动 Activity 的资源解析、图标是否带底板、中心位置和可见边界，以及首屏前的启动窗色值。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-0405ee7ad27947343068](../../store/cases/case-0405ee7ad27947343068/bf5f2b704057881d8a4286c94e68e8f3cd0fed3b7d69925e72bac0ae69947102.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`bf5f2b704057881d8a4286c94e68e8f3cd0fed3b7d69925e72bac0ae69947102`
- [case-4f7163b95249e9ede2ca](../../store/cases/case-4f7163b95249e9ede2ca/8d4d0d18e9bd68c6ddc5554130ad97c38ea483d147b5bdff45d24a790e1ea78f.json) · 结论：diagnosis, recommendation:3
  卡片版本：`8d4d0d18e9bd68c6ddc5554130ad97c38ea483d147b5bdff45d24a790e1ea78f`
