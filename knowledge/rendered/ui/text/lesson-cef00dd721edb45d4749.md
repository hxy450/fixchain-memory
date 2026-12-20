# 源端 sub、sup 同时设相对字号与 BaselineShift 时，目标每条 Span 渲染路径都同时设 fontSize 与 baselineOffset

## 何时使用

阅读器或富文本实现阶段，把解析出的上下标样式（HTML sub、sup，Compose SpanStyle 的 baselineShift）映射到 ArkUI Span 时

## 适用情境

源端 sub、sup 分支各自设相对字号（如 0.75.em）并设 BaselineShift.Subscript、BaselineShift.Superscript；目标解析层给样式片段标了下标、上标标记，页面有普通段落、块引用等多个 Span 渲染分支。

## 原因

字号和基线位移是两条独立的样式：只缩小字号时上下标仍和正文共用基线；样式标记在解析层保留了、渲染分支却没消费时，问题只在含上下标的正文里看得出来。

## 做法

1. 写一个共享的样式映射：下标设负的 baselineOffset、上标设正的（ArkUI Span 的 baselineOffset 正值上移、负值下移），字号照源端的相对比例；每条 Span 渲染分支（普通段落、块引用等）都调用它。
2. 位移量照源端定义换算：Compose BaselineShift(m) 把基线移动字体上升高度（ascent）的 m 倍，Superscript 为 0.5、Subscript 为 −0.5；目标的 baselineOffset 取 m 乘上升高度的绝对值，按 px 传（LengthMetrics.px；正值上移：Superscript 为正、Subscript 为负）；上升高度按 BaselineShift 生效时的字号算：源端在同一个 SpanStyle 里同时设相对字号和 BaselineShift 时，用缩小之前的外层文字字号；相对字号来自更早加入的另一层样式时，用缩小后的字号；来自更晚加入的另一层样式时，仍用缩小之前的字号，不凭感觉写比例。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1（android.graphics.Paint、android.text.TextPaint、TextLine、SpanSet、SpannableStringInternal、MeasuredParagraph）；未用平台资源；androidx.compose.ui:ui-text 1.11.2（compose BOM 2026.05.01 对应的版本），另比对 1.0.0（Google Maven 源码包；BaselineShift 另比对 1.3.0、1.4.0、1.5.0、1.6.0、1.7.0、1.8.0、1.9.0、1.9.5、1.10.0）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1 步〕Span 的 baselineOffset(value: LengthMetrics)（API 12 起，声明在 BaseSpan 上，Span 和 ImageSpan 都有）设基线偏移：正值把内容向上偏移，负值向下偏移，默认 0；设成百分比时按默认值显示；Span 与父组件 Text 都设 baselineOffset 时各自生效、互不干扰；ImageSpan 设了非 0 的 baselineOffset 时 verticalAlign 固定为 ImageSpanAlignment.BASELINE，设为 0 时要另设 verticalAlign 为 ImageSpanAlignment.BASELINE 基线对齐才生效；Text 自己的 baselineOffset 参数类型另是 number | ResourceStr
- 〔做法第 1、2 步〕LengthMetrics（API 12 起）从 @kit.ArkUI 导入（import { LengthMetrics, LengthUnit } from '@kit.ArkUI'）：构造 new LengthMetrics(value: number, unit?: LengthUnit)，unit 默认 VP；静态方法 LengthMetrics.px(value)、vp(value)、fp(value) 的取值范围为 (−∞, +∞)，percent(value) 为 [0, 1]，另有 lpx(value)、resource(value)；LengthUnit 取 PX = 0、VP = 1、FP = 2、PERCENT = 3、LPX = 4
- 〔做法第 1 步〕Span 的 fontSize(value: number | string | Resource)：number 按 fp，string 写数字字符串、可带单位（如 '10'、'10fp'），不支持百分比字符串，Resource 类型自 API 20 起；API 10 起 Span 继承父组件 Text 的 fontColor、fontSize、fontStyle、fontWeight、decoration、letterSpacing、textCase、fontFamily、textShadow，Span 没设 fontSize 时取 Text 的字号，Text 也没设时为 16fp（Wearable 设备 15fp）
- 〔原因〕Text 的 textVerticalAlign(textVerticalAlign: Optional<TextVerticalAlign>)（API 20 起）设文本段落在竖直方向的对齐，默认 TextVerticalAlign.BASELINE（对齐文本基线），另有 BOTTOM = 1、CENTER = 2、TOP = 3；同一段落同一字号且没设 lineHeight 时取哪个值排版都一样，不同字号混排或设了 lineHeight 时才有差别
- 〔做法第 1 步〕属性字符串（StyledString）的 TextStyle 有 superscript?: SuperscriptStyle（API 20 起，默认 SuperscriptStyle.NORMAL），SuperscriptStyle 取 NORMAL = 0、SUPERSCRIPT = 1（上标）、SUBSCRIPT = 2（下标）；上下角标只在段落的 textVerticalAlign 为 TextVerticalAlign.BASELINE 时生效，其他对齐方式下和普通文本一样；文档没写角标的位移量和字号
- 〔做法第 2 步〕Compose BaselineShift(multiplier: Float)：BaselineShift.Superscript 为 0.5f、BaselineShift.Subscript 为 −0.5f、BaselineShift.None 为 0f，ui-text 1.0.0 与 1.11.2 相同；BaselineShift.Unspecified（NaN）自 1.10.0 起才有（1.9.5 还没有）；源码注释写基线移动 multiplier ×（基线 − ascent）
- 〔做法第 2 步〕Compose 在安卓上把 SpanStyle.baselineShift 落成 BaselineShiftSpan，测量和绘制时都执行 textPaint.baselineShift += ceil(textPaint.ascent() × multiplier)（向上取整到整数 px）：ascent 为负，Superscript 得到负的位移（上移）、Subscript 得到正的位移（下移），大小约为 0.5 × |ascent|；同一个 SpanStyle 里 baselineShift 先于 fontSize 落成 span（sp 落成 AbsoluteSizeSpan、em 落成 RelativeSizeSpan），各 SpanStyle 按加入 AnnotatedString 的先后落成 span，ascent 取的是在这个 BaselineShiftSpan 之前加入的字号 span 生效后的字号：同一 SpanStyle 里同时设 0.75.em 与 BaselineShift 时取缩小之前的字号（外层文字字号）；字号来自更早加入的另一层 SpanStyle 时取缩小后的字号，来自更晚加入的另一层 SpanStyle 时仍取缩小之前的字号；TextStyle（全局）的字号直接设在 Paint 上；ui-text 1.0.0 与 1.11.2 相同
- 〔做法第 2 步〕安卓 Paint.ascent() 返回当前字体（typeface）和字号下基线以上的推荐距离，为负值，只按主字体算；TextPaint.baselineShift 是整数像素，TextLine 绘制文字时画在 y + baselineShift，正值下移、负值上移；同一段文字上的多个 MetricAffectingSpan 按加入顺序（SpanSet 用 getSpans 取，优先级相同时按插入顺序）依次调用 updateMeasureState、updateDrawState，后调用的看到前面已改过的 textSize
- 〔做法第 2 步〕@kit.ArkGraphics2D 的 drawing.Font 提供字号下的字体度量（import { drawing } from '@kit.ArkGraphics2D'）：new drawing.Font() 后 setSize(textSize: number)（单位 px），再 getMetrics(): FontMetrics（API 11 起）；FontMetrics.ascent 是文字最高处到基线的距离，单位物理像素，文档没写正负号（同表的 xHeight、capHeight 注明通常为负值）；Font 默认用哪个字体文档没写；ArkUI Span 的 fontSize 写 number 时按 fp，与 setSize 的 px 单位不同
