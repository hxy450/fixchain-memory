<!-- lesson-02b24c9a692f931cbdf1 · 由 lesson-f6b95d7d6d0159cb0436 那组卡重新归并 · 新建 -->

# 源端分栏指定浅底深图标或深底浅图标时，按生效主题迁移系统栏内容色，去掉目标模板的统一白字

## 何时使用

Stage 手机主窗口进入全屏模式后设置状态栏与三键导航栏外观，源端显式指定系统栏前景深浅，目标沿用了固定浅色。

## 适用情境

Android 的 Activity 或基类通过沉浸式封装，或通过主题 windowLightStatusBar/windowLightNavigationBar、旧版 LIGHT_* 标志、WindowInsetsController 的 appearance 与 mask，单独指定每条可见系统栏的前景深浅。状态栏透明时，页面顶部实际绘制的底色参与对比。ArkUI 窗口初始配置可能把两个内容色都写成白色。

## 例外与边界

- 各主题或页面的内容色已与源端各栏的生效外观一致时保留现有配置。
- 三键导航栏的 navigationBarContentColor 限于三键导航，手势导航指示条按其自身模式处理。
- 子窗口、分屏及自由悬浮等非全屏且未最大化窗口按实际系统外观判断。

## 原因

Android 的 LIGHT 标志表示系统栏按浅色底绘制，适用时前景取深色。窗口模板使用同一浅色会掩盖两栏各自的外观设置，透明栏还会露出实际铺在栏下的页面底色。

## 做法

1. 对照源端每栏生效的主题属性和基类或页面最后一次外观设置，确认栏下实际底色。源端在浅底用深前景而目标写了模板白色时改为深色，源端在深底用浅前景时保留浅色，上下栏分别判定。
2. 全屏主窗口用 `setWindowSystemBarProperties` 写 `statusBarContentColor`，源端三键导航栏显式指定外观时同样设置 `navigationBarContentColor`。各主题中只指定深浅时，浅底所需的深前景用 `#FF000000`，深底所需的浅前景用 `#FFFFFFFF`；源端显式指定了颜色时按各主题的实际值写入。
3. 随深浅主题变化的栏色用 `base/element/color.json` 和 `dark/element/color.json` 的同名资源承载，调用时按生效主题取色并转成 `#AARRGGBB` 字符串。源状态栏透明且由页面底色提供对比时，`statusBarColor` 用 `#00000000`，实色状态栏使用源端对应主题的背景色。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台资源 android-36.1（主题属性声明），源码 android-36.1，另核对 AOSP SystemUI。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 原因 / 做法第 1 步〕Android 的 `windowLightStatusBar` 和 `windowLightNavigationBar` 分别请求浅底状态栏和浅底导航栏外观，对应各自的旧版 `SYSTEM_UI_FLAG_LIGHT_STATUS_BAR`、`SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR` 与 `APPEARANCE_LIGHT_STATUS_BARS`、`APPEARANCE_LIGHT_NAVIGATION_BARS`；主题及旧标志生效的条件包括窗口绘制相应系统栏背景且该栏未请求系统半透明标志。
- 〔适用情境 / 原因 / 做法第 1 步〕Android 11 起，`setSystemBarsAppearance(int appearance, int mask)` 只改 mask 指定的位；将某一栏的 LIGHT 位同时放进 appearance 与 mask 会设置该位，仅放进 mask 会清除该位，运行时控制过的位优先于主题资源。
- 〔标题 / 原因 / 做法第 1、2 步〕AOSP SystemUI 在透明状态栏按各外观区域处理，具备 `APPEARANCE_LIGHT_STATUS_BARS` 的区域使用深色前景，其余区域使用浅色前景；在支持图标着色的透明导航栏中，无系统遮罩等覆盖时，`APPEARANCE_LIGHT_NAVIGATION_BARS` 也请求深色前景。
- 〔何时使用 / 例外与边界 / 做法第 2、3 步〕`import { window } from '@kit.ArkUI'` 中的 `window.Window.setWindowSystemBarProperties(systemBarProperties: SystemBarProperties): Promise<void>` 自 API 9 支持，设置主窗口状态栏和三键导航栏的背景及内容属性；子窗口调用无效，主窗口非全屏且未最大化时配置不生效，进入全屏或最大化后配置生效，自由窗口调用可能无效且无报错。
- 〔例外与边界 / 原因 / 做法第 2 步〕`window.SystemBarProperties` 的 `statusBarContentColor?: string` 和 `navigationBarContentColor?: string` 自 API 8 支持，分别设状态栏和三键导航栏前景色；显式设置某栏的内容色后，该栏相应的 `isStatusBarLightIcon` 或 `isNavigationBarLightIcon` 不再生效。
- 〔做法第 3 步〕`window.SystemBarProperties` 的 `statusBarColor?: string` 和 `navigationBarColor?: string` 自 API 6 支持，分别设状态栏和三键导航栏的背景，入参接受十六进制 RGB 或 ARGB 字符串；全透明状态栏上的前景叠在页面绘制到栏下的背景之上。
- 〔做法第 3 步〕HarmonyOS 应用资源用 `dark`、`light` 作为颜色模式限定词，按当前资源配置挑选匹配的同名资源，缺少匹配项时可回退到 base 中的默认资源。
