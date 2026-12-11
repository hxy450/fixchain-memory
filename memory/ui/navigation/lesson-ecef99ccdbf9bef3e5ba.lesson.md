# 提醒动作源走透明独立 Activity 时，按入口窗口就绪和真实可见状态处理

ID：`lesson-ecef99ccdbf9bef3e5ba` · 版本：1

[本主题](index.md)

## 何时使用

源点击提醒后先进入透明或无普通页面的 Activity，并按取消或已过时刻决定弹窗，结束后回到原任务。Stage 只在 onCreate 或 onNewWant 转给主导航，冷启时取全局最后窗口，或热入口弹窗留在后台。

## 适用情境

用于提醒或通知进程被冷启动、现有 Ability 接新 Want 及同进程热处理的暂态界面，保留源独立返回范围和实际覆盖行为。

## 例外与边界

- 源动作纯后台且无需拿窗口时直接交业务处理。明确要进常规页面的分支继续走主路由。

## 原因

新 Want 已到达时，所属 WindowStage 或内容未必就绪。用当前最后窗口会误套其它页面；把独立透明入口合并到普通主导航会改变用户返回位置和交互拦截。

## 做法

1. 为每个通知动作写出源是否需显示、是否独立任务、用户取消与过去时刻的可见分支。只在 onCreate/onNewWant 分发而没处理所属窗口与返回时序时，将动作身份、数据和来源放入同一入口控制器。
2. 冷启从所属 UIAbility.onCreate 接收待处理动作，等 onWindowStageCreate 和实际前台 UI 就绪再显示需要的交互。热入口由 onNewWant 进入同一控制器，按 Ability 的前后台决定当下是否显示。源要独立返回范围时由独立 UIAbility 承接，完成后 terminateSelf，保持原应用栈。
3. 取消或过去时刻需确认时，通过已就绪的所属 UIContext 的 PromptAction 用 openCustomDialog 设置 isModal: true 和 showInSubWindow: false，背景按源透明效果配置。保存返回的弹窗 ID，完成或取消时 closeCustomDialog，源切后台即结束时在 onBackground 释放。

## 可选检查

- 分别从冷启动、现有任务前台和后台点击提醒。核模态属于正确窗口、后台释放、取消／过期分支及处理后返回位置。

来源支持：1 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-97530cfa88ec30cb186c](../../../store/cases/case-97530cfa88ec30cb186c/e9a66b9b0d513325b2858b3d811641c06df59f79e8673e56184c2c01be9d3376.json) · 结论：diagnosis, recommendation:4
  卡片版本：`e9a66b9b0d513325b2858b3d811641c06df59f79e8673e56184c2c01be9d3376`
