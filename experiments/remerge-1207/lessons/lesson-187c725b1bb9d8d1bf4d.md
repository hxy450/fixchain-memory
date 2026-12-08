<!-- lesson-187c725b1bb9d8d1bf4d · 由 lesson-605038b091e03c26c005 那组卡重新归并 · 改写库里的 lesson-187c725b1bb9d8d1bf4d -->

# 源 SnackbarHost 或全局提示库自带队列时，由唯一宿主排队，按调用分别保留时长、动作、关闭和结果

## 何时使用

转换带 Snackbar 或三方应用级提示队列的页面，并把提示状态和操作结果接入界面时。

## 适用情境

源 SnackbarHostState.showSnackbar 串行等待，或三方提示库由全局管理器排队。目标实现用单槽定时器、互相独立的底部浮层、页面私有组件或 Toast 承载，导致结果被覆盖、动作提前消失或失败无反馈。

## 例外与边界

- 源端本来调用 Toast.makeText 时按原 Toast 的时长、位置及文案迁移。
- 源明确取消旧提示或已批准只保留最新结果时，按源取消范围或批准决策替换。

## 原因

队列决定何时显示与何时恢复调用方，时长、动作、关闭钮和失败渲染各由独立条件决定。

## 做法

1. 见源由单一 SnackbarHostState 串行显示、目标却用单槽或互相独立的浮层时，实现一条 FIFO 和一个当前项，超时、动作或关闭结束当前项后放出下一条。显式取消与替换按源取消范围处理。
2. Material3 有 actionLabel 才画动作，withDismissAction 为 true 才画独立关闭按钮。自定义 SnackbarVisuals 或宿主按传入的字段与实际槽位渲染。动作返回 ActionPerformed，超时或关闭返回 Dismissed，离开宿主作用域时按取消逻辑清理当前和挂起调用。
3. Material3 字符串重载省略 duration 时，无 actionLabel 为 Short，带 actionLabel 为 Indefinite，单设 withDismissAction 不影响时长。显式 duration 和 SnackbarVisuals.duration 照用，Short 基础时长 4000ms，Long 基础时长 10000ms，保留源的无障碍延时，Indefinite 由动作、明确关闭或作用域取消收口。
4. Compose Material 非 3 的 showSnackbar 省略 duration 一律为 Short，带动作也按 Short。与评审口径不同时在迁移报告注明源重载与取值。
5. 三方全局提示库用应用级队列加宿主，在源调用对应容器展示并提供 cancelAll。按依赖版本移植显示、入场和出场，例如 Crouton 在入场时长加显示时长后移除，出场间隔到期才放下一条。普通文本层无点击监听时让事件遵循默认分发，有监听或自定义视图时按实际触摸语义承接。
6. 给各成功、失败等结果态及每个 catch 写入的状态绑定可见分支和对应操作。需延后接线时登记每个状态具体显示什么。

来源支持：4 张卡 · 已知 3 次迁移（部分未记录） · 已知 2 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Compose Material3 1.0.0、1.4.0-alpha17、1.4.0、1.5.0，Material 1.0.0、1.8.2、1.13.1，Crouton 1.6、1.8.5。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 做法第 1、2 步〕Material3 SnackbarHostState.showSnackbar(visuals) 持锁等待当前提示处理，前一调用结束后才显示后续请求。动作返回 ActionPerformed，关闭或超时返回 Dismissed，调用协程取消会移除其当前或等待请求。
- 〔做法第 2、3 步〕Material3 字符串重载省略 withDismissAction 时取 false，省略 duration 时只按 actionLabel 判断 Short 或 Indefinite。默认 Snackbar(data) 分别从非空 actionLabel 和 withDismissAction 决定动作及关闭钮，SnackbarVisuals 重载使用调用者传入的字段。
- 〔适用情境 / 原因 / 做法第 1、2 步〕UIContext 的 PromptAction.showToast(options: promptAction.ShowToastOptions): void 只提交 Toast 显示，选项无动作及关闭槽位，返回值也不提供用户动作结果。
- 〔做法第 3 步〕Material3 SnackbarHost 用 Short 的 4000ms、Long 的 10000ms、Indefinite 的 Long.MAX_VALUE。提供 AccessibilityManager 时，以 actionLabel 是否为空判定 containsControls 后计算推荐超时。
- 〔做法第 4 步〕Compose Material 非 3 的 SnackbarHostState.showSnackbar 未传 duration 时为 Short，与 actionLabel 是否传入无关。
- 〔适用情境 / 做法第 5 步〕Crouton 1.6、1.8.5 的 Manager 使用全局队列，入场时长加显示时长后发出移除，出场动画用时到期才调度下一条。cancelAllCroutons 清除调度、当前视图与队列，1.8.5 的普通根视图只在另设点击监听时接管点击，自定义内容路径使用传入视图。
