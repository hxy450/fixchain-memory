# 源 fromHtml 或资源只产出图形指示符时按字形几何绘制，有区间样式时按正文迁移

ID：`lesson-a24b9dcfaf41ced4dae0` · 版本：6

[本主题](index.md)

## 何时使用

源 Spannable.setSpan、Compose AnnotatedString/LinkAnnotation、带样式资源的 setMessage(resId)/android:text，或 HtmlCompat.fromHtml 后交给对话框和文本。目标显示原始字符串、标签原文，区间漏字符，或链接只有颜色、被搬到正文外时使用。源构造可折叠文本的 URL 区间，目标正文只有纯 Text 或整块卡片点击时也使用。 循环新建 TextView 只放一个无链接的符号实体或字面量，作为分页点等同形图形，而目标只复制字符和大字号时也适用。 源 fromHtml(...).toString() 用于预览或解析纯文本，目标只剥标签、保留实体原文或笼统去空白时也适用。

## 适用情境

用于展示描述、说明及可在阅读态点击的混合文本。范围和动作来自源构造器，可以自动识别地址，也可以为指定文字添加 URL 或自定义动作。Android 字符区间用最终合成文本的 UTF-16 索引，按源判断颜色和动作。带样式资源和需要解析的 HTML 都可进入正文。编辑态另由保留样式的编辑器承载。 单符号仅作绘图时以实际图形盒与槽位为契约。

## 例外与边界

- 源只把字符串当纯文本，或只加无点击语义的样式时，按原有范围与能力显示。已有相同范围、样式及动作的实现沿用。

## 原因

AnnotatedString 的文本和区间标注独立。把它降为原字符串会保留文字却丢掉链接范围、外观和点击。Spannable 的终点排除在外，索引以实际传入字符串为基准，按字段名称重新猜边界会掉掉边界字符的样式。文本资源本身不会替 ArkUI Text 解析标记，丢失链接区间后正文显示即使接近，行内操作也会失效。 同一字符和字号在目标字体会产生不同的步进、墨迹大小或基线，导致图形队列错位。

## 做法

1. 先追显示点的实际输入与用途。fromHtml 或字符串只产出一个符号且重复创建同形槽位作页次、状态等图形时，候选 Text 若仅复用字符和字号，按第 6 步处理；原始字符有朗读、阅读、选择或链接语义时按文本及后续区间做法保留。 追到给 Text 的实际输入与加工函数，记录匹配规则、各区间、源的配色和点击目的。看到 StyledString 工具迁入而 Text 仍读原字符串时，将处理后的输出绑定到显示点。对 setSpan(start, end, flags) 在最终字符串按 UTF-16 的 [start, end) 从原文切取实际区间，包含范围内的单位和标点，范围外前后片段保留基样式。带样式的资源按 getText 路径还原编译区间。源显式 fromHtml 时按该调用解析文本和实体，保留换行、嵌套样式、格式参数与 href。HtmlCompat 传 flags 只在源运行于 Android API 24 及以上生效。更低版本按旧解析模式处理。
2. API 12 起用 Text('', { controller }) 及 TextController.setStyledString 更新有区间样式的文本，并保留源空值、折叠、展开与换行逻辑。API 12–14 在 Text 绑定 controller 且布局可用后设置，API 15 起可在绑定前设置并由 controller 缓存。样式或链接区间可切成不重叠片段时，也可在 Text 下顺序写 Span，按片段设置 fontColor、下划线和点击回调。多个样式范围叠加时按所有端点切段，或在上述 StyledString 上设置原区间和样式。
3. API 14 起，源为有效链接且系统打开路径符合其语义时，在对应范围用 StyledStringKey.URL 和 UrlStyle，源有自定义外观时用同范围 TextStyle 覆盖相应样式。源用自定义动作或系统打开行为不匹配时，用 API 12 起的 GestureStyle.onClick 接等价动作，也可用 Text 下独立的带样式 Span 和点击回调接源 URL 或自定义动作。API 12 起以 UIAbilityContext.openLink 承接标准 URL 时，按源允许的打开通道设置选项，并处理拉起失败。
4. 静态对话框正文使用同一段落控件渲染 b、i、u、small 等有效样式及 br 换行。只有源 LinkMovementMethod 或等效的机制允许点击时才把原 href 动作绑定在对应链接区间，其余按源样式显示。
5. 共享工具暂不能交付时，在获准的页面范围实现等价的分段处理，或在渲染入口登记待接的链接区间、样式和点击动作及已知差异，接通后闭合。
6. 逐配置记录源符号的实际字形盒、横向步进及点心相对源槽位的位置、槽位的居中与裁切。目标 Text 复现这些量时沿用，否则在源槽位按对应的图形轮廓重画，圆点用同直径的 Circle，非圆符号用同轮廓的路径，按源步进、纵向锚点和裁切布置并绑定高亮与普通态色。只有源字体度量或同配置截图能确定这些量，缺测时登记具体未定量。
7. 源明确取 fromHtml 的纯文本结果时，解析同一标记模式和实体再取文本，保留源折叠普通空格与换行的规则、br、块分隔和已生成的字符。调用点另用 Java trim 时，最后只按其 UTF-16 值 ≤U+0020 处理两端。

## 可选检查

- 用普通文本与多个链接混排，分别核片段点击、地址或自定义动作、浅色及深色可见性，以及折叠与展开后的链接范围。
- 用含前缀、动态值和单位的完整例子标出起止偏移，核起点字符着色、end 前一字符着色、end 处使用下一段样式。
- 对照同一条消息的样式资源与 HTML 两种入口，分别点正文内链接和旁边纯文本，并核版本等格式参数实际填入。
- 用折叠描述卡点正文的链接和旁边非链接片段，确认只触发各自应有的动作。
- 对本次各态符号核圆心间距、图形边界、槽内偏移及裁掉的边缘。

来源支持：6 张卡 · 已知 5 次迁移（部分未记录） · 已知 4 个应用（部分未记录）

## 来源（按需复核）

- [case-5a84af0e2f5c593b9f0c](../../../store/cases/case-5a84af0e2f5c593b9f0c/f6280a7d291a210e421e337c3b743766eb669f330a17e01f30c13dc5b5d87f0c.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:5, recommendation:6
  卡片版本：`f6280a7d291a210e421e337c3b743766eb669f330a17e01f30c13dc5b5d87f0c`
- [case-5aab44999cc4e2080cd6](../../../store/cases/case-5aab44999cc4e2080cd6/e1c3d00921bbbf42c2728fcb8423eff1171c85c6c4834750185c640ebc7244c2.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`e1c3d00921bbbf42c2728fcb8423eff1171c85c6c4834750185c640ebc7244c2`
- [case-701f2e2280bcc31423bd](../../../store/cases/case-701f2e2280bcc31423bd/f3ba6e8fd8e3b02acb710d8e9c4e889fa2e3cfd632ab2397ed300b3104f1c6c7.json) · 结论：diagnosis, recommendation:3
  卡片版本：`f3ba6e8fd8e3b02acb710d8e9c4e889fa2e3cfd632ab2397ed300b3104f1c6c7`
- [case-7456fcf259be55a8834b](../../../store/cases/case-7456fcf259be55a8834b/0fcbb858330dc0692a5ef76947e2ee1aae9990c5195f78148938c87b3ce94fe8.json) · 结论：diagnosis, recommendation:2
  卡片版本：`0fcbb858330dc0692a5ef76947e2ee1aae9990c5195f78148938c87b3ce94fe8`
- [case-8128c57ee5fb2e4f49d1](../../../store/cases/case-8128c57ee5fb2e4f49d1/d0184e877064d037eceb8bc968cb0949b5d0bffb239f02ec1d1a93bf7a391713.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`d0184e877064d037eceb8bc968cb0949b5d0bffb239f02ec1d1a93bf7a391713`
- [case-e9189514e875ef00f96f](../../../store/cases/case-e9189514e875ef00f96f/70962a835201462f5cdf9dc9d03b341d51dc0e830922cf32d7761f935762ea1b.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`70962a835201462f5cdf9dc9d03b341d51dc0e830922cf32d7761f935762ea1b`
