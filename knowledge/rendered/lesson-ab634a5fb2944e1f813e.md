# V2 自定义组件声明业务成员时，避开继承属性并按用途写装饰器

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
