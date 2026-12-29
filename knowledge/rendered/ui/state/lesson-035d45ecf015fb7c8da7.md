# 子组件要接收 Context、回调、类实例、Uint8Array 或 PixelMap 时不用 V1 @Prop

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕V1 @Prop 对数据源做深拷贝，拷贝中除基本类型、Map、Set、Date、Array 外都丢失类型；经 NAPI 提供、部分实现在 Native 侧的类型（如 PixelMap、HashSet）拷不出完整数据，调用其方法抛 The xxx method cannot be bound；RegExp 拷贝后不能调正则方法。
- 〔原因〕@Prop 是单向同步的副本：@Observed 类实例传给 @Prop 也是深拷贝，子组件里拿到的与原对象不是同一个对象，改副本不影响原对象和它关联的组件。
- 〔原因〕参数对象里装着宿主 UIContext、UIAbilityContext，组件以 @Require @Prop 接收并经它按资源名取字符串时，设备上这些文字全部空白。
- 〔原因〕@Prop 接收带 Uint8Array 字段的对象时，拷出来的字段只剩原型和逐个键值、而不是类型化数组，子组件读它的 length 抛 TypeError，应用闪退。
- 〔适用情境〕@Prop 不支持装饰 Function 类型：API 23 之前应用运行时出错，API 23 起编译报 ERROR（@Link 同样不支持 Function）。
- 〔做法第 1 步〕不带装饰器的普通成员可由父组件构造时传值初始化（传入非 undefined 时用传入值），不涉及后续更新；加 @Require 后父组件必须传参，否则编译不通过（普通成员的这项校验自 API 12 起）。
- 〔做法第 1 步〕@Link 与父组件状态变量双向同步（不是副本）：数据源必须是 @State、@Link、@Provide 等状态变量（普通变量或对象的某个成员属性不行），禁止本地初始化，类型须与数据源一致，写法 Child({ x: this.x })。
- 〔做法第 1 步〕@ObjectLink 拿到的是对象引用；API 19 之前只能用 @Observed 装饰类的实例初始化，API 19 起可用任意复杂类型，但要观察嵌套属性仍需 @Observed 实例或 makeV1Observed 的返回值；@ObjectLink 变量本身不能整体赋值。
- 〔做法第 1 步〕@ComponentV2 组件的 @Param 对类对象等复杂类型接收数据源的引用（组件内改对象属性会同步到数据源），变量本身不允许在组件内直接赋值。
