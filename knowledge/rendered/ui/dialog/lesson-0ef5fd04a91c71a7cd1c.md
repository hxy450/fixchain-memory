# ComponentContent 弹层宿主接收调用方内容 Builder 时，根 @Builder 只建承载组件，内容在组件内调用

## 何时使用

界面实现阶段，用 wrapBuilder + ComponentContent 或 BuilderNode 封装通用弹层、半模态宿主，决定调用方传入的内容 Builder 在哪里被调用时

## 适用情境

源端多个页面复用同一弹层基类（BottomSheetDialogFragment 等）；目标做通用宿主：根是以宿主参数对象为入参的全局 @Builder，内容由调用方以 WrappedBuilder 加另一类型的参数传入，准备在根 Builder 里再经一层全局 @Builder 调用它。

## 例外与边界

- 内外层 @Builder 的入参是同一个对象

## 原因

BuilderNode 的 BuildOptions.nestingBuilderSupported 默认 false，只支持内外层 @Builder 入参一致；内外层参数不同时子内容拿到的是最外层参数，读自身字段得到 undefined，内容空白或崩溃，编译与纯逻辑单测查不出。

## 做法

1. 根全局 @Builder 只构造一个 @ComponentV2 承载组件并把参数对象交给它；调用方的 content.builder.builder(content.args) 放在该组件的 @Builder 方法里调用，不再经另一层全局 @Builder 透传。
2. 确实要在根 Builder 调用链里嵌套入参不同的 @Builder（含所含组件内部如此）时，构造 ComponentContent 传第四个参数 { nestingBuilderSupported: true }。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕BuildOptions.nestingBuilderSupported?: boolean（从 '@kit.ArkUI' 导入 BuildOptions，自 API 12 起，默认 false）：声明注释写 false 表示 @Builder 的入参一致，true 表示支持 WrappedBuilder 里嵌套使用入参不同的 builder。
- 〔原因 / 例外与边界〕文档对 BuilderNode 的 build 说明：@Builder 嵌套使用时默认要保证内外 @Builder 的入参对象一致，不一致时要带 BuildOptions 构建；最外层的 @Builder 只支持一个入参。
- 〔原因〕没开 nestingBuilderSupported 时，BuilderNode（ComponentContent 内部就是用它构建）在执行经它创建的组件的构建、刷新函数时把根入参对象作为实参传入（开了就不传）；编译后的单参数全局 @Builder 用这个实参顶替本层形参，所以嵌套调用的另一个单参数全局 @Builder 读到的是根入参，读它自己类型的字段得到 undefined。自定义组件的 build() 和组件内的 @Builder 方法没有这个顶替用的形参。
- 〔原因〕ComponentContent 的根全局 @Builder 里再调用一个入参对象类型不同的全局 @Builder 渲染内容、且构造时没传 BuildOptions 时，设备上打开弹层出现点开即崩溃、内容全空或列表为空；编译检查和本地单测都不报错。
- 〔做法第 1 步〕wrapBuilder 只能传全局 @Builder；WrappedBuilder 对象的 builder 属性方法仅限在 struct 内部使用。
- 〔做法第 1 步〕BuilderNode（含 ComponentContent）传入的 Builder 根节点是自定义组件（或 if/else、ForEach 等语法节点）时，会额外生成一个 FrameNode（节点树里显示为 BuilderProxyNode），树结构随之改变，会影响事件传递等测试流程。
- 〔做法第 1 步〕ComponentContent 的入参按值传给 Builder，外部数据变化后要调用 update(args: T) 刷新，args 类型与构造时一致。
- 〔做法第 2 步〕从 '@kit.ArkUI' 导入 ComponentContent；构造函数有三种（均自 API 12）：(uiContext, wrapBuilder<[]>)、(uiContext, wrapBuilder<[T]>, args: T)、(uiContext, wrapBuilder<[T]>, args: T, options: BuildOptions)，BuildOptions 是第四个参数；直接用 BuilderNode 时对应 build(builder, arg: Object, options: BuildOptions)。
- 〔做法第 2 步〕文档说明：wrapBuilder 的 Builder 里包含 Popup、Chip 这类组件时，创建 ComponentContent 时要设 nestingBuilderSupported: true。
- 〔做法第 2 步〕开了 nestingBuilderSupported: true 且根入参是对象时，根 @Builder 收到的是入参对象的代理：读属性取当前入参对象的值，写属性会抛错（"@Builder : Invalid attempt to set(write to) parameter …"）。
- 〔做法第 2 步〕嵌套的 @Builder 要随数据刷新最内层 UI 时，每一层调用 @Builder 的地方都要按引用传参。
