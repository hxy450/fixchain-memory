# WaterFlow 多列时每个 FlowItem 先写 width('100%') 再加 padding：否则子卡片按瀑布流整宽测量，被列边界裁切或盖住相邻列

## 何时使用

界面实现阶段，把多列瀑布流（自适应列数或按窗口断点切列）转换为 WaterFlow/FlowItem，确定每个 FlowItem 及其子内容的宽度约束时

## 适用情境

源端用 LazyVerticalStaggeredGrid（Adaptive/Fixed 列）、StaggeredGridLayoutManager 等多列瀑布流；目标 WaterFlow 的 columnsTemplate 在宽窗下为两列及以上（或用 sections 分段、某段 crossCount 为 2 及以上：设了 sections 时 columnsTemplate 被忽略），FlowItem 内是根节点 width('100%') 的卡片或整块内容（头部引导块、尾部占位），FlowItem 上没有设宽度（只加了 padding/margin 表达项间距，或什么都没加）。单列窗口下两者等宽，看不出问题。

## 例外与边界

- 项间距原本写成 FlowItem 的 margin 时，补 width('100%') 的同时把它改成 FlowItem 的 padding，或改用 WaterFlow 的 columnsGap、rowsGap；不要让 width('100%') 和 margin 同时留在 FlowItem 上：外边距在计算位置时算作组件大小的一部分，会把项撑出列宽。

## 原因

在已观察环境（HarmonyOS 6.1.1 / API 24 模拟器的宽窗）中，未设宽度的 FlowItem 自身按列宽排布，但其子组件的 width('100%') 按瀑布流可用宽度测量，卡片宽于所在列，超出部分被 WaterFlow 裁掉；单列时列宽等于瀑布流宽，偏差只在多列断点出现，仅以编译通过收口时不会暴露。未查到 ArkUI 文档对这一测量参照的说明，结论来自修复前后的布局实测；HarmonyOS 6.1.0 / API 23 模拟器上同一写法表现为卡片扩张到整行、盖住右列，右列点不到。

## 做法

1. 每个 FlowItem（含头部整块、尾部占位）都写 .width('100%')，再在 FlowItem 上加 padding 表达源端项间距；不要假定列宽会自动成为子组件百分比宽度的参照。
2. 同工程已有 WaterFlow 页面时，先确认它们的 FlowItem 已写 width('100%')，再沿用其修饰链（宽度与内距的写法），同类信息流各页保持一致；发现一处 FlowItem 缺宽度时，全工程检索 FlowItem( 一并补上。
3. 源端把某项标为整行跨列（StaggeredGridItemSpan.FullLine 一类）时，width('100%') 只让它填满所在列；需要整行显示时用 WaterFlow 的分段（sections/WaterFlowSections，API 12 起，每段单独设列数）或把该项移到 WaterFlow 之外，按当前任务契约选择。

## 可选检查

- 规格把多列断点列为视觉验收项时，在一个多列宽度下用布局 dump 或截图核对 FlowItem 与其子卡片根节点的宽度一致

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 androidx.recyclerview:recyclerview 1.0.0、1.4.0（源码包，Google Maven；1.4.0 为最新正式版）；平台资源、源码不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕WaterFlow 没有设置 columnsTemplate 时默认 '1fr'，即单列
- 〔适用情境 / 做法第 1 步〕androidx.recyclerview 的 StaggeredGridLayoutManager 纵向、列表宽度是确定值（宽度测量模式 EXACTLY）时，每列宽 mSizePerSpan = 列表宽减左右内边距后除以 spanCount（整除）；非整行（LayoutParams 没设 fullSpan）的子项：layout_width=match_parent 的量成恰好一列宽，wrap_content 的最多一列宽，写成具体尺寸的按这个尺寸量、不受列宽限制；整行（fullSpan）的子项不论 layout_width 写什么都按整个可用宽（列表宽减左右内边距）量；以上几种都再减去子项自己的左右 margin 和 ItemDecoration 的左右偏移；列表宽度不是确定值时，布局后按已量子项里最宽的一项（fullSpan 的按其宽度除以 spanCount 计）回算每列宽（1.0.0 与 1.4.0 相同）
- 〔适用情境〕WaterFlow 设了 sections（WaterFlowSections，API 12 起）分组混合布局时，columnsTemplate 和 rowsTemplate 被忽略，每段的列数由该段的 crossCount 决定；也不能单独设 footer，可用最后一段作尾部
- 〔适用情境〕WaterFlow 的 columnsTemplate 自 API 22 起另有 columnsTemplate(value: string | ItemFillPolicy) 重载：传 ItemFillPolicy 时按 WaterFlow 组件宽度所在的断点定列数，fillType 为 PresetFillType.BREAKPOINT_DEFAULT（默认）时 sm 及更小（宽度 < 600vp）2 列、md（600–840vp）3 列、lg 及更大（≥ 840vp）5 列，每列 1fr；BREAKPOINT_SM1MD2LG3 为 1、2、3 列，BREAKPOINT_SM2MD3LG5 为 2、3、5 列
- 〔原因〕多列 WaterFlow 里 FlowItem 没写宽度、其子卡片根节点写 width('100%') 时，设备上 FlowItem 按列宽排布，卡片却按瀑布流整宽测量（两列时约为列宽的 2 倍），超出列边界的内容被裁掉、第二列超出窗口；单列时两者等宽看不出
- 〔原因〕尺寸设置文档开头说明：组件尺寸用百分比设置时，按最近一个设置了固定大小的祖先节点的尺寸计算（width 小节写作以父容器宽度为基础值）；文档没有专门说明 FlowItem 的列宽是否算作这个参照
- 〔原因〕组件没有设置 width 时，默认宽度取完整容纳自身内容所需的宽度
- 〔标题 / 原因〕WaterFlow 用 sections 分段、内容段 crossCount 为 2 时，FlowItem 没写宽度、里面卡片的根节点写 width('100%')，设备上单张卡片扩张到整行宽、盖住右列，右列卡片点不到，几列卡片互相覆盖，右侧卡片可跨出屏幕；FlowItem 写了 .width('100%') 时两列卡片各在本列内、右列卡片能点开
- 〔做法第 1 步〕官方多列瀑布流示例在 columnsTemplate('1fr 1fr') 下也给 FlowItem 显式写 .width('100%')
- 〔做法第 2 步〕FlowItem 的接口只有无参的 FlowItem()（API 9 起），只能作为 WaterFlow 的子组件，只支持单个子组件，没有自己的属性（只有通用属性）
- 〔做法第 3 步〕WaterFlow 分段的 SectionOptions.crossCount 在纵向布局时是该段的列数，默认 1，小于 1 按默认值处理
