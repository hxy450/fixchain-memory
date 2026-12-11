# 组件属性的 CustomBuilder 已有成员 @Builder 时，直接传菜单或半模态内容

ID：`lesson-ba4b3e5f885fea11eb1e` · 版本：1

[本主题](index.md)

## 何时使用

目标把 DropdownMenu 或其他弹出内容接到 `.bindMenu(...)`、`.bindContextMenu(...)` 或 `.bindSheet(...)`，当前 struct 已有成员 @Builder，实参却又包成 `() => { this.menuBuilder(); }`；编译通过后面板可能仍打不开。

## 适用情境

用于 ArkUI 声明式属性的内容参数，包含点击触发、显式显隐与上下文菜单，以及使用组件属性承载的 Stage 半模态。

## 例外与边界

- 直接传 MenuElement 数组或已有等效 Builder 的调用可沿用。运行时 `PromptAction.openCustomDialog({ builder: () => { ... } })` 与自定义组件命名 `@BuilderParam` 按各自的回调约定接线。

## 原因

属性调用的编译器按 Builder 实参形态转换并绑定上下文。普通箭头也符合 CustomBuilder 的类型，但可能原样传给属性，设备上点击后无菜单可选。

## 做法

1. 先辨认 Builder 出现在组件属性的内容实参，还是运行时选项或自定义组件槽里。属性实参仅用箭头转调同一 struct 的 @Builder 时，把该属性接到成员 Builder 本身，保留原来的触发方式、显隐状态与选项。
2. 点击菜单用 `.bindMenu(this.menuBuilder, options)`，显式显隐用 `.bindMenu(this.isShown, this.menuBuilder(), options)`，Builder 有形参时直接在调用里传实际参数。上下文菜单写 `.bindContextMenu(this.menuBuilder, responseType, options)` 或 `.bindContextMenu(this.isShown, this.menuBuilder, options)`，沿原触发与显隐入口。
3. Stage 半模态的内容参数用 `.bindSheet($$this.isShown, this.sheetBuilder(), options)`，显隐仍使用该面板原有的状态。

## 可选检查

- 看本次组件属性的编译产物，确认内容实参已生成 Builder 绑定；设备可测时走打开、关闭和一项命令响应。只核签名时记录菜单弹出和命令响应待验。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-cab75c5ad6ac4efaafe9](../../../store/cases/case-cab75c5ad6ac4efaafe9/19da734c16c30c2c867702201ec8776009802df2651ba716c865440df782e5a3.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`19da734c16c30c2c867702201ec8776009802df2651ba716c865440df782e5a3`
