# 源行列交叉轴由兄弟定尺或需贴边和对齐时，先量内容再放置跟随项

ID：`lesson-acb65c7b7f33b264dd9f` · 版本：7

[本主题](index.md)

## 何时使用

源纵向 LinearLayout 未设 gravity 和子项 layout_gravity，或 Compose 行列依赖交叉轴默认值。目标宽列里的窄项因未设 alignItems 居中。另见源 ConstraintLayout 窄项仅锚 start，或源行内有按兄弟高度填满、alignBy，而目标改成固定高、无界百分比或整行居中。 源网格按跨度分配列宽、参考运行态同排不同宽的卡片等高，目标却拿内部预览的原生比例或跨度比做整个外框的 aspectRatio，出现宽卡比同排窄卡高或矮。 若纵向 wrap_content 的弹层用 match_parent 滑条的偏好宽反推父宽，也从交叉轴测量分支处理。

## 适用情境

用于线性容器的交叉轴，覆盖整组起始边、单项贴边、内容决定行高和基线组。在纵向 Scroll 的行中仍按行内容确定实际高度。 也用于列宽按视口变化且每项还有留边的等高网格卡片。

## 例外与边界

- 显式 gravity、layout_gravity、单项覆盖、其他有效锚或真实约束链按有效源规则处理。目标已有等效对齐或没有额外可供对齐的宽度时沿用。
- 多行或要求精确基线的场景保留真实对齐线。居中近似限于双端测得位置一致的单行文本与控件。
- 网格源外框本来按各项独立比例显示，或有单独的行高规则时，按各自源契约。父尺寸上限或大小约束会压过比例时，在实际可用区建立公共高度。

## 原因

源默认起始边与 ArkUI 行列默认居中有差异，外部 Stack 的对齐只放置整列。交叉轴高度若由兄弟内容决定，滚动轴百分比、权重或估算常量会脱离内容。基线组的对齐线也须由实际控件给出。 网格外框用分列后扣除留边的宽度除以比例求高，内部内容的固有比例和未扣留边的跨度比都可能算出另一个高度。

## 做法

1. 先区分宽列贴边、同行随内容等高和同一网格行按跨度等高。源网格外框本来等高且目标给宽窄项各设内部预览比例时，按第 6 步建立共享行高。 源没有覆写且窄子项应贴起始边时，纵向 LinearLayout、Compose Column 或同组均从起始边排列且窄标题为 wrap_content 并只以 start_toStartOf 锚定 parent 的 ConstraintLayout 子项，迁入后在实际 Column 设 alignItems(HorizontalAlign.Start)。Compose Row 默认用 alignItems(VerticalAlign.Top)。源行只在有效规则为顶对齐时用 Top。源整组明确水平居中时用 HorizontalAlign.Center。
2. 只有一个直接子项需要逻辑起始边时，用 alignSelf(ItemAlign.Start) 保留兄弟各自对齐。源 start 要随语言镜像就用逻辑边，源物理边仍按原物理边。外层 Stack.alignContent 保留它负责的整列位置。
3. 源 Compose Row 用 IntrinsicSize.Min 包住 fillMaxHeight 时，用兄弟在同一约束下的实际固有高给目标行建立确定高度，再让填充项 height('100%')。保留顶部偏移、内距与顶对齐，字号或内容会改高时动态度量。
4. 源横向 LinearLayout 按内容定高且同行有 match_parent 时，由非跟随内容定行高，匹配项在 Row 直接子位可用 alignSelf(ItemAlign.Stretch)，滞后取值时仍可用 Stage API 12 起的 onSizeChange((_old: SizeOptions, size: SizeOptions) => …) 在独立内容项取 size.height，并给跟随项 height。纵向 LinearLayout 按内容定宽的有界弹层同理，由定宽内容与有效内外距建立弹层宽，再把扣边距后的实际内宽定给 match_parent 子项。两轴均在有独立定尺依据时使用，GONE 继续不占位，复测时保留跟随项有效 margin、最小尺寸及真正的资源限定。动画中延后发布测量状态，避免跟随项的尺寸回流成父尺。
5. 源 alignBy 有自定义控件而 ArkUI Flex Baseline 取不到等效线时，已测得相符的单行组合用 Row.alignItems(VerticalAlign.Center)，保留余宽项 layoutWeight(1)。要求精确时按真实基线算偏移。
6. 源网格同排外框等高时，从网格视口的 onAreaChange 取 newValue.width 的实得 vp 数值，再按各项跨度求外框宽。等宽列时，先从视口宽扣网格左右留边和全部列缝，再除以列数得到单列宽。各项实宽是其跨度列宽加内部列缝、扣自身两侧留边。按源参照卡外框宽与比例求共同高度，直接给各项相同的高度，或在保留宽度与 aspectRatio 的结构中逐项传「该项实宽 ÷ 共同高度」。
7. 网格可用宽和拟用外框宽均为正后才求高度与比例，视口和列数变化时重算。外框直接设共享高度时清理会重算高度的旧 aspectRatio，内层按源已有缩放规则使用原生比例。

## 可选检查

- 量本次改变的起始边、顶部、同一行两张卡的高度或基线。源用逻辑边且支持 RTL 时按对应布局方向核边距。
- 用两个实际视口宽代入网格留边、列缝和各跨度外宽，核同排卡片底边齐平及预览内容未被拉伸。

来源支持：9 张卡 · 已知 5 次迁移（部分未记录） · 已知 5 个应用（部分未记录）

## 来源（按需复核）

- [case-440adef4b89e0a02222a](../../../store/cases/case-440adef4b89e0a02222a/3fa8baee493925a437bf1d1f51fdb8fc64cd697a04c2bd7c2dbecb5fc0ff501a.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`3fa8baee493925a437bf1d1f51fdb8fc64cd697a04c2bd7c2dbecb5fc0ff501a`
- [case-44f3871b9d3b24156be9](../../../store/cases/case-44f3871b9d3b24156be9/4d19d9db0c28175b1651695945a072334e8ecb5a442d0202998ed9c7519824f5.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:5
  卡片版本：`4d19d9db0c28175b1651695945a072334e8ecb5a442d0202998ed9c7519824f5`
- [case-5916095777c21ec74389](../../../store/cases/case-5916095777c21ec74389/70e9253633bc4dd9bf5141a3152c9235dc38fad10033b18499d7c30acdf14804.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`70e9253633bc4dd9bf5141a3152c9235dc38fad10033b18499d7c30acdf14804`
- [case-6405389151d06d90f7cc](../../../store/cases/case-6405389151d06d90f7cc/dda7c3254bb172c40bdb5c14da83b24e0a3b970fbf121e1be1fa054f0ee1e12e.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`dda7c3254bb172c40bdb5c14da83b24e0a3b970fbf121e1be1fa054f0ee1e12e`
- [case-766f31f27e3feb426eb4](../../../store/cases/case-766f31f27e3feb426eb4/063edaee6e569759de04205fb992c40c13efa6f80b313fae8049fe972318d4c4.json) · 结论：diagnosis, recommendation:5
  卡片版本：`063edaee6e569759de04205fb992c40c13efa6f80b313fae8049fe972318d4c4`
- [case-83dafcc0eaba740bd9c0](../../../store/cases/case-83dafcc0eaba740bd9c0/63799a14d87533825a0449dd85653c66535fbb31296be482c5feada55b5522a6.json) · 结论：diagnosis, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`63799a14d87533825a0449dd85653c66535fbb31296be482c5feada55b5522a6`
- [case-8d392b60148b17aed079](../../../store/cases/case-8d392b60148b17aed079/0376c98ddeb7f7e563f7c985efdf8c4cbbe927da6b12874e0c04129e320fa3cf.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`0376c98ddeb7f7e563f7c985efdf8c4cbbe927da6b12874e0c04129e320fa3cf`
- [case-d54a9506e30031090325](../../../store/cases/case-d54a9506e30031090325/86a488ddb6c31e5655996133c63edcc32569e729e74e510755e2f806ac20fae1.json) · 结论：diagnosis, recommendation:1
  卡片版本：`86a488ddb6c31e5655996133c63edcc32569e729e74e510755e2f806ac20fae1`
- [case-eac486f2e51124dda2cb](../../../store/cases/case-eac486f2e51124dda2cb/0a1a8283f781cffed930c039434e8c25cb0d57f2664856dcb44110812e1fb18c.json) · 结论：diagnosis, recommendation:3
  卡片版本：`0a1a8283f781cffed930c039434e8c25cb0d57f2664856dcb44110812e1fb18c`
