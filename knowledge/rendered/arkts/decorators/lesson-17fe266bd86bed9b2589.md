# @Component 子组件收含 UIContext、Uint8Array 或 PixelMap 的对象时不用 @Prop 深拷贝：按引用接收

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕@Prop 装饰的变量会对传入值做深拷贝，拷贝过程中除基本类型、Map、Set、Date、Array 外都会丢失类型；NAPI 提供的复杂类型（文档点名 PixelMap、HashSet）部分实现在 Native 侧，深拷贝拿不到完整数据，调用其函数时抛运行时异常 The xxx method cannot be bound；RegExp 拷贝后丢原类型、不能再调正则函数
- 〔原因〕设备上：对象经 @Prop 传给子组件后，拷贝出的 UIAbilityContext 取资源字符串得不到文字（面板文字和按钮空白，应用没有崩溃）；同一成员不加 @Prop、按 @Require 普通成员接收时文字正常显示
- 〔原因〕设备上：含 Uint8Array 字段的对象经 @Prop 传给子组件，父子同步更新后子组件读这个字段抛 TypeError（This value does not have a [[TypedArrayName]] internal slot），应用退出；编译不报
- 〔做法第 1 步〕@Require 可装饰无状态装饰器的普通成员，要求构造子组件时必须传参，否则编译不通过（对普通成员的校验自 API 12 起）；普通成员的变化不会触发 UI 刷新，只有状态变量触发刷新
- 〔做法第 1 步〕@Link 与父组件数据源共享相同的值、双向同步，禁止本地初始化；类型须与数据源一致（否则编译报错），数据源必须是状态变量（否则是运行时错误，API 23 起改为编译期报错）
- 〔做法第 1 步〕@ObjectLink 拿到数据源对象的引用、双向同步，变量不允许整体赋值、禁止本地初始化；同步源的 class 或数组须是 @State、@Link、@Provide、@Consume 或 @ObjectLink 装饰的数据；API 19 之前类型必须是 @Observed 装饰的 class，API 19 起普通 class、object、built-in 类型也可初始化，观察嵌套变化仍需 @Observed 实例或 makeV1Observed 的返回值
