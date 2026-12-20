# Row 子项同时有 weight 与 fillMaxHeight 时，layoutWeight 只管主轴，交叉轴另写 height('100%')

ID：`lesson-cfbc08c2b4f7db900830` · 版本：3

[本主题](index.md)

## 何时使用

界面实现阶段，把 Compose Row 里带 weight 的子 Column（卡片文字列、内容列）转成 ArkUI 并确定它的宽高时

## 适用情境

源 Row 有确定高度（固定高度，或用 height(IntrinsicSize.Min)、height(IntrinsicSize.Max) 让行高由定高的兄弟决定；Row 没有任何高度约束时，fillMaxHeight 撑到 Row 外层给的最大高度、外层无界时按内容取高，都不是兄弟撑出的高度），子 Column 用 weight(1f) 分配横向余量、用 fillMaxHeight() 占满父行高度，列内再用 verticalArrangement 纵向居中或分散；目标写成 Row 里带 layoutWeight 的 Column。

## 例外与边界

- 父 Row 没有确定高度、高度由这一列的内容撑开时，百分比高度无从落地：先按源端确定父行高度，再让子项撑满

## 原因

layoutWeight 只在主轴上分配尺寸；Row 的子项没设 height、也没设 alignSelf(ItemAlign.Stretch) 时，在交叉轴上按自身内容取高；没设 alignSelf 时按父 Row 的 alignItems 摆放（ArkUI Row 没设 alignItems 时默认 VerticalAlign.Center，竖直居中；Compose Row 没写 verticalAlignment 时默认 Alignment.Top，贴顶）。只写 layoutWeight 时文字列高度等于内容高度，列内的纵向居中或分散失去作用，纵向位置改由父 Row 的对齐决定，和源端占满整行高度后再在列内排布的结果不同。

## 做法

1. 两轴分开落实：weight 写成同值的 layoutWeight，fillMaxHeight 写成 height('100%')（源端父 Row 设了固定高度、目标父 Row 同样设 height 时；源端父 Row 用 height(IntrinsicSize.Min) 或 height(IntrinsicSize.Max) 让行高跟着定高的兄弟时，目标父 Row 不设 height，子项写 alignSelf(ItemAlign.Stretch)，拉伸到 Row 的交叉轴尺寸——父 Row 没设 height 时百分比高度以什么为基数文档没有单独写，总说明写的是参考最近设了固定大小的祖先，不能指望 height('100%') 等于行高；源端父 Row 没有任何高度约束时，fillMaxHeight 撑到 Row 外层给的最大高度，外层高度无界（如纵向滚动列表里）时不起作用、子项按内容取高，目标照这个实际高度写），列内的 verticalArrangement 照写成 justifyContent；写完对照源修饰链逐轴确认，不因写了 layoutWeight 就省掉交叉轴的尺寸约束。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-6654b1d5ce48094e56d4](../../../../store/cases/case-6654b1d5ce48094e56d4/b5898550f48cabe0b03460e383622ac45ca08edec5079c9997e19ef8f12e08f8.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`b5898550f48cabe0b03460e383622ac45ca08edec5079c9997e19ef8f12e08f8`
