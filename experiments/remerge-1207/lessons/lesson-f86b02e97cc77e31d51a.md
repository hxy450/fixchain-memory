<!-- lesson-f86b02e97cc77e31d51a · 由 lesson-786a04847bf10d364d9d 那组卡重新归并 · 改写库里的 lesson-f86b02e97cc77e31d51a -->

# 源窗口按 adjustResize 避让软键盘时设 RESIZE，全窗一致在入口设置，个别页面在显示期间设置

## 何时使用

源 Activity 的 adjustResize 生效，或未声明 adjust 模式但有可见的已登记滚动容器，而目标 ArkUI 页面仍用缺省键盘避让时

## 适用情境

源 Activity 显式声明 `windowSoftInputMode=adjustResize`，或在普通 View 窗口中由平台隐式选中 resize。Compose 编辑页也可能用 `imePadding` 给滚动内容或末项让出 IME 空间。目标主窗口或 `NavDestination` 只采用默认方式。

## 例外与边界

- 源 Activity 的 `windowFullscreen=true` 或 `FLAG_FULLSCREEN` 生效时，按源窗口实际键盘表现迁移，窗口的 `adjustResize` 被忽略。
- 源端显式选了 `adjustPan`、`adjustNothing`，或普通 View 窗口未声明 adjust 模式且没有可见的已登记滚动容器时，按源端实际的上抬或无避让行为处理。
- 目标输入框由 Dialog、Popup、Menu、bindSheet 等独立弹层承载时，页面模式不作用于弹层，按弹层自己的避让方式实现。

## 原因

没有另设模式的 ArkUI 页面默认上抬布局以露出输入焦点，顶栏可能被推出屏幕。源端的 resize 缩小内容区，源端 imePadding 只补还未消费的输入法 inset。

## 做法

1. 源窗口所有页面均按 resize 避让时，在 `EntryAbility` 的 `loadContent` 成功回调里用主窗口的 `UIContext.setKeyboardAvoidMode(KeyboardAvoidMode.RESIZE)`。只有个别 `NavDestination` 需要时，在 `onShown` 先用 `getKeyboardAvoidMode()` 保存当前模式并设置 `RESIZE`，在 `onHidden` 恢复。
2. 源是平台隐式避让时，以可见且已登记的滚动容器判定 resize。普通平台样式的 `ScrollView`、`ListView` 在布局和样式未另设竖向滚动条或 `isScrollContainer` 时按此处理，只有隐藏容器或取消登记时按源端实际生效的模式处理。
3. 源端滚动内容或尾部用了 `imePadding` 时，先用 `RESIZE` 缩小可用区并核对末项可达。若仍有键盘重叠，从承载窗口读取 `TYPE_KEYBOARD.bottomRect` 并在 `avoidAreaChange` 更新，只把可滚动区仍与固定态键盘重叠的高度换成 vp 加到尾部，键盘收起或已由容器避让时余量为零。

## 可选检查

- 核对弹键盘后顶栏与最后可滚动项，再核对关闭键盘和离开该页后的留白与避让模式。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台资源 android-36，源码 android-36.1，androidx.compose.foundation:foundation-layout-android 1.5.0、1.13.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔何时使用 / 适用情境 / 例外与边界〕Android `SOFT_INPUT_ADJUST_RESIZE` 让窗口为 IME 改变大小，当 `FLAG_FULLSCREEN` 生效时被忽略，`SOFT_INPUT_ADJUST_PAN` 上移窗口以露出焦点，`SOFT_INPUT_ADJUST_NOTHING` 保持窗口几何。
- 〔何时使用 / 做法第 2 步〕Android 普通 View 窗口未另设 adjust 取值时，`ViewRootImpl.performTraversals` 在首次遍历或视图可见性变化时查看 `mScrollContainers`，其中至少一个 `isShown()` 时选 `SOFT_INPUT_ADJUST_RESIZE`，其余情况选 `SOFT_INPUT_ADJUST_PAN`。
- 〔做法第 2 步〕Android View 构造时未显式给 `android:isScrollContainer` 且启用竖向滚动条时会登记为滚动容器，android-36 标准 `Widget.ScrollView` 及 `ListView` 的基样式 `Widget.AbsListView` 在样式与布局未另设 `scrollbars` 时均为 `vertical`。
- 〔适用情境 / 原因 / 做法第 3 步〕Android Compose `Modifier.imePadding()` 给组件加未被祖先消费的 IME inset 并通知后代该 inset 已被消费。
- 〔原因 / 做法第 1 步〕`import { KeyboardAvoidMode, UIContext } from '@kit.ArkUI'`，Stage 页自 API 11 可通过 `setKeyboardAvoidMode(value: KeyboardAvoidMode): void` 和 `getKeyboardAvoidMode(): KeyboardAvoidMode` 写读避让模式，未设时为上抬的 `KeyboardAvoidMode.OFFSET`，`KeyboardAvoidMode.RESIZE` 压缩页面。
- 〔例外与边界 / 做法第 3 步〕Stage 页调用 `UIContext.setKeyboardAvoidMode(KeyboardAvoidMode.RESIZE)` 时百分比尺寸跟随页面受压缩，固定尺寸仍按原值布局，`expandSafeArea([SafeAreaType.KEYBOARD], [SafeAreaEdge.BOTTOM])` 不生效，页面避让模式不作用于 Dialog、Popup、Menu、BindSheet、BindContentCover 等弹窗组件。
- 〔做法第 1 步〕Stage 窗口的 `window.WindowStage.getMainWindowSync(): window.Window` 自 API 9 取主窗口，`loadContent(path: string, callback: AsyncCallback<void>): void` 同样自 API 9 支持并回调页面加载结果，主窗口自 API 10 的 `getUIContext(): UIContext` 返回其 UI 上下文。
- 〔做法第 1 步〕在 `Navigation` 内作为路由根节点的 `NavDestination` 自 API 10 在页面显示、隐藏时触发 `onShown`、`onHidden`，本机声明分别为 `onShown(callback: Callback<VisibilityChangeReason>): NavDestinationAttribute`、`onHidden(callback: Callback<VisibilityChangeReason>): NavDestinationAttribute`，回调原因参数自 API 21 提供。
- 〔做法第 3 步〕`import { window } from '@kit.ArkUI'`，自 API 9 `getWindowAvoidArea(type: window.AvoidAreaType): window.AvoidArea` 的 `TYPE_KEYBOARD` 表示固定态软键盘，`bottomRect` 以 px 表示窗口底部避让矩形，避让值全为零表示空区域。
- 〔做法第 3 步〕自 API 9 主窗口的 `on(type: 'avoidAreaChange', callback: Callback<window.AvoidAreaOptions>): void` 回调包含变动区域的类型和值，`import { UIContext } from '@kit.ArkUI'` 的 `px2vp(value: number): number` 在 API 12 起以该上下文的像素密度将 px 转为 vp。
