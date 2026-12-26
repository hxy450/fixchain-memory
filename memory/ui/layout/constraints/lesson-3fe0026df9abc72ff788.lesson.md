# ConstraintLayout 改写成 Column 顺序流前先列出各子项锚点：锚父底、锚兄弟与双 0dp 比例子项都要保留语义

ID：`lesson-3fe0026df9abc72ff788` · 版本：5

[本主题](index.md)

## 何时使用

界面实现阶段，把 ConstraintLayout 转成 Column/Row 顺序流或 Stack 层级，确定锚点边距与比例子项尺寸时

## 适用情境

源 ConstraintLayout 中有多个子项 constraintBottom_toBottomOf=parent（含 invisible 仍占位的行）、按钮上方的文字以 constraintBottom_toTopOf 锚在兄弟上、0dp×0dp 加 dimensionRatio 的子项夹在上下锚点之间；目标用 Column 顺序流、layoutWeight、Visibility.Hidden 或父 Stack 的 BottomStart。也包括列表行或标题行里 0dp×0dp、带 dimensionRatio 的图标或徽章上下约束到某行文字（可能另写 android:maxWidth/maxHeight），目标准备写固定 vp。

## 例外与边界

- 第 2 步的常数底距只适用于兄弟行高度固定的情形；兄弟是 wrap_content、高度随文字、padding 或角标变化时，改用 RelativeContainer，以兄弟的 id 作锚（底边锚到兄弟顶边），margin 照源端写，不把当下量到的高度写成常数。

## 原因

顺序流里的 margin 相对前后兄弟，照抄锚父底的 margin 会叠在后续占位兄弟之上（偏高一个兄弟高度）；把锚兄弟简化成父容器底部对齐会压到兄弟上；双 0dp 比例子项的边长是 min(可用宽, 可用高)，只写 width('100%').aspectRatio(1) 在高度受限时会溢出。写者往往在思考中复述了这些约束，写码时仍按顺序堆叠。顶底锚到同一文字块的比例子项，边长随文字块高度变化；写成固定值，或把 android:maxHeight 当成固定尺寸，行高大于该值时图标明显偏小、后续文字起点也跟着错。

## 做法

1. 转换前列出每个子项的锚点（双 0dp 比例子项顶和底锚到同一块文字时，边长跟随文字高度、不写固定 vp，见第 3 步）；多个子项锚父底时，用 Stack/RelativeContainer 按原 margin 贴底，或扣除后续流式兄弟的占位高度重算 margin。
2. 锚在兄弟上方的元素，底距 = 兄弟高度 + 其 padding + 自身 margin，不简化成父容器底部对齐。
3. 双 0dp 加 dimensionRatio 的子项按 min(可用宽, 可用高) 定边长，先看上下锚的是什么。夹在父容器或两个不同兄弟之间、占剩余区域的：高度受限时写 height('100%').aspectRatio(r) 并限制宽度，源里的上下 margin 放到承担 layoutWeight 的容器上。顶和底锚到同一个兄弟（如某行文字）或同一文字块首尾的：可用高度就是那段内容的实际高度（含 padding，随折行和字号变化），给它定了行高、文字固定单行且应用没有把 fontSizeScale 设为 followSystem 时就用行高加文字上下 padding 的同一数值，否则用 onAreaChange 回读后作边长，图标的可见尺寸是边长减两侧 padding；这时不写固定 vp，也不写 height('100%')。android:maxWidth/maxHeight 不当固定尺寸用（安卓原版实测没有限住 0dp 的图标），约束上限写的是 app:layout_constraintWidth_max/Height_max。
4. 注释里列出的尺寸与边距逐项对照实际修饰链，注释有而代码没有的按缺失处理。

## 可选检查

- dumpLayout 核对比例子项不超出其容器、锚底子项到内容层底的距离等于源 margin。

来源支持：4 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-3afa1c165fc7aeed91bb](../../../../store/cases/case-3afa1c165fc7aeed91bb/b97afbbb1c447628c3ddb14ec09a5fda71dee4e05d4f892e124cff989feee317.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`b97afbbb1c447628c3ddb14ec09a5fda71dee4e05d4f892e124cff989feee317`
- [case-50467dd451cd7c5be566](../../../../store/cases/case-50467dd451cd7c5be566/576d85ed554b6494ecbd979e876e92990f5a759a97eae6b5285f4ffdf4ee1f1d.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`576d85ed554b6494ecbd979e876e92990f5a759a97eae6b5285f4ffdf4ee1f1d`
- [case-a1c1a979a288884c8809](../../../../store/cases/case-a1c1a979a288884c8809/363fa44c3c72243b0924f53e6bd93552e77e37f68a1215129a559366b5c58fcc.json) · 结论：recommendation:2
  卡片版本：`363fa44c3c72243b0924f53e6bd93552e77e37f68a1215129a559366b5c58fcc`
- [case-c85d8667f78c2cc8f53a](../../../../store/cases/case-c85d8667f78c2cc8f53a/6eac272c469021efc0fa86c1bd7b09b64347cd847ea3fb78fd57f022c9a82256.json) · 结论：recommendation:2, recommendation:3
  卡片版本：`6eac272c469021efc0fa86c1bd7b09b64347cd847ea3fb78fd57f022c9a82256`
