<!-- lesson-6cb9ad45093ce2ca28af · 由 lesson-bc5b8558ab086168b462 那组卡重新归并 · 改写库里的 lesson-6cb9ad45093ce2ca28af -->

# TableLayout 按单列单元格的测量最大宽定列，有外置表头时保留测宽行，拉伸收缩按源端分配宽差

## 何时使用

规格提取或页面转换时，源 TableLayout 以单列单元格定宽，目标规格或 ArkUI 实现却把它改成等宽、百分比、fr 或固定权重。

## 适用情境

表体可能在滚动容器内，外置固定表头与表内测宽行用相同文字和右内距。表格也可能声明 stretchColumns、shrinkColumns 或使用带外边距的单元格。

## 例外与边界

- 跨列单元格只占用已有列宽之和。GONE 的行或单元格不参与列宽初测，仍参与布局的 INVISIBLE 行或单元格照常参与。
- 外置表头若本来独立按内容排布，保留其自然宽与内距。源端确实要求同列边界共享时，外置表头才使用与表体相同的列槽宽。

## 原因

TableLayout 先测量单列单元格并按列取最大值，然后按可拉伸或收缩的列分配宽差。固定比例丢掉了这一测量关系。测宽行提供的是表体的宽度下限，外置表头未必跟随表体中的更宽内容。

## 做法

1. 识别以 TableLayout/TableRow 测宽的源表格。源端没有比例列而目标写了比例或权重时，打开原始布局和动态 addView 所用参数，恢复逐列测宽；合成快照按 meta.json 的 layout_sources 回原 XML 补齐内距、行高与可见性，规格冲突写进转换报告。
2. 每列取非 GONE 单列单元格的测量外宽最大值，含内距和左右外距。源端明确用固定宽的单元格按固定宽计；以单行自然宽测宽的表格，照源字体样式测文字，外置表头的测宽贡献也按其文字与原内距计算。测宽副本只参加计算，外置表头保留自己的可见排布。
3. ArkUI 单行文字可用 UIContext.getMeasureUtils().measureText 测宽后用同一 UIContext.px2vp 转成 vp。已有自然宽节点可读 onAreaChange 的宽度并按 vp 使用；在施加列宽前测量，已计入节点宽度的内距只加一次。
4. 表宽有明确约束且设置 stretchColumns/shrinkColumns 时，先扣表格左右内距，再以可用宽减自然列宽之和。正差只加给可拉伸列，负差只扣可收缩列，* 取全部列，按 Android 整数 px 分配后换成 vp；指定列含越界项时先按配置项数分配，再按实际参与项分摊越界项留下的整像素差额，二次补差超过该列当前宽时按源码置零。

## 可选检查

- 换用宽表头、宽正文与窄窗口复核列宽。分别比较外置表头的自然宽和表体列槽宽，并确认测宽副本不额外显示。

来源支持：2 张卡 · 已知 1 次迁移（部分未记录） · 已知 1 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 原因 / 例外与边界 / 做法第 1、2 步〕TableLayout 先扫描非 GONE 的 TableRow 并逐列取最大宽；TableRow 初测只计存在且非 GONE 的单跨单元格，首轮宽等于测量宽加左右外边距，跨列与空位的初测贡献为 0；最终跨列槽宽由所跨的列宽相加。
- 〔原因 / 做法第 2 步〕TableLayout.findLargestCells 会把参与测量的 TableRow 自身高设成 WRAP_CONTENT，单凭在直属 TableRow 上声明 layout_height=0dp 不能推得运行时行高为零；GONE 行则整个跳过。
- 〔做法第 2 步〕TableRow 的单跨单元格初测中，WRAP_CONTENT 使用由表宽测量约束导出的子级规格，固定宽使用 EXACTLY；MATCH_PARENT 分支使用 UNSPECIFIED 规格。
- 〔原因 / 做法第 4 步〕TableLayout 以父级分配宽减表格左右内距作为可用宽，宽差按方向由相应列集合承担；* 的除数为实际列数，显式列表的除数先用配置项数，除法按整数 px 向零截断。部分显式列越界时，以初次每列宽差乘越界项数再除以有效项数作二次补差；全越界时无列获得宽差；二次补差大于该列现宽时，源码把该列置零。
- 〔做法第 3 步〕API 12 起可通过 this.getUIContext().getMeasureUtils() 获取测量实例，UIContext.getMeasureUtils(): MeasureUtils 与 MeasureUtils.measureText(options: MeasureOptions): number 配合返回单行文字宽度，单位 px；UIContext.px2vp(value: number): number 同样从 API 12 起提供。
- 〔做法第 3 步〕API 8 起 onAreaChange(event: (oldValue: Area, newValue: Area) => void): T 在常规布局引起实际大小或位置变化时通知，Area.width 为 Length，布局尺寸单位为 vp；仅渲染变换产生的位置变化不走这个回调。
