# Compose 行高裁掉首尾余量时，分开 ArkUI 单行自然高度与多行基线间距

## 何时使用

源 TextStyle 指定行高并裁掉首尾行高余量。目标主题给所有 Text 加 .lineHeight，将行高加进横列定高，或用行高减单行自然高度来算行间距。

## 适用情境

源 includeFontPadding 为 false 且有效 Trim.Both 的单行、需要留出一行的空串与多行内容。

## 例外与边界

- 源保留 FontPadding、首尾余量、缩小行高或使用混合字体与回退字形时，按实际基线与首尾边界布局。单字体标定仅用于对应的样式和缩放。
- API 12–19 的 lineSpacing 只有无配置写法，首尾留量另按源表达。

## 原因

裁掉首尾余量后，单行盒取自然行高，多行步距仍由源行高约束。ArkUI 整行行高会撑大单行，单行盒高度也不能代入多行间距的标定。

## 做法

1. 按源 includeFontPadding、LineHeightStyle 和行数分流。有效 Trim.Both 的正常单行省去整行 lineHeight，空串要保留一行时设 constraintSize({ minHeight: 当前字体自然行高 })。
2. 多行且源裁首尾时，API 20 起从 @kit.ArkUI 导入 LengthMetrics，用 lineSpacing(LengthMetrics.fp(s), { onlyBetweenLines: true })，移除冲突的 lineHeightMultiple 与整行 lineHeight。已在相同字体、字号、缩放和 SDK 下标定步距为字号加间距时，s = 源步距 − 字号，按同一字体尺度表达。
3. 更换字体、字号、缩放或行高路径时，用相同约束下的两行基线差标定 s，再对照多行块首尾。缺少标定时，已对齐的独立多行表达继续沿用，把自然高修正限制在单行分支。
4. 横向 List 或卡片必须定高时，累加单行实高与源其余间距。字体度量可作初值，回退字体、缩放或约束变动时用 onSizeChange 读 Text 实高，排版表分别提供自然高与标定值。

## 可选检查

- 在同一约束下分别核单行、空串和多行的首尾边界、基线差与横列高度。
