# V2 自定义组件声明业务成员时，避开继承属性并按用途写装饰器

ID：`lesson-ab634a5fb2944e1f813e` · 版本：2

[本主题](index.md)

## 何时使用

源事件、尺寸参数、内部对象或宿主回调要成为 V2 struct 成员，拟用 width、height、animation 等通用名，或回调用 @Event()、把各装饰器一概写成同一形态。

## 适用情境

用于 API 12 起的 @ComponentV2 组件规格、声明、调用点和编译修复，包含装饰成员、getter 和未装饰私有字段。

## 例外与边界

- 源名称保留在模型、DTO 或事件负载中且未直接占用 struct 成员时，保留其数据契约。组件已有合法名称和装饰器时沿用。

## 原因

业务成员与 V2 组件继承的通用属性方法共享名称，ArkTS 会按继承签名检查。装饰器的裸写或工厂调用各有语法，写错同样会阻断编译。

## 做法

1. 将规格、声明和调用参数中的 @Local、@Param、@Event、getter 与普通私有成员名对到 CustomComponentV2 的通用成员。命中 animation、position、width、height、id、visibility、enabled、zIndex、opacity、onClick、borderRadius 或 scale 时，保留源 DTO 名，将组件声明、规格映射和各调用点一起改为业务名，如实例写 animationItem、尺寸写 contentWidth 和 contentHeight。
2. V2 组件的内部状态用裸写 `@Local`，外部输入用裸写 `@Param`，宿主回调用 `@Event callback: (…) => …`。`@Once` 裸写并与 `@Param` 同用，模型中追踪字段用裸写的 `@Trace`。`@Provider()`、`@Consumer()` 有别名时在括号中传别名，`@Monitor('field')` 在括号里填实际监听路径。
3. 批量落盘又不能编译时，自己写脚本只报告本次新增成员名和继承属性的交集，以及 @Event()、@Local()、@Param() 一类错误形态，按真实位置修订。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-5f5a856b7e04d91c8df6](../../../store/cases/case-5f5a856b7e04d91c8df6/1022293315e5d10096ff8b590e372e0de193a15e336419212c60205dc11720fe.json) · 结论：diagnosis, recommendation:2, recommendation:5
  卡片版本：`1022293315e5d10096ff8b590e372e0de193a15e336419212c60205dc11720fe`
- [case-d33b282e5bf383e03328](../../../store/cases/case-d33b282e5bf383e03328/1dda694184b7fe969b4168eab455475da924bf8c39cf9e3dcdcb55cc6c09b7d4.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4
  卡片版本：`1dda694184b7fe969b4168eab455475da924bf8c39cf9e3dcdcb55cc6c09b7d4`
