# 内联 UI 挪进 @BuilderParam 或新增默认槽时，按槽签名保住父组件的 this

ID：`lesson-d2b794bfcd0fa0a3bb96` · 版本：6

[本主题](index.md)

## 何时使用

把系统容器尾随闭包中的内容移入自定义组件，或给共享组件传入读父状态的成员 @Builder，实参写成裸 this 方法。也用于默认槽写普通箭头、多槽误用尾随闭包、命名槽箭头直接构造 UI。

## 适用情境

用于 ArkUI 普通组件与 @ComponentV2 的有参或无参槽，覆盖子组件本地默认、父内容注入与多层共享组件接线。

## 例外与边界

- 全局 @Builder、在自身组件内调用的局部 @Builder 与绑定和更新都等效的现有槽可沿用。
- 源槽必传时保留显式传入契约。已存在签名正确的局部或全局默认 Builder 时沿用。

## 原因

子组件调用裸父方法时 this 会指到子组件，父状态变成未定义，同名槽还会递归。命名箭头里直接构造 UI 可能通过构建并在渲染时出错，槽默认初始化也要求自定义构建函数。

## 做法

1. 先看箭头在子字段默认值还是父传参处。原内联 UI 读父状态且接收组件恰有一个无参 @BuilderParam 时，写成 Comp({...}) { 原内容 }。需要命名传参时，将裸父成员改成只调用父 Builder 的箭头。
2. 允许省略的槽用有匹配签名的局部 @Builder（如 this.emptySlot）或全局 @Builder 初始化，无参空槽提供空 Builder。定义全局 @Builder 时放到 @Component 或 @ComponentV2 装饰器之前，装饰器紧贴原 struct。
3. 接收组件有多个槽或槽需参数时逐层采用命名实参。父内容依赖 this 时写 content: () => { this.slotContent() }，并在有参时按签名转交。
4. 命名槽箭头直接构造 UI 时，把 UI 抽进当前组件的 @Builder，箭头只调用该 Builder。多层槽逐层保留组件、实参和结构。

## 可选检查

- 本次改造触发内容槽的首次渲染，核父状态可读、按原状态切换内容。批量接线自己写脚本找裸父方法引用和命名槽箭头里直接写组件，只查报出的有风险调用，不把裸引用写成测试契约。
- 新增默认槽分别以省略与显式传入各走一次。

来源支持：6 张卡 · 6 次迁移 · 5 个应用

## 来源（按需复核）

- [case-09b88fde1629ba4bf4b7](../../../store/cases/case-09b88fde1629ba4bf4b7/c2e159df7726b38ecf7030a66b6f2667420ba0971f55de2d95d7542e07c7168f.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`c2e159df7726b38ecf7030a66b6f2667420ba0971f55de2d95d7542e07c7168f`
- [case-24118d7af444a7062829](../../../store/cases/case-24118d7af444a7062829/fbf192a9e65930a755e50cbf7ca6668227d6f46275793d4bfa2859c279832928.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`fbf192a9e65930a755e50cbf7ca6668227d6f46275793d4bfa2859c279832928`
- [case-6781d80f0d751dabef2e](../../../store/cases/case-6781d80f0d751dabef2e/028227e450d45569fe3c8b9efacbef2e92aee69aa7688829b8eedea1f6d07af6.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`028227e450d45569fe3c8b9efacbef2e92aee69aa7688829b8eedea1f6d07af6`
- [case-8081ee8b9265d77fd5a8](../../../store/cases/case-8081ee8b9265d77fd5a8/b45088a666c525a38b412ae81d73c335245dc4f9969f972d5b772297f6fe3503.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`b45088a666c525a38b412ae81d73c335245dc4f9969f972d5b772297f6fe3503`
- [case-b8d8ad7f9c0873897c26](../../../store/cases/case-b8d8ad7f9c0873897c26/3bc74737cff1755a33aa1985782369d843f50b34ad9cb8848d9572d9cb9e5ef0.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`3bc74737cff1755a33aa1985782369d843f50b34ad9cb8848d9572d9cb9e5ef0`
- [case-d33b282e5bf383e03328](../../../store/cases/case-d33b282e5bf383e03328/1dda694184b7fe969b4168eab455475da924bf8c39cf9e3dcdcb55cc6c09b7d4.json) · 结论：diagnosis, recommendation:2
  卡片版本：`1dda694184b7fe969b4168eab455475da924bf8c39cf9e3dcdcb55cc6c09b7d4`
