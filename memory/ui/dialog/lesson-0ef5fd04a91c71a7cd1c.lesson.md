# ComponentContent 弹层宿主接收调用方内容 Builder 时，根 @Builder 只建承载组件，内容在组件内调用

ID：`lesson-0ef5fd04a91c71a7cd1c` · 版本：1

[本主题](index.md)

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

## 来源（按需复核）

- [case-5fc4ad6051c3aaa524a5](../../../store/cases/case-5fc4ad6051c3aaa524a5/d509685a68b18e289c13ac735d0f8e0f357c0b2dd36c54ad16f846a5f4543049.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`d509685a68b18e289c13ac735d0f8e0f357c0b2dd36c54ad16f846a5f4543049`
