# @ComponentV2 页面的弹窗不用 CustomDialogController 承载 V2 组件，改用状态驱动浮层、半模态或 openCustomDialog

ID：`lesson-3f3e1ff0a4d0e0299bda` · 版本：4

[本主题](index.md)

## 何时使用

界面实现阶段，为 @ComponentV2 页面选择弹窗承载方式、编写弹窗子组件时（含参照工程内已有弹窗写法时）

## 适用情境

项目要求页面与子组件都用 @ComponentV2、不混用 V1；需要把 Android Dialog/DialogFragment 一类居中或底部弹窗迁成 ArkUI；规格可能写着 CustomDialog、@CustomDialog 或 bindSheet。 换载体只换承载方式，不换呈现形态：源端是居中对话框时选居中的条件浮层或 openCustomDialog，bindSheet / bindContentCover 只用于源端本就是底部面板或全屏覆盖的弹窗；源弹窗的按钮集合和取消路径照旧。页面是 V1 的 @Component 时不在本条范围，CustomDialogController 加 @CustomDialog 照常可用。

## 原因

CustomDialogController 的 builder 约定是 @CustomDialog 组件；把 @ComponentV2 struct 当 builder 传入时，结构体构造语法不会被转译，运行时报 TypeError: class constructor cannot called without 'new'，页面打开或首次状态更新即崩溃或冻结。编译能通过，自检若只查“有没有混用 V1/V2 装饰器”也发现不了。来源中第一位写者没有采用规格给出的可用载体，第二位写者看到这个先例后推断“builder 接受任意组件”并照抄。

## 做法

1. 在 V2 页面里从这些载体中选：页内 @Local 状态驱动的 Stack 条件浮层（遮罩＋卡片，卡片吞点击、遮罩点击关闭）、bindSheet/bindContentCover、UIContext.getPromptAction().openCustomDialog。 页内条件浮层只盖住它挂载的容器：页面是宿主 Navigation 里的 NavDestination、宿主在页面外放顶栏或底栏时，源端窗口级弹窗（Compose AlertDialog/Dialog、Activity 级 Dialog）不选页内浮层，改用 openCustomDialog（levelMode 保持默认的 LevelMode.OVERLAY、不设 showInSubWindow：弹窗挂在应用窗口根节点，蒙层默认盖满整个窗口；levelMode 设为 LevelMode.EMBEDDED 时弹窗又只挂在页面内）。
2. 写 CustomDialogController 前先核其 builder 约定；“全 V2、不混用”的规则与之冲突时换载体，不要把弹窗 struct 改写成 @ComponentV2 来绕开。
3. 自检时 grep CustomDialogController，逐个确认 builder 组件的装饰器，以及控制器是否在页面字段初始化时就执行构造。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-18113e210e1369d79e1d](../../../store/cases/case-18113e210e1369d79e1d/4ec690ce5cb94819e0d93b32dea340323c5d7a626111d94f003ef098674639d5.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`4ec690ce5cb94819e0d93b32dea340323c5d7a626111d94f003ef098674639d5`
- [case-fc010c42141943fb219e](../../../store/cases/case-fc010c42141943fb219e/aa9de214e8e597d5f9d78513346ad5fd7b43537862f481ec6e66c2c7aa575aad.json) · 结论：diagnosis, recommendation:1
  卡片版本：`aa9de214e8e597d5f9d78513346ad5fd7b43537862f481ec6e66c2c7aa575aad`
