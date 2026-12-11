# Activity 缺省键盘避让且实际有可见滚动容器时，规格定 resize 并绑定 Stage 页面

ID：`lesson-7fbd8aea0ff9581ef9e7` · 版本：3

[本主题](index.md)

## 何时使用

源 manifest 的 windowSoftInputMode 未设或 adjustUnspecified，实际显示树有 ListView、ScrollView 等滚动容器；规格只写“默认弹出”或目标留默认 OFFSET，键盘出现时带标题一起上抬。显式 adjust 模式或表单另用 imePadding 时也按同一决策点分支。

## 适用情境

用于 Stage 页面和同一主窗 UIContext 的键盘避让。规格同时交付源窗口效果和目标模式，从页面已生效的显示树判断默认分支。

## 例外与边界

- 源没有软键盘交互或目标效果已等效时沿用。state 显示时机与 adjust 布局策略分别按来源落实。全屏标志、edge-to-edge、窗口监听另消费 inset 或独立弹层时，以该承载层的实际合成行为为准。

## 原因

Android 按已注册且当前可见的滚动容器决定 adjustUnspecified。ArkUI 未设置时按 OFFSET 上抬，替代实际 resize 会移开标题并可能遮住操作。

## 做法

1. 先按清单和运行时 Window 取有效 adjust。未设或 adjustUnspecified 时，已注册且显示的滚动容器使框架选 adjustResize，其余选 adjustPan；ListActivity 或 PreferenceActivity 看其实际显示的列表。规格分别落「标题保持且视口缩短 → RESIZE」或「上推保住输入焦点 → OFFSET」，并标明生效页面。显式 adjustNothing 且实际允许遮盖时落 NONE。
2. Stage API 11 起从 `@kit.ArkUI` 使用 KeyboardAvoidMode，在承载页 `UIContext.setKeyboardAvoidMode` 设置。整个主窗同用 KeyboardAvoidMode.RESIZE 时可在其 loadContent 完成后用主窗 getUIContext 统一设置。NavDestination 同窗策略不同，在 onShown 用 getKeyboardAvoidMode 保存当前值再设本页值，onHidden 或实际离开时仅恢复本页仍持有的模式。弹层有独立的避让。
3. 源还用 imePadding 或实际布局消费未处理的键盘尾部时，在当前承载窗监听 avoidAreaChange 的 TYPE_KEYBOARD，把 bottomRect.height 从该窗 px 换 vp。仅加未被 RESIZE 或祖先消费的部分；键盘关闭恢复原留白。RESIZE 下固定尺寸节点按固定值排，滚动区随剩余高缩短，页面 KEYBOARD expandSafeArea 无效。

## 可选检查

- 分别核有和无滚动容器、键盘开始弹出、收起及离开页面。同时确认输入和底部操作在源应可见时可用。

来源支持：3 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-01833db0536ba02ed2ce](../../../store/cases/case-01833db0536ba02ed2ce/19be163e103f323f9d0fb55e1aa2516564a0df2af7f113771337fa3e7f3c8f79.json) · 结论：diagnosis, recommendation:3
  卡片版本：`19be163e103f323f9d0fb55e1aa2516564a0df2af7f113771337fa3e7f3c8f79`
- [case-c96bdbf4d2e0fb58e797](../../../store/cases/case-c96bdbf4d2e0fb58e797/690e3e8044afac976d280680a439898d1d9c1767283cf4bcd2d13a82c3977cf3.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`690e3e8044afac976d280680a439898d1d9c1767283cf4bcd2d13a82c3977cf3`
- [case-cc22f6cc1041c8cc1129](../../../store/cases/case-cc22f6cc1041c8cc1129/ec6e60182fe19865967b7c173312ac2be6c4dbf45c87407c6da85b673b5778f3.json) · 结论：diagnosis, recommendation:4
  卡片版本：`ec6e60182fe19865967b7c173312ac2be6c4dbf45c87407c6da85b673b5778f3`
