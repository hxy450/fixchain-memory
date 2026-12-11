# 源指定省略方向或库控件自行截断时，按原字符边界和末行策略取可见字面

ID：`lesson-86a20e67e7f1eabb2f64` · 版本：2

[本主题](index.md)

## 何时使用

Android TextView 用单行限制加 ellipsize=middle 或 start，尾部含扩展名或其他识别信息。目标写了不存在的 TextOverflow.MIDDLE，改成尾部 Ellipsis，或带关键字 Span 时省略把尾部裁掉。 单行标题源按字符到行末而目标退回整词，或库 TextView 未配 ellipsize 却须在第 N 行补省略号时也适用。

## 适用情境

用于宽度有界的 Stage 单行标签。文本直接渲染时先用原生省略位置，有片段高亮且需要固定可见范围时按实际排版先计算显示字符串。

## 例外与边界

- 文本能完整显示时保留原文。多行 START/CENTER 不套用单行枚举。混排精确截断按实际样式测量。源明确按词或确实不省略时沿用。

## 原因

TextOverflow 决定是否省略，EllipsisMode 决定在哪省略，改成行尾会把文件类型或标识后缀隐藏。

## 做法

1. 源单行指定 middle 或 start 时先保留实际方向。普通 Stage Text 自 API 11 写 maxLines(1).textOverflow({overflow: TextOverflow.Ellipsis})，middle 配 ellipsisMode(EllipsisMode.CENTER)，start 配 ellipsisMode(EllipsisMode.START)。 源单行 Toolbar 或 TextView 走字符级 END 时，Stage API 11 起对该行在同一省略链加 wordBreak(WordBreak.BREAK_ALL)，保留单行及尾省略。要求严格字形与边界预算时按第 2、3 步明确测量。
2. 需要按截后区间构建 Span 高亮，或 Stage API 9 至 10 时，在有界文本区用 onAreaChange 取得扣除内边距后的可用宽。API 12 起用当前 UIContext 的 vp2px 和 getMeasureUtils().measureText，API 9 至 11 用活动文本区的全局 vp2px 和 @kit.ArkUI 的 MeasureText.measureText，以 px 比较可用宽与测量结果，测量与显示使用同一有效字体、字号、字重和字距。
3. 能放下时保留原文。超宽时 middle 在字符边界保留两端并插入 …，start 保留最长可容纳的尾部。先给 middle 的后半分配半个剩余宽度，再用余量保留头部。候选按代理对或更完整的文本簇边界截取，在宽度随保留长度单调时可二分，并复测实际将显示的完整候选。 END 保留实得宽内可容纳的最长前缀和 …。锁定的第三方 TextView 在 XML 未设 ellipsize 仍自行裁切时，沿真实策略重排。pixlui 3.0.1 的这类空格回退策略用 Paragraph 按相同字面、字号和可用宽排原文，能容纳时原样显示；溢出 N 行时从第 N 行末端候选按空格回退、去除命中规则的尾标点、加 …，按实际末行起止索引重排到 N 行。无可回退边界时按实际库分支。
4. 按宽度、原文和排版属性缓存结果，先截断再从可见片段生成高亮。若高亮会改变字宽，以生效样式复测；布局宽度或有效排版变化时重算。

## 可选检查

- 用能全部放下和刚好溢出的字符串核外观，覆盖含代理对和尾部标识的文件名，以及高亮跨到被截去区域的情况。
- 用多长词标题、较长多行正文和没有空格的字串比较两端可见片段。

来源支持：2 张卡 · 已知 1 次迁移（部分未记录） · 已知 1 个应用（部分未记录）

## 来源（按需复核）

- [case-1cad884865343910ce02](../../../store/cases/case-1cad884865343910ce02/27369625dcbbe450f68beab2e162e179bde87573f0d20d5282655293b42e24d3.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`27369625dcbbe450f68beab2e162e179bde87573f0d20d5282655293b42e24d3`
- [case-a767fbce6dbdeb152c90](../../../store/cases/case-a767fbce6dbdeb152c90/89be36740c387ae24ae94ed98391b3c233f903f9dfb845c26339844a0cc5108d.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`89be36740c387ae24ae94ed98391b3c233f903f9dfb845c26339844a0cc5108d`
