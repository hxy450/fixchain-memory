<!-- lesson-59b384fbf6e7d2aaf48b · 由 lesson-2a2924aaebbfbea80780 那组卡重新归并 · 新建 -->

# Compose 行高裁剪首尾时，ArkUI 单行用自然高，多行单独校准行距，横向列表按文本实高定尺寸

## 何时使用

规格提取、界面实现或视觉修复时，把有效 Compose 行高写入 ArkUI Text、共享 AttributeModifier 或依赖文本实际高度的容器尺寸。

## 适用情境

源端有效行高来自 Typography、合并后的 TextStyle 或 Text 的 lineHeight 参数，includeFontPadding 为 false，LineHeightStyle 采用默认值或显式等效的 Trim.Both 与 Fixed。目标把行高原样写进 Text.lineHeight，把行高减自然盒高当作共享 Text.lineSpacing，或把排版行高代入按内容包裹的父容器定高公式。

## 例外与边界

- 源端启用 includeFontPadding、保留任一端的额外行高或采用其他行高模式时，按源端实际的首尾留白、基线间距及盒高做对照，保留原有约束。
- 源端为空时撤掉节点或收起空间的，沿用其显隐条件和高度。
- 目标的对应分支已经满足源端的单行盒高、多行基线间距与段落总高，或容器高度已经取同样约束下的实际内容高度时，沿用该分支。

## 原因

Compose 的双端裁剪让非空单行保留字体度量，多行的相邻基线仍受排版行高控制。ArkUI 的固定行高会抬高单行盒子，行间距属性采用的基准也可能与字体自然盒高不同。把一个排版值同时当成单行盒高、行间距的折算基准和父容器的定高依据，会一起改变文本与周边布局。

## 做法

1. 先从最终 TextStyle、继承样式和调用点记下行高、行高模式、首尾裁剪和字体 padding。源端为无字体 padding、首尾均裁剪的固定行高，而目标把行高直传 `.lineHeight(...)`、用 `lineHeight − 自然盒高` 算共享 `lineSpacing`，或把排版行高算进包裹内容的定高时，按下列分支改对应使用点。
2. 源端非空文本整段排成一行，或限行后已实测仍取自然盒高时，去掉目标该分支的局部或共享 `.lineHeight(...)`，保留字体、字号、字重、字间距和限行行为。共用排版定义分别提供单行自然盒高和段落基线间距，单行盒高优先取同字体同字重的布局实高，使用已确认的同一字体文件时可用实际字号乘 `hhea` 的 `(ascender − descender) / unitsPerEm` 估算。
3. Stage 模型下，可换行文本从 API 20 起以 `.lineSpacing(..., { onlyBetweenLines: true })` 代替直传的固定行高，用同字体、字重、字号、缩放和目标 API 的同段两行样本先标定基线距离。样本确认基线间距为 `fontSize + spacing` 时，字号和所需基线间距同为 fp 就用 `LengthMetrics.fp(lineHeight − fontSize)` 传正差值，按当前窗口实际 vp 落值时用 `LengthMetrics.vp` 传同单位的正差值，差值为零可省略行间距。
4. 目标 API 低于 20、需要负间距、另设行高倍数或上下限，或者当轮无法标定时，只落地可确认的单行改动，多行保持现状并把待解决的差异留给实测。修改共享属性前记录当前段落的行数、基线间距和总高，保留已达标项作回归基线，改后用同宽样本对照源端的单行盒高、段落行距和总高。
5. 空串在源端仍保留一行位置且目标 Text 塌到零高时，保留节点并设 `.constraintSize({ minHeight: 单行自然盒高vp })`，沿用正常字体样式。
6. 目标横向 List 等容器确需显式定高且源端按内容包裹时，用修正后的单行盒高加上其他沿高度堆叠的子项、间距和内边距，列表项高度不同时按源端的交叉轴约束取应参与测量的项的最大值。相加前统一为 vp，API 12 起可用当前 UIContext 的 `px2vp(fp2px(值))` 换算字体尺寸，无法稳定估算时从未被父级定高反向裁剪的子项 `onSizeChange` 取实高并在值变化时回写。
7. 把单行盒高、段落盒高和基线间距分别写入规格与验收，有空态占位或派生定高时也记下相应高度。上机等布局完成后对照同单位的数值，Stage 模型从 API 12 起可用 `TextController.getLayoutManager()` 读取同段相邻两行的 `getLineMetrics(...).baseline` 差值，当轮不能重编时把这些预期值留到下轮复测。

来源支持：3 张卡 · 2 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1，Compose BOM 2026.05.00（ui-text / foundation 1.11.1，Material3 1.4.0），比对 ui-text 1.0.0、1.2.0、1.5.4、1.6.0、1.13.1，foundation 1.0.0、1.13.1，Material3 1.0.0、1.5.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔何时使用 / 适用情境 / 做法第 1 步〕Compose Material3 Text 将已指定的 lineHeight 参数合并到 style，再交给 BasicText，省略 lineHeight 参数时沿用 style 的值，未传 style 时使用 LocalTextStyle.current。
- 〔标题 / 适用情境 / 例外与边界 / 做法第 1 步〕Android Compose ui-text 在 1.5.4 中未另设 includeFontPadding 时取 true，1.6.0、1.11.1、1.13.1 中未另设时取 false，排版层在 includeFontPadding 为 true 且 lineHeightStyle 未设时走旧的 LineHeightSpan 路径，在 includeFontPadding 为 false 且 lineHeightStyle 未设时取含 Trim.Both 的 LineHeightStyle.Default，1.11.1 和 1.13.1 的默认模式为 Fixed。
- 〔标题 / 原因 / 做法第 1、2 步〕在 Android Compose 无字体 padding 且行高模式为 Fixed、裁剪为 Trim.Both 的段落中，LineHeightStyleSpan 以当前行的实际字符范围判断首尾，对同时为首尾的非空单行保留原字体度量，因此仅设置 maxLines 无法确定两端的裁剪结果。自然换行且各行字体度量相同、无额外占位时，首行保留原 ascent，尾行保留原 descent，邻行基线间距使用解析成像素的排版行高。
- 〔原因 / 做法第 1、2、4 步〕设备上，同一组迁移文本按样式设置 ArkUI Text.lineHeight 时，单行盒分别为 24vp、28vp，而采用对应 Compose 样式的安卓单行盒实测约 19.8dp、19dp。
- 〔做法第 2、6 步〕设备上，同一字体文件的字号乘 hhea 垂直度量与 unitsPerEm 的比值可近似非空单行自然盒高，Karla 16sp 与 Montserrat 20sp 的安卓样本约为 18.7dp 与 24.4dp。
- 〔做法第 2、3 步〕Text 的 fontSize(value: number | string | Resource): TextAttribute 和 lineHeight(value: number | string | Resource): TextAttribute 对纯数字按 fp 解释，自适应字号生效时 fontSize 的设置不生效，从 @kit.ArkUI 导入的 LengthMetrics 自 API 12 起提供静态方法 fp(value: number): LengthMetrics 和 vp(value: number): LengthMetrics，长度对象分别以 fp 和 vp 计。
- 〔做法第 3、4 步〕ArkUI Stage 的 Text 自 API 12 起有 lineSpacing(value: LengthMetrics): TextAttribute，自 API 20 起有 lineSpacing(value: LengthMetrics, options?: LineSpacingOptions): TextAttribute，非正间距按 0 处理。API 20 重载的 options.onlyBetweenLines?: boolean 省略或传 false 时额外间距也施加在首行上方和尾行下方，传 true 时只施加在相邻行之间。
- 〔做法第 3、4 步〕ArkUI Text 自 API 22 起的有效 lineHeightMultiple 会覆盖 lineHeight 和 lineSpacing，minLineHeight 与 maxLineHeight 分别对行高施加下限和上限。
- 〔原因 / 做法第 3、4 步〕设备上，对采用行间生效选项的同字体多行样本，16 号字配约 9.3vp 行间距时测得相邻行约 25.4vp，配 12vp 时测得约 28.1vp 且五行盒约 131.1vp，16 号字的另一字体样本也呈现字号加设置间距的关系。
- 〔做法第 4、7 步〕设备上，使用 ArkUI Text.lineHeight 28vp 的五行段落盒为 140vp，采用相同行距的源端五行盒实测约 131.4dp，基线间距对应时总盒高仍可不同。
- 〔例外与边界 / 做法第 5 步〕设备上，布局中的空字符串 ArkUI Text 在未指定固定行高时实测高度为 0。
- 〔做法第 5 步〕ArkUI 的 constraintSize(value: ConstraintSizeOptions): T 自 API 7 起可用，其 minHeight 数字按 vp 计，在父容器允许且无其他冲突尺寸约束时，原本低于下限的内容至少占该下限。
- 〔适用情境 / 做法第 6 步〕Android Compose LazyRow 在常规非空测量中，用参与测量的项的最大交叉轴高度作为高度输入，并应用父约束及列表内容内边距。
- 〔原因 / 做法第 6 步〕设备上，文本已回到自然单行高度而横向 List 的交叉轴显式尺寸仍计入样式行高时，列表比其实际子项高约 4.6vp。
- 〔做法第 6、7 步〕ArkUI Stage 自 API 12 起的 onSizeChange(event: SizeChangeCallback): T 在实际布局尺寸变化时同步触发，SizeChangeCallback 为 (oldValue: SizeOptions, newValue: SizeOptions) => void，回调内直接改 UI 状态可能被纳入动画闭包。
- 〔做法第 5、6、7 步〕ArkUI Stage 自 API 12 起的 UIContext 在初始化完成后可调用 px2vp(value: number): number 按当前窗口像素密度把 px 换为 vp，fp2px(value: number): number 把 fp 换为 px 时还计入系统字体缩放比例。
- 〔做法第 3、7 步〕ArkUI Stage 自 API 12 起，使用 Text(content, { controller }) 绑定的 TextController 可调用 getLayoutManager(): LayoutManager，未绑定或卸载后返回 undefined。布局完成后，LayoutManager.getLineMetrics(lineNumber: number): LineMetrics 按从 0 开始的有效行号返回行度量，其中 baseline 是相对于所在段落顶部的物理像素 Y 坐标。
