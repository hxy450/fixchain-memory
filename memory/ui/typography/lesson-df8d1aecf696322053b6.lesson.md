# 源横排有定宽图槽或仅用于测宽的子项时，保留其占位并按余宽排文字

ID：`lesson-df8d1aecf696322053b6` · 版本：3

[本主题](index.md)

## 何时使用

源 Compose Text 的名称无 maxLines 或单行限制，目标共享条目模板给文本补了 maxLines(1)、Ellipsis，或用定高把第二行裁掉。 源横向 LinearLayout 让 wrap_content 说明文字跟在定宽图或固定控件之后，目标 Row 已写 width('100%')，Text 仍以自然宽伸出或第二行被裁时也适用。 源调用图片槽时用 Modifier.size 定盒，目标只给空图分支定尺或填槽后丢宽高。源零高的文字子项专门统一列宽，目标省略或搬成仍不量宽的零高 Text 时也适用。

## 适用情境

用于可随可用宽度换行的列表或卡片标签，尤其同行还为数值及按钮保留独立槽位时。 源仅用于对齐的度量子项按其实际字体和约束给列留宽。

## 例外与边界

- 源有明确行数、溢出、固定高度或别的裁切约束时保留其实际限制。现有文字已按相同宽度与限制排版时沿用。
- 源允许横向滚动或有其他主动裁切、指定换行条件时按其规则。多个子项有权重时先恢复有效份额，单独的 flexShrink 在有正权重的 Row 不参与布局。

## 原因

最大行数与外盒高度都会截断原来可换行的标签，长名称无法完整显示。 Row 主轴定宽只限制父盒，普通子项默认不收缩。文字得到的布局宽比可见剩余列宽大时，一整行可能越界。 Row 的无权重项先占主轴空间，丢掉缩略图槽两轴尺寸可能把权重标题压到零宽；丢掉只占宽的占位会让同列内容左右跳。

## 做法

1. 沿源 Text 与父行识别 maxLines、softWrap、overflow 和真实剩余列宽。无源单行约束的标签去掉额外的 maxLines(1) 和省略策略，让 Text 自动换行。 横排有定宽兄弟时先扣兄弟盒、Row 内距和间距，看到默认自然宽越过余宽的 Text 则接第 2 步。 源图槽明确指定尺寸或源以不绘制的参照文本撑宽时，先还原该占位再分余量。
2. 文字是定宽 Row 的直接弹性子项且无正权重兄弟时，保持固定项占位，给该 Text 加 flexShrink(1)，两种高度分支都给同一宽约束。有正权重时，把文字放进有界权重槽，只有该槽分余宽时用 layoutWeight(1)，或直接给文字源算法分得的剩余宽；源高度为 wrap_content 时让文字和下部布局随行数增高，源定高或限行时保留该限制。
3. 图片 Builder 拆槽或恢复接线时，在有图和空图分支的共有外盒保留调用处的宽高，也可在各调用处给等效外盒。把尺寸写进前向槽约定，实际图形只在这个盒内缩放。
4. 源用零高文字保留列宽时，以参照文本实际字体、字号、字重和字距测自然宽。Stage API 12 起可用 `getMeasureUtils().measureText`，把 px 宽经同窗 `UIContext.px2vp` 转为 `constraintSize({ minWidth })` 的数值，失败时从独立等排版的实测节点取得宽，随字体及配置重测。源码已有固定对齐宽时沿用该宽。

## 可选检查

- 用本次最窄支持横屏和同项最长译文核定高、内容定高两个分支的折行、右边界、下方内容与源限制。
- 用不同固有尺寸的图片、缺图及短分数，核缩略图盒一样大、标题可见、对齐列仍保留参照宽度。

来源支持：3 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-036361d8949e7daf5247](../../../store/cases/case-036361d8949e7daf5247/c13fd2d3c873845a6b80e49b91ae8bf21a59ba21b8c781410440623289dcfa79.json) · 结论：diagnosis
  卡片版本：`c13fd2d3c873845a6b80e49b91ae8bf21a59ba21b8c781410440623289dcfa79`
- [case-bcc79fa7d3d15ef4a8b2](../../../store/cases/case-bcc79fa7d3d15ef4a8b2/e30fc67a72656c26df78d1cef5d67b912bde2f8ee301b7b3fc3f9cff5843baba.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:5
  卡片版本：`e30fc67a72656c26df78d1cef5d67b912bde2f8ee301b7b3fc3f9cff5843baba`
- [case-e4abf8f80dac25135b2e](../../../store/cases/case-e4abf8f80dac25135b2e/acc80a0833a62a53127d689cdb60aa0b50d731fac89421160491d624541b6ad4.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`acc80a0833a62a53127d689cdb60aa0b50d731fac89421160491d624541b6ad4`
