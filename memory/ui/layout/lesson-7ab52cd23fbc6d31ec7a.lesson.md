# WaterFlow 多列中子卡片写 100% 时，把尺寸约束落到 FlowItem 的分配轨道

ID：`lesson-7ab52cd23fbc6d31ec7a` · 版本：2

[本主题](index.md)

## 何时使用

源瀑布流条目要占满所在列，目标切到多列时只在卡片根写 width('100%')，FlowItem 本身只加间距或没定宽，内容从列内横向溢出或被裁切。横向多行的同类百分比高度也按所属轨道处理。

## 适用情境

用于有界 WaterFlow 的直接 FlowItem 普通项、复用项及实际保留的首尾块。每项按当前列或行（包括所属分组的通栏）确定横截面，并保留源项间距和沿滚动轴自然量尺。

## 例外与边界

- 源有独立定尺或明确按内容收缩的项按源有效尺寸。现有包层已给内层等效的轨道尺寸、留白和裁切边界时沿用。
- WaterFlow 自身的 footer 构造器产生的内容按实际尾部节点定尺寸。只有作为 FlowItem 参与排布的尾部块使用 FlowItem 尺寸。

## 原因

容器把轨道分给 FlowItem，内层百分比却可能仍以瀑布流全宽量尺，只有 padding 不能为它建立列宽基准。图片、文字和操作因此被切掉或压到邻列。

## 做法

1. 遇到多列的满列项且只有卡片根声明 width('100%')，给 WaterFlow 的直接 FlowItem 显式 width('100%')，同轴外距必须保留时先按第 2 步扣除，内层仍按项的内容区取 100%。仍由 FlowItem 承载的首尾块、占位和复用项一并按各自轨道定宽，宽窄断点共享这层约束。
2. 把项内空白留在 FlowItem.padding，均匀列间空白用 columnsGap，横向布局的行间空白用 rowsGap，同一段留白只落一处。必须保留同轴外边距时，用确实分配到的轨道尺寸减两侧外距（最低为零）作为 FlowItem 的该轴尺寸。
3. 纵向及逆向的列宽随有效 columnsTemplate 切换，Stage API 22 起按 ItemFillPolicy 切列也使用第 1 步。Stage API 12 起用 sections 时按该组 crossCount 定轨道，源 FullLine 或 isFullSpan 的实项各自用单轨道分组，普通项按源列数分组并保持分组 itemsCount 总和与渲染项数同步。
4. 有界横向多行 WaterFlow 按 rowsTemplate 或分组 crossCount 分行。当源要求条目撑满分配到的行且里面写百分比高度时，在 FlowItem 上显式 height('100%')，保留滚动轴上源有的宽度约束。

## 可选检查

- 在实际多列窗口量 FlowItem 及子卡片的 bounds，子盒应落在该项扣除内距后的内容区。分别核普通项、仍渲染的首尾块及通栏项，切回窄窗确认留白和主轴滚动。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-1d1640849d48e2a8a1f3](../../../store/cases/case-1d1640849d48e2a8a1f3/2d93a41dc60d78bdc8ee5ea6f193e860f05c6a5d27389f2fea429ed643626fac.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`2d93a41dc60d78bdc8ee5ea6f193e860f05c6a5d27389f2fea429ed643626fac`
- [case-caa6af1dd62533f0f610](../../../store/cases/case-caa6af1dd62533f0f610/75590bd3ca2e56358680242b3746a5746b673fe8484a89c600f0ae129d83c364.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`75590bd3ca2e56358680242b3746a5746b673fe8484a89c600f0ae129d83c364`
