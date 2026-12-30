# ConstraintLayout 改写成 Column/Row 顺序流前先列出各子项锚点：左右上下顺序按约束链定，锚父底、锚兄弟与双 0dp 比例子项都要保留语义

ID：`lesson-3fe0026df9abc72ff788` · 版本：5

[本主题](index.md)

## 何时使用

界面实现阶段，把 ConstraintLayout 转成 Column/Row 顺序流或 Stack 层级，确定锚点边距与比例子项尺寸时

## 适用情境

源 ConstraintLayout 中有多个子项 constraintBottom_toBottomOf=parent（含 invisible 仍占位的行）、按钮上方的文字以 constraintBottom_toTopOf 锚在兄弟上、0dp×0dp 加 dimensionRatio 的子项夹在上下锚点之间；目标用 Column 顺序流、layoutWeight、Visibility.Hidden 或父 Stack 的 BottomStart。 也包括控件用 constraintEnd_toStartOf 一类约束横向排列，XML 声明顺序与屏上顺序相反。

## 例外与边界

- 第 2 步的常数底距只适用于兄弟行高度固定的情形；兄弟是 wrap_content、高度随文字、padding 或角标变化时，改用 RelativeContainer，以兄弟的 id 作锚（底边锚到兄弟顶边），margin 照源端写，不把当下量到的高度写成常数。

## 原因

顺序流里的 margin 相对前后兄弟，照抄锚父底的 margin 会叠在后续占位兄弟之上（偏高一个兄弟高度）；把锚兄弟简化成父容器底部对齐会压到兄弟上；双 0dp 比例子项的边长是 min(可用宽, 可用高)，只写 width('100%').aspectRatio(1) 在高度受限时会溢出。写者往往在思考中复述了这些约束，写码时仍按顺序堆叠。

## 做法

1. 转换前列出每个子项的锚点（读布局时保留 app:layout_constraint* 属性），子项的左右、上下先后按约束链确定，不按 XML 声明顺序；多个子项锚父底时，用 Stack/RelativeContainer 按原 margin 贴底，或扣除后续流式兄弟的占位高度重算 margin。
2. 锚在兄弟上方的元素，底距 = 兄弟高度 + 其 padding + 自身 margin，不简化成父容器底部对齐。
3. 双 0dp 加 dimensionRatio 的子项按 min(可用宽, 可用高) 定边长：高度受限时写 height('100%').aspectRatio(r) 并限制宽度，源里的上下 margin 放到承担 layoutWeight 的容器上。
4. 注释里列出的尺寸与边距逐项对照实际修饰链，注释有而代码没有的按缺失处理。

## 可选检查

- dumpLayout 核对比例子项不超出其容器、锚底子项到内容层底的距离等于源 margin。

来源支持：5 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-0e986e77a866e9c59013](../../../../store/cases/case-0e986e77a866e9c59013/9c26d498dcd6b344ee4d997f26b79b4f8147347f4e1efc9bbe45cff5f037f334.json) · 结论：diagnosis
  卡片版本：`9c26d498dcd6b344ee4d997f26b79b4f8147347f4e1efc9bbe45cff5f037f334`
- [case-4473ed6a876c602ff3fd](../../../../store/cases/case-4473ed6a876c602ff3fd/f7d974aadf88d7b11329f919ebf2850e412fbb2c6a1dad74f3c2d81544ad0848.json) · 结论：diagnosis, recommendation:1
  卡片版本：`f7d974aadf88d7b11329f919ebf2850e412fbb2c6a1dad74f3c2d81544ad0848`
- [case-50467dd451cd7c5be566](../../../../store/cases/case-50467dd451cd7c5be566/576d85ed554b6494ecbd979e876e92990f5a759a97eae6b5285f4ffdf4ee1f1d.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`576d85ed554b6494ecbd979e876e92990f5a759a97eae6b5285f4ffdf4ee1f1d`
- [case-9a4d978a6e0368ec54fb](../../../../store/cases/case-9a4d978a6e0368ec54fb/c1282e8a9b99175a23676e3249a5d1275eca6d4a6046b74d57f665195dbd70e8.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`c1282e8a9b99175a23676e3249a5d1275eca6d4a6046b74d57f665195dbd70e8`
- [case-c85d8667f78c2cc8f53a](../../../../store/cases/case-c85d8667f78c2cc8f53a/6eac272c469021efc0fa86c1bd7b09b64347cd847ea3fb78fd57f022c9a82256.json) · 结论：recommendation:2, recommendation:3
  卡片版本：`6eac272c469021efc0fa86c1bd7b09b64347cd847ea3fb78fd57f022c9a82256`
