# 源输入页离开组合后重建时，目标常驻页返回须区分获焦和用户开始输入

ID：`lesson-f0ec7911f3d5d4d703dc` · 版本：1

[本主题](index.md)

## 何时使用

源 Compose 页离开组合时丢弃 remember 状态，返回应看到空白未编辑页。目标把输入留在 Navigation 的常驻 NavBar，虽然 resetState，退栈后 TextInput.onFocus 仍把业务状态改回编辑态。

## 适用情境

用于源明确重新进入要复位、目标根页继续挂载的输入器。常见触发是详情页返回后自动显示建议列表或软键盘。

## 例外与边界

- 源要求保留查询、焦点或编辑时按该约定。还有键盘、无障碍或程序入口允许主动启动输入时，用该入口的显式激活信号参与判断，保留它们的预期焦点和键盘。

## 原因

普通 remember 随离开组合失效，常驻页面的数据复位不会阻止框架在路由切换时请求焦点，而 onFocus 本身不报告焦点来源。

## 做法

1. 把返回时的查询、编辑态、未获焦及键盘状态写进同一契约。目标常驻页面若把 onFocus 无条件写成用户开始输入，将数据复位和业务编辑入口拆开。
2. Stage 模型 API 12 起，要求触摸启动输入的 TextInput 设 enableKeyboardOnFocus(false)，用该输入框 onTouch 的 TouchType.Down 建立本次输入意图。仅在当前页有效且有意图时用 onFocus 进入编辑态。可接受的其他主动入口用各自激活信号记录意图。
3. 无意图的返回获焦走 TextInputController.stopEditing() 与 this.getUIContext().getFocusController().clearFocus()，不写业务编辑态。正常失焦、取消或页面复位时清理意图及焦点标记，恢复源需清空的查询。

## 可选检查

- 核推入详情再返回时显示初始未编辑内容，点击输入仍能编辑。若有非触摸入口，同时核其显式激活。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-c6aa20bd8974dabefc7b](../../../store/cases/case-c6aa20bd8974dabefc7b/dfe06c6f03bd3718e8173a201b5078d321b3cf56a6df1b995d0f2b9e07b642a4.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`dfe06c6f03bd3718e8173a201b5078d321b3cf56a6df1b995d0f2b9e07b642a4`
