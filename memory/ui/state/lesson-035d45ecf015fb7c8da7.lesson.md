# 子组件要接收 Context、回调、类实例、Uint8Array 或 PixelMap 时不用 V1 @Prop

ID：`lesson-035d45ecf015fb7c8da7` · 版本：1

[本主题](index.md)

## 何时使用

界面实现阶段，为自定义组件或 ComponentContent 内容组件决定参数的接收装饰器时

## 适用情境

源端 View、ViewHolder 或弹层直接持有同一个对象引用；目标状态管理 V1 组件要接收含 UIContext、UIAbilityContext、回调或类实例的参数对象，带 Uint8Array 等类型化数组字段的模型（如数据库 BLOB 图片），或 image.PixelMap。

## 例外与边界

- 参数只含基本类型及由它们组成的普通数据、子组件需要一份可单独改的副本时，@Prop 照常可用

## 原因

V1 的 @Prop 对对象做深拷贝：除基本类型、Map、Set、Date、Array 外丢失类型，带原生实现的对象（Context、PixelMap）拷出来不可用，类型化数组只剩原型和逐个键值；它对类实例并不是只传引用。编译照常通过，渲染时文字或图片空白、读 length 抛 TypeError 闪退，构造后赋给原对象的回调在副本里也看不到。

## 做法

1. 按引用接收：只需父传子的写无装饰的普通成员（要强制传参写 @Require）；要随父端更新的，PixelMap 等写 @Link 由父端状态变量传入，@Observed 类实例写 @ObjectLink；@ComponentV2 组件写 @Param。这些参数不写 @Prop。
2. 同一对象继续下传给内层组件时逐层检查；为补按压态等新抽出的组件也算一层。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-3007f2f5bc075e491770](../../../store/cases/case-3007f2f5bc075e491770/493b6a6ebb8e71b10d12c9ee89b748fedd47dd2ed74d65af631ece5cddf4210c.json) · 结论：diagnosis, recommendation:1
  卡片版本：`493b6a6ebb8e71b10d12c9ee89b748fedd47dd2ed74d65af631ece5cddf4210c`
- [case-85aaf4e7ed69eed2295c](../../../store/cases/case-85aaf4e7ed69eed2295c/2257ddc08178f62d1d1496baa3cc287427d47e456b7c1db029d8494e07b6cef9.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`2257ddc08178f62d1d1496baa3cc287427d47e456b7c1db029d8494e07b6cef9`
