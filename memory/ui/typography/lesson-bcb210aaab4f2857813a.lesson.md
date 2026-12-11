# TextView 的默认行框决定纵向排布时，按单行高度、多行基线及首末留量给 ArkUI Text 定高

ID：`lesson-bcb210aaab4f2857813a` · 版本：4

[本主题](index.md)

## 何时使用

源 TextView 只给字号或 textAppearance，单行或换行后的 wrap_content 高度会推移列表副行、偏好、标题、正文或按钮，目标 Text 只设字号或用额外 margin 补差时适用。源在定高盒中贴顶而文字偏高、适配器让空文本继续占位、或合成快照缺 bounds 时也适用。

## 适用情境

用于规格和实现 View 文本的高度、首行基线及行间距，区分单行、实际折行、空值与显隐，以生效字体、字重、字号缩放、宽度及回退字体策略为准。

## 例外与边界

- 源实际可能折行、自动缩字、启用回退字体行距或被父容器卡住高度时，取这些条件下的源完整测量结果。固定外高、源 minHeight、compound drawable 与内距按有效约束保留。已复现外高、基线与换行或截断行为时沿用。

## 原因

TextView 的单行外高可包含字体 top 到 bottom，多行含首末字体留量而中间按基线步距排列。只迁字号或逐行套单行外高会改变标题、副行与下方控件的位置。

## 做法

1. 遇到只给字号、空值仍占位或目标顶边对齐但基线偏移的 TextView，规格按实际单行、折行和可见性记录文字外高、首基线、相邻基线差及首末留量。有同字面、字重、字号缩放和宽度的源测量就用它，否则用同配置布局度量。没有可用字体或非合成边界时登记需要在源设备量的控件和这几项，顶部锚定或定高也记录首基线相对盒顶的距离。按 inflate 与 bind/getView 核空值和 VISIBLE、INVISIBLE、GONE。
2. 普通单行走 BoringLayout 且没有有效替代度量时，includeFontPadding 默认为 true，取整数 bottom−top 为文字区高度、−top 为首基线。关闭时取 descent−ascent 和 −ascent。外盒另计 compound padding、最小高与父尺寸限制，首基线保留内距和竖直 gravity 的贡献。
3. 单行目标按源文字区高度设置 Text.lineHeight，并移除会覆盖该值的 lineHeightMultiple，外高由 Text 或包裹层 height 承接，按源首基线补足盒内垂直位置。按密度和有效字号倍率转换度量，固定逻辑值显式用 vp，字体相关值随缩放更新。外盒正确且只有贴顶基线不齐时，保留锚点，在盒内按同字面的首基线差调顶部内距或子文本位置。
4. 均匀多行按实际相邻基线距设置固定 Text.lineHeight 并移除冲突的倍数设置。源未设行高、附加行距和样式跨度且各行用同一字体度量时，内行以 descent−ascent 定步距，开启 includeFontPadding 时只在第一行上补 ascent−top、末行下补 bottom−descent，关闭则不补。源实际关闭 fallbackLineSpacing 时（如兼容默认 targetSdk < 28 且未显式开启），回退字形仍用源布局的基础行距，目标固定该步距并核字形完整。开启回退行距、存在不同字重或字号及特殊行距时，按源实际各行与首尾边界表达，避免用同一字体标定替代。
5. 适配器实际留着可见空标题或正文时用空格，空文字条用 U+200B。目标仍不给同等外高时建立按源测得的空行盒。INVISIBLE 对真实节点或包裹层设 Visibility.Hidden，GONE 用 Visibility.None 或移除节点和占位。
6. 纵向连续文字分别给各自的源外高，保留源内外距和独立分隔线。目标用来补字体高度的额外 margin 去掉，源布局明示的行距照留。

## 可选检查

- 对本次受影响的单行及其下方相邻节点核累计位置，同时核文字基线未被目标行盒裁掉。
- 顶部锚定文字取相同配置的盒顶和首基线。只支持截图时用同字面取首个可见笔画的顶距。
- 按绑定分别走可见空文本、INVISIBLE 和 GONE，核相邻日期、正文及文字条的位置。
- 用同宽度的多行正文和实际回退字形对照首末边界与基线差，并核缩字后采用对应字号的度量。

来源支持：4 张卡 · 已知 3 次迁移（部分未记录） · 已知 3 个应用（部分未记录）

## 来源（按需复核）

- [case-0a592ebcc5ad2dd158e6](../../../store/cases/case-0a592ebcc5ad2dd158e6/e5f8608441060689148f8a1c5b72e51fd7091b2818e6255748020dccb6b10333.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`e5f8608441060689148f8a1c5b72e51fd7091b2818e6255748020dccb6b10333`
- [case-5f8338dca042154176b8](../../../store/cases/case-5f8338dca042154176b8/f9f2d19b47687bf651ac86367334db8025f432666125cb7ea6a5790c888c95af.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`f9f2d19b47687bf651ac86367334db8025f432666125cb7ea6a5790c888c95af`
- [case-64a967d716ed18688332](../../../store/cases/case-64a967d716ed18688332/ca7bfbe7434eda2cf305ccfefcdcb5447cbdd6a9fd3090899a3b3d48d9f6ff2e.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`ca7bfbe7434eda2cf305ccfefcdcb5447cbdd6a9fd3090899a3b3d48d9f6ff2e`
- [case-c3ff122a5abfda1fa55d](../../../store/cases/case-c3ff122a5abfda1fa55d/96c80bfff7f5cf6fc15aca07941c0cdce602be25ebd347262fb4f28be641a783.json) · 结论：diagnosis, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`96c80bfff7f5cf6fc15aca07941c0cdce602be25ebd347262fb4f28be641a783`
