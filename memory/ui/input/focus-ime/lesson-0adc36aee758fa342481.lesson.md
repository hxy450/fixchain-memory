# 进页即聚焦的输入框在 if/ForEach 动态挂载的组件里时，挂载后 requestFocus

ID：`lesson-0adc36aee758fa342481` · 版本：1

[本主题](index.md)

## 何时使用

界面实现阶段，决定源页面“进页即聚焦输入框（并弹键盘）”在 ArkUI 里由什么触发时

## 适用情境

源页面由代码对输入框调 requestFocus/showSoftInput（如仅新建态）；目标输入框位于自建路由栈、覆盖层等用 if/ForEach 挂到已显示页面上的自定义组件里，不是随 Page、NavDestination、弹窗这类层级页面首次展示。

## 例外与边界

- 输入框随新创建的层级页面（Page、NavDestination、弹窗等）首次展示时，用 defaultFocus 指定默认焦点即可

## 原因

defaultFocus 只指定层级页面首次展示时的默认焦点（OpenHarmony 文档 ts-universal-attributes-focus.md 的 defaultFocus 节、arkts-common-events-focus-event.md 默认焦点节）；组件动态挂到已显示页面上时没有这一时机，写了也不获焦，用户要先点一下输入框。

## 做法

1. 不只写 defaultFocus：给输入框设每个页面实例唯一的 id，组件挂载完成后延时调 getUIContext().getFocusController().requestFocus(id)，调用时确认该页仍在最上层；源端的进页条件（如仅新建态）照搬。
2. 源端同时弹键盘的，TextInput 的 enableKeyboardOnFocus 保持 true（API 10 起默认 true，TV 默认 false），代码获焦即拉起输入法。

## 可选检查

- 从入口进一次新建页，不点任何控件看输入框有没有光标；代码里有 defaultFocus 或 requestFocus 不算已核实。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-2ebb9c4e84fdf31ca6df](../../../../store/cases/case-2ebb9c4e84fdf31ca6df/fc3438a185e8374c42cb392cf004a7d705945e3015db518b3a14e619674c7192.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`fc3438a185e8374c42cb392cf004a7d705945e3015db518b3a14e619674c7192`
