# @Component 子组件收含 UIContext、Uint8Array 或 PixelMap 的对象时不用 @Prop 深拷贝：按引用接收

ID：`lesson-17fe266bd86bed9b2589` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，拆出列表行、弹窗内容等 @Component（状态管理 V1）子组件，决定用哪种装饰器接收参数对象、实体或图片对象时

## 适用情境

子组件参数对象里带 UIContext、UIAbilityContext 等宿主句柄（组件经它的 resourceManager 取文字，常见于 ComponentContent 加 wrapBuilder 的弹窗），或实体带 Uint8Array 等类型化数组字段（源端是 ByteArray 一类图片数据）、由它解码的 PixelMap。

## 例外与边界

- 参数只含基本类型、字符串及其数组时不涉及

## 原因

@Prop 对传入值做深拷贝，系统对象和类型化数组拷出后不能照原样使用：模拟器实测，拷出的宿主上下文取不到资源字符串，面板文字和按钮空白且不报错；拷出的 Uint8Array 读取时抛 TypeError，应用退出。编译不拦。

## 做法

1. 参数里有宿主句柄、类型化数组或 PixelMap 时，子组件成员不加 @Prop：只读、随组件创建传入的写 @Require 普通成员（按引用）；需要跟随父级变化、且数据来自父组件的状态变量时，用 @Link（传状态变量本身），或 @Observed 类配 @ObjectLink（传状态变量里的对象或数组项）；数据不是状态变量时这两种都接不上，要跟随变化先让父组件用状态变量持有它。
2. 实体类被很多组件用 @Prop 接收、逐个改装饰器不现实时，在模型层让二进制字段经函数引用持有（getter/setter 读写一个返回该数组的函数），深拷贝只复制函数引用。
3. 按同一模板写的多个弹窗、行组件一起改：检索 @Prop 成员，逐个看它的类型里有没有上下文、二进制字段或图片对象。

## 可选检查

- 有设备时打开弹窗看经 resourceManager 读取的文字是否显示；带二进制内容的数据走一遍列表首显和保存后刷新

来源支持：2 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-8408452794b5c99f6a71](../../../store/cases/case-8408452794b5c99f6a71/144e8313db2ee579cd4cda2a586d121a90cd75120881d2253e6f38cf165017db.json) · 结论：diagnosis, recommendation:1
  卡片版本：`144e8313db2ee579cd4cda2a586d121a90cd75120881d2253e6f38cf165017db`
- [case-85230902e113a1eb919c](../../../store/cases/case-85230902e113a1eb919c/1972e268bb01aa7bc8dd94fd93f8e7c7e0f35bd4aeccd5b6b4f360005aad2c0d.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`1972e268bb01aa7bc8dd94fd93f8e7c7e0f35bd4aeccd5b6b4f360005aad2c0d`
