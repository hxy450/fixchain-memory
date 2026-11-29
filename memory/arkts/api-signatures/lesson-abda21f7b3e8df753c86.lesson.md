# bindMenu 等组件属性方法的 CustomBuilder 参数直接传 this.menu()，不包箭头闭包：编译通过但菜单不弹出

ID：`lesson-abda21f7b3e8df753c86` · 版本：3

[本主题](index.md)

## 何时使用

界面实现阶段，为 bindMenu、bindContextMenu、bindSheet 等组件属性方法传入同一 struct 内的 @Builder 菜单或面板内容时

## 适用情境

目标在同一 struct 内声明 @Builder 菜单方法，准备写 .bindMenu(isShow, () => { this.menu() }, options)；写者参照的是 openCustomDialog({ builder: () => {...} }) 这类运行时 API 或 @BuilderParam 槽的箭头闭包写法，只核对过 d.ts 中 CustomBuilder = (() => any) | void 的签名，单元不编译或不上机。

## 例外与边界

- 向自定义组件的 @BuilderParam 槽传内容时，仍按 @BuilderParam 那一条写箭头闭包；openCustomDialog 等运行时 API 的 builder 选项按其文档写法传入

## 原因

在已观察的工具链（API 23 的 ets-loader）中，组件属性方法的 builder 参数只有写成 this.xxx 或 this.xxx() 才在编译期转换为 builder 对象；箭头闭包原样传入，类型检查和编译都通过，运行时菜单不显示、菜单命令无法执行。没有编译或上机步骤时，签名核对发现不了。

## 做法

1. 属性方法的 CustomBuilder 参数直接传成员 builder：.bindMenu(this.menuVisible, this.filterMenu(), {...})、.bindContextMenu(this.menuBuilder, ...)，不写 () => { this.filterMenu() }。
2. 单元不能编译或上机时，在回执中把“菜单弹出与命令响应”列为未验证项；能编译时看一次中间产物里该参数已被转换成带 builder 键的对象（this.xxx 转成 { builder: this.xxx.bind(this) }，this.xxx() 转成 { builder: () => { this.xxx.call(this) } }），而不是原样传入的箭头函数。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-cab75c5ad6ac4efaafe9](../../../store/cases/case-cab75c5ad6ac4efaafe9/19da734c16c30c2c867702201ec8776009802df2651ba716c865440df782e5a3.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`19da734c16c30c2c867702201ec8776009802df2651ba716c865440df782e5a3`
