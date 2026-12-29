# Kit 入参类型在 d.ts 里是无构造函数的 class 时写类型化对象字面量，不 new

ID：`lesson-27363f3dbe0f526ed1fe` · 版本：1

[本主题](index.md)

## 何时使用

功能实现阶段，给 HarmonyOS Kit 的查询或操作接口构造 d.ts 声明为 class 的参数对象时

## 适用情境

要传给系统 Kit 接口的参数类型只含数据字段，d.ts 在命名空间里写作 class、没有声明 constructor（如 contact.ContactAttributes）；生成阶段只能编译、不能上设备运行。

## 例外与边界

- 声明里有 constructor，或接口参考示例用 new 构造的类型，按声明与示例写

## 原因

这种 class 声明不保证运行时导出构造函数，new 能过编译，运行到这行才抛错。

## 做法

1. 写成以该类型标注的对象字面量（例：const attrs: contact.ContactAttributes = { attributes: [...] }），不要 new 后逐字段赋值。
2. 构造方式以接口参考里该类型或该方法的示例写法为准（示例用对象字面量就照字面量写）；d.ts 只用来确定字段名、类型和重载。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-a48680441c5a2172560a](../../../store/cases/case-a48680441c5a2172560a/89571a04be2bec7532960ebd888d2608e5e9a33df2d0b4fbf581c84a356a5c93.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`89571a04be2bec7532960ebd888d2608e5e9a33df2d0b4fbf581c84a356a5c93`
