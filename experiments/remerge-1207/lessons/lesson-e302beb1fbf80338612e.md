<!-- lesson-e302beb1fbf80338612e · 由 lesson-8e0e9fe5373a2bbe47af 那组卡重新归并 · 改写库里的 lesson-f1069f514c0eb98702fb -->

# 源主题切换会重设系统栏极性时，目标主窗口按源端标志逐栏下发，命令式取色和画布随主题重算

## 何时使用

实现或修复主题切换、系统配置变化及窗口主题设置，尤其是系统栏颜色与画布、HTML 等命令式取色点。

## 适用情境

源端在 Activity 重建时从主题取色，或在主题组合时给 Activity window 按有效深浅色设置 isAppearanceLightStatusBars、isAppearanceLightNavigationBars，亦可能在主题里分别写 windowLightStatusBar、windowLightNavigationBar。目标壳层写死系统栏内容色，主题服务另有写入，或只用 ApplicationContext.setColorMode 驱动含有命令式取色的界面。

## 例外与边界

- 浅色主题下系统栏仍是深底或源代码显式要求浅图标的那一栏，继续使用该栏源端浅极性。三键导航栏内容色只在源端也为导航栏定义极性时单独映射，手势指示条沿用其所在模式的配置。

## 原因

声明式资源、命令式取色和窗口属性各自生效。只刷新主题态会留下缓存颜色，壳层的固定值也会覆盖按主题算出的极性。应用内显式切换与跟随系统的配置回调有不同触发点。

## 做法

1. 看到源端按主题设置窗口栏的浅色外观标志、或随 Activity 重建重新取属性，而目标壳层固定颜色或取色只执行一次时，按源端有效主题和各栏标志列出两态，检索 getColorSync/getColor、Canvas、HTML 内联色及系统栏的取色和写入点。
2. 在页面加载完成后于主线程调用 ApplicationContext.setColorMode，使用 getOverrideConfiguration() 取配置并写入生效 colorMode，再由主题控制器用 getOverrideResourceManager(configuration) 提供取色。Canvas 与 HTML 订阅该主题态，重取画笔颜色、重绘或重生成内联样式。
3. 主窗口就绪后只由主题控制器调用 setWindowSystemBarProperties，状态栏用 statusBarContentColor，有独立源标志的三键导航栏用 navigationBarContentColor。每栏从主题资源取源端所需的极性，浅色模式需深图标且深色模式需浅图标时分别取 #000000 和 #FFFFFF，任一模式仍需浅图标时该模式取浅色资源。
4. 应用内换色时由主题态变化直接触发命令式取色和系统栏下发，跟随系统时由 onConfigurationUpdate 更新同一套主题态。把取色和窗口下发做成可重入路径，同一窗口同一份状态只处理一次，换窗时重放当前状态。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 框架源码 android-36.1；androidx.core:core 1.0.0、1.5.0、1.19.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕Android Context.obtainStyledAttributes 从该 Context 当前 Theme 取属性。Activity.recreate 用新实例重建 Activity，应用在新实例构造或布局阶段执行的取色也会重新运行。
- 〔适用情境 / 做法第 1、3 步〕Android 窗口从主题读取 windowLightStatusBar 和 windowLightNavigationBar。应用的有效主题没有另设相应项且代码没有覆盖时，两项读取回退值均为 false。true 请求相应栏在浅背景上可读的深前景，代码用 setSystemBarsAppearance 显式控制时相应资源标志让位。
- 〔适用情境 / 做法第 1、3 步〕AndroidX Core 1.5.0、1.19.1 中，WindowInsetsControllerCompat 的浅色栏外观 true 设置对应浅背景外观标志、使用深色前景，false 清除标志。状态栏在 Android API 23 起生效，导航栏在 Android API 26 起生效。Core 1.0.0 没有此类。
- 〔做法第 2 步〕Stage 模型的 ApplicationContext.setColorMode(colorMode: ConfigurationConstant.ColorMode): void 自 API 11 可用，页面加载成功后在主线程调用。ConfigurationConstant 由 @kit.AbilityKit 导出，ColorMode 的取值是 COLOR_MODE_LIGHT、COLOR_MODE_DARK 或 COLOR_MODE_NOT_SET（恢复跟随系统）。
- 〔做法第 2 步〕从 @kit.LocalizationKit 导出的 resourceManager 中，ResourceManager.getOverrideConfiguration(): Configuration 与 getOverrideResourceManager(configuration?: Configuration): ResourceManager 自 API 12 可用，configuration.colorMode 可取 resourceManager.ColorMode.LIGHT 或 DARK。仅应用和系统资源按指定配置解析，主题资源不在支持范围内，省略配置使用当前系统配置。
- 〔做法第 3 步〕应用主窗口在全屏或最大化模式中，import { window } from '@kit.ArkUI' 后可用 Window.setWindowSystemBarProperties(systemBarProperties: SystemBarProperties): Promise<void>（API 9 起）设置状态栏和三键导航栏的属性。子窗口调用不生效。主窗口分屏等非全屏、非最大化模式下配置待进入全屏或最大化时生效。OpenHarmony 5.0.0 起处于自由窗口状态时调用不生效。
- 〔做法第 3 步 / 例外与边界〕SystemBarProperties 的 statusBarContentColor?: string 和 navigationBarContentColor?: string 自 API 8 分别给状态栏与三键导航栏设置前景内容色。设置某栏的内容色后，同栏的高亮图标开关失效。背景色由 statusBarColor 或 navigationBarColor 分别控制，手势指示条不是这里的三键导航栏。
- 〔做法第 3、4 步〕Stage 模型从 API 9 起触发 UIAbility.onWindowStageCreate(windowStage: window.WindowStage): void。由 @kit.ArkUI 导出的 window.WindowStage.getMainWindowSync(): Window 同期可用，返回这一个 WindowStage 的主窗口。
- 〔做法第 4 步〕通过 @kit.AbilityKit 的 UIAbility 可重写 onConfigurationUpdate(newConfig: Configuration): void（API 9 起）处理跟随系统的配置变化。应用显式设置自身深浅色模式时，不会继续收到对应的系统深浅色变化。
