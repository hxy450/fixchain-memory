# 正文按实际折行展收或安排后续视图时，用有效宽度排版，展开控件由实得溢出决定

ID：`lesson-7dc9864cdafc2cd4cf36` · 版本：4

[本主题](index.md)

## 何时使用

源 Compose 阅读正文用 onTextLayout 的 didOverflowHeight 或 hasVisualOverflow 决定展开入口，限 N 行与不限行可切换。目标用字符数猜溢出、用独立测量给 Text.height 定高、把 vp2px 后的列宽作为无单位 constraintWidth，或把默认 Clip 写成 Ellipsis 时适用。源 Android END 或 Compose Ellipsis 要保留末行词前缀，以及 TextView 折行后增高推开后续视图而目标自算坐标时也适用。

## 适用情境

用于 ArkUI 中需要正确折行、展开控制或省略形态的阅读文本。有链接、主题或行内样式时，实际测量和可见文本使用相同的段落约束。也适用于同一字体和段落约束下，按实际折行高度排后续固定位置的视图。

## 例外与边界

- 源只关心不折行文本的横向溢出时按第 8 步的宽度分支。源接受按词省略时可用等效平台默认项。允许所有行按字母断开时，API 11 起可用 BREAK_ALL 配 maxLines 和 Ellipsis。
- 源没有实际限行、溢出驱动界面、测得高度驱动布局的需求，或已有同样测量与呈现时沿用。

## 原因

有效宽度、字形和换行决定排版行数。测量的 constraintWidth 输入默认是 vp，结果宽高是 px，混用会少算折行。把测得的高度回写成可展开 Text 的固定盒高会截去本应可见的行，也会使展开仍被同一高度限制。省略策略还会改变末行或前序行的断行位置。

## 做法

1. 先沿源 Text 调用读出生效宽度、折叠限行、溢出条件和裁切方式。展收正文由 Text 自然定高，收起用源 N 行，明确省略时用 TextOverflow.Ellipsis，Compose 未设 overflow 时用 TextOverflow.Clip，展开去掉行数上限或用 maxLines(2147483647) 并传全文。源标签增高只为排开后续固定位置时，走第 2、6 步。
2. 用实际 Text 内容内宽，onAreaChange 的 vp 宽，或 API 12 起从 onSizeChange 取得的 vp 盒宽，扣掉已含的 padding。用 API 12 起 UIContext.getMeasureUtils().measureTextSize，constraintWidth 直接传 vp 数值或等宽的 vp 字符串，匹配正文、有效字号、字重、字型、行高、字距与断行，返回的 px 在同窗与 vp 坐标合用时经 px2vp 一次。
3. 源判断纵向溢出时，以等效排版的不限行 px 高度与限 N 行 px 高度比较，只有确实等高且无额外首尾留量时才用 fp2px(生效 fp 行高) × N 作上限。MeasureOptions 无法复现的富文本或自定义样式，用同宽同样式的已布局不限行 Text 在 API 12 起通过 TextController.getLayoutManager().getLineCount() 取行数，源另设高度上限时再比实排高度。 文本、宽度或有效排版变化后重算。
4. 源需要末行字符前缀加省略号且前几行继续折词时，保持原 BREAK_WORD。全文不超限时显示原文。超限时以实际同宽排版求能完整放进 N 行的最长「前缀 + …」，在 Unicode 字符边界截取。能证明测量单调时可二分，求前缀时用不限行测量，避免测量本身裁掉超出行。
5. 手算的字符级尾省略字符串只进入超限的折叠分支，测量尚未返回时先显示原文与源限行和裁切，展开后仍显示完整正文。用 Span 或等效样式文本保留链接区间及独立点击。
6. 源 wrap_content 高的标签在当前列宽内需要挤开下一行时，按第 2 步用不限行的实得高度加原边距安排后续视图。仅当同一字体设定、无额外首尾内距且每行占用相同高度时，用同单位的多行高／单行高估计行数。需要精确行数或测量不能复现字体、段落时按第 3 步从实际排版取值，测量结果无效时也保留实排。
7. 源给展收尺寸变化做动画且 Text 和宿主已布局时，在同窗 UIContext.animateTo 的闭包里切换展开状态，传入源持续时间和等效曲线。Text 的最终高度和行数由实际段落布局决定。
8. 源的溢出条件还包含不折行文本的横向溢出时，用同样式的 MeasureUtils.measureText 测自然宽，以 vp2px 后的内容内宽作 px 阈值。在相同配置下合并源实际需要的纵向和横向判据。

## 可选检查

- 核未超长时原文不添符号，超长时前序行仍按源折词，末行是实际可见的最长前缀和 U+2026。
- 分别用相同字符数的窄字与宽字、宽窄视口、放大字体和带多个链接的正文检查展开钮、Clip 和链接。
- 用已知会在实际列宽折行的长译文和默认短译文分别核测量高度与后续视图位置，尤其在密度不为 1 的窗口。
- 选一个超过 N 行的正文，核收起有源限行及省略形态和入口，展开可读全文，缩回及缩窄窗口后按新的实际排版重算。

来源支持：4 张卡 · 4 次迁移 · 4 个应用

## 来源（按需复核）

- [case-5a84af0e2f5c593b9f0c](../../../store/cases/case-5a84af0e2f5c593b9f0c/f6280a7d291a210e421e337c3b743766eb669f330a17e01f30c13dc5b5d87f0c.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:5, recommendation:6
  卡片版本：`f6280a7d291a210e421e337c3b743766eb669f330a17e01f30c13dc5b5d87f0c`
- [case-b57f1b660260b8843ce3](../../../store/cases/case-b57f1b660260b8843ce3/9d8f27303406a2629a4476216e6fe2dc7c361a14664f1a431756804ef3b88320.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`9d8f27303406a2629a4476216e6fe2dc7c361a14664f1a431756804ef3b88320`
- [case-c9b644a6ff597dea2c30](../../../store/cases/case-c9b644a6ff597dea2c30/a0b71aca2011a6d0a08418edc5b0f6ad2901a48f30d16ce94743d050eab0d148.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`a0b71aca2011a6d0a08418edc5b0f6ad2901a48f30d16ce94743d050eab0d148`
- [case-deff0a401e40f1faa419](../../../store/cases/case-deff0a401e40f1faa419/01aa104a1dc162efa931752102cd5466e8c021daa1c90803852be9bb7fc4109a.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`01aa104a1dc162efa931752102cd5466e8c021daa1c90803852be9bb7fc4109a`
