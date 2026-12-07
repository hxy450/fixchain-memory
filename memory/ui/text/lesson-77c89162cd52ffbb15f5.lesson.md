# 段落内有多段行内样式时写成一个满宽 Text 包 Span，不拆成 Flex 里各自收缩的多个 Text

ID：`lesson-77c89162cd52ffbb15f5` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，把源端一段一个 Text 的富文本（Compose AnnotatedString、HTML 行内标签、Markdown run）重建为 ArkUI 组件结构，决定段落对齐与换行挂在哪一层时；对某种写法能否编译没有把握、考虑换替代结构时

## 适用情境

源端每段是一个占满内容宽度的 Text(annotatedString, style)，段落对齐来自 TextStyle 的 textAlign（常由正文对齐设置决定），粗体、斜体、链接、行内代码是同一段内的 span；目标准备用 Flex({ wrap: FlexWrap.Wrap }) 或 Row 把每个 run 写成独立 Text，并在每个小 Text 上设 textAlign。

## 例外与边界

- 源端本来就是若干独立组件在 FlowRow 一类流式容器里排列（标签、chip），每项自成一块、不跨项连续折行时，照源端用 Flex 换行

## 原因

Flex 里的每个 Text 收缩到自身字形宽度，textAlign 只在各自框内生效，Flex 仍从起点排放子项，段落居中、末端对齐对短行失效；各 run 是独立换行单元，不能接着上一 run 的行尾续排，跨 run 的选择复制也被切断。源端一段只有一个 Text，对齐、行高、换行与选择都作用于整段。

## 做法

1. 每段写成一个 Text，行内样式写成子 Span：Text() { ForEach(runs, (run) => { Span(run.text).fontWeight(...).fontStyle(...).decoration(...) }) }；段落 Text 设 width('100%')，textAlign、lineHeight、copyOption 放在它上面；文档列出的 Span 从父 Text 继承的属性不含 lineHeight，要让行高确定作用到每段文字，各 Span 上也写同值的 lineHeight（Span 的 lineHeight 自 API 10 起）。
2. 设 textAlign 前确认承载它的组件占满栏宽：收缩到内容宽的组件设 textAlign 不改变它在父容器中的位置。
3. Span 缺某种样式时用 Span 自身能力补（行内代码底色用 textBackgroundStyle，链接点击用 Span 的 onClick），不为一种样式把整段换成多个 Text。
4. 对某写法能否编译没把握时先用最小样例编译确认；仍要换替代结构，先列出源段落的可见行为（对齐、整段连续换行、选择复制），写明替代会丢哪项并登记为待修差异，不静默落地。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-41c6cc941dc5478696ef](../../../store/cases/case-41c6cc941dc5478696ef/de6d83f358bff18e8b25fa338477100e4f4ef8cf06e15bbf0293c833630e2ef5.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`de6d83f358bff18e8b25fa338477100e4f4ef8cf06e15bbf0293c833630e2ef5`
