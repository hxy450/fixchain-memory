# 自定义弹窗打开前软键盘已收起时先 clearFocus，否则关闭后焦点归还输入框会重新弹出键盘

ID：`lesson-1ab8f5526cbe85ad4a60` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，编写用 openCustomDialog 打开弹窗的公共宿主或封装、决定打开前如何处置页面焦点时

## 适用情境

源端用 AlertDialog 一类对话框，页面有输入框，用户收起键盘（输入框仍持焦点）后点按打开对话框；目标以 openCustomDialog（经 uiContext.getPromptAction() 调用）承载，TextInput 保持 enableKeyboardOnFocus 缺省值。

## 例外与边界

- 源端关闭对话框后本来就要弹出键盘

## 原因

弹窗关闭后焦点自动转回下层页面组件，TextInput 以单击以外方式获焦时非 TV 设备缺省拉起软键盘；安卓关闭对话框后键盘保持收起。

## 做法

1. 建弹窗前判断软键盘高度（取应用已订阅的 keyboardHeightChange 状态）：为 0 时先 uiContext.getFocusController().clearFocus()，键盘开着时不动焦点；清焦点后输入框关闭弹窗时不再带光标。
2. 把这一步收成一个方法，工程里每个自行调用 openCustomDialog 的入口都走它，不只改最常用的宿主。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-86a0cece355627a1ac0f](../../../../store/cases/case-86a0cece355627a1ac0f/909ddfbe311ebda2314e4446ce5164a5dcd502f576342ba4702d6b4782bbbf25.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`909ddfbe311ebda2314e4446ce5164a5dcd502f576342ba4702d6b4782bbbf25`
