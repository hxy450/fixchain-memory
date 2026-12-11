# 源子项各锚父边或比例受双轴约束时，按实际父域定位并保留独立叠放

ID：`lesson-5d7a9976b5cdca249d66` · 版本：6

[本主题](index.md)

## 何时使用

源 ConstraintLayout 把一个孩子相对父域居中，兄弟单向依附。另有几个孩子各自锚父底或双轴 0dp 比例项依附边的情形。目标准备把它们当居中链或搬进顺序 Column/Row 后沿用原底边距，或比例项只按满宽推高度。 源端到父末端有 marginEnd，目标却用 position 的百分比 x 表达固定末端间距。 源播放器按按钮中心对齐且标签通过 layout_below 另行下挂，目标把标签和按钮一起居中，或源 packed 标题加紧邻操作，但目标把标题当权重项时也适用。 同一 RelativeLayout 中两个子项分别 layout_alignParentStart、layout_alignParentEnd 且都保留边距，目标用 Row + Blank 挤开原可相交的文本时也适用。

## 适用情境

适用于 API 9 起的 RelativeContainer 等有界布局。源居中项有确定尺寸或按内容测量且对边等距、偏置 0.5。RelativeLayout 的 layout_centerInParent 加 layout_below 一类单向依附同样适用。比例分支适用于两轴都由可用区约束且只要求按固定宽高比尽量放大时。 覆盖有界父容器中首尾各自贴边、使用 wrap_content 的独立项，包含逻辑方向镜像。

## 例外与边界

- 源同轴有相互回指的兄弟边时，按真实约束链的样式、权重与偏置处理。轴上采用 0dp 拉伸、不等边距、附加 min/max 或非 0.5 偏置时，保留源的尺寸规则和有效偏置。
- 源 RelativeLayout 居中轴已有别的生效边、父另设整体 gravity 或父域由子项反算时，按该布局的实际测量。目标已给出同一内容区坐标、边间距和方向行为时沿用。

## 原因

单向依附和独立父锚分别以各自的边为基准，流式堆叠会把后续兄弟的占位加到原底距。双轴受限的比例项若只按一轴填满，会超出另一轴的锚定区或丢掉比例。 两个独立贴边项能占用彼此覆盖的区域，流式 Row 会把一项的实际占位计入另一项的布局。

## 做法

1. 先列出轴、父内容区与每项实际锚点。源中心项加单向依附写成独立锚，多个 bottom_toBottomOf=parent 写成各自贴同一父底，双轴 0dp 加比例先算四边之间的可用区。看到整组居中、流式复用原底距或只用满宽驱动比例时，回到对应锚点。 源逻辑 end 锚父 end 时按父内容边到子末端的固定距还原。 按钮中心和标签边分别列为锚点，标题与紧邻操作成组时把组外余量留在该组与末端独立项之间。 同一父盒内独立 layout_alignParentStart 与 layout_alignParentEnd 也各列为父锚，保留每项的有效宽度和源层序。
2. 让 RelativeContainer 占据同一有界矩形。居中项保留源尺寸，用 middle: { anchor: '__container__', align: HorizontalAlign.Center } 或 center: { anchor: '__container__', align: VerticalAlign.Center }，只给实际居中的轴写规则。其它兄弟若有自己的父中心，单独设该轴规则。
3. 被依附的直接子项给唯一 .id()。用 alignRules 按对应边接兄弟，挂在下方用 top 对其 VerticalAlign.Bottom，挂在上方用 bottom 对其 VerticalAlign.Top。物理右侧用 left 对 HorizontalAlign.End，物理左侧用 right 对 HorizontalAlign.Start。源边到边的间距用对应的 margin.top、margin.bottom、margin.left 或 margin.right，dp 按同值 vp。 按钮尺寸不等但源按钮同中心时，在有界 RelativeContainer 给各按钮保留源尺寸和同一 center 规则，标签以 top 对指定按钮底边、middle 对该按钮横向中心；外盒为下挂标签预留可见范围，保留各兄弟的逻辑 margin。
4. 水平依附跟随 RTL 镜像时，API 12 起的 Stage 页面用 LocalizedAlignRuleOptions。依附项在逻辑结束侧时用 start 对 HorizontalAlign.End，在逻辑起始侧时用 end 对 HorizontalAlign.Start，并用对应 start 或 end 的 LengthMetrics.vp(gap) 写外边距，LengthMetrics 从 @kit.ArkUI 导入。
5. 各自贴父底时，用 RelativeContainer 为每个直接子项写 bottom: { anchor: '__container__', align: VerticalAlign.Bottom } 与原 bottom margin，或 API 12 起在有界 Stack 内用 position({ bottom: gap }) 并保持源横向位置。继续用有界流式布局且后序占位能准确算出时，从该项原底距减去所有后续项与间隙的实际占位，包括源 invisible 对应的 Visibility.Hidden。余距为负或无法精确保持时使用独立父锚。
6. 对于双轴可用宽 W、高 H 已扣掉源边距、宽高比 r 为正且无额外尺寸约束的子项，以 height = min(H, W / r)、width = r × height 确定可见盒。已知 H 为限制且其比例宽能放下时，可在直接承载可用区的限高容器内给比例项 height('100%').aspectRatio(r)。宽度限制分支用可放下的 width 驱动。源锚间留白由确定可用区的容器承担，有界流式的剩余高度用对应的 layoutWeight 容器承载。
7. 末端项位于有界普通 Row 且源只要求首尾分布时，以 Row 的 end 内距承载原 marginEnd，在前部内容和末端项之间放 Blank()。位置需独立于兄弟时用 RelativeContainer 在 API 12 起给直接子项按逻辑 end 对父 end 加同边 LengthMetrics.vp(gap) margin。源固定物理右边时用 right 取物理边和外距。 源起始偏置的 packed 标题与相邻操作、小标题按 wrap 测量，且末端项独立时，可用有界 Row 保留组内间距，让标题在不足时 flexShrink(1)，用组与末端之间的 Blank() 承担余量。紧邻操作 GONE 时省去它和对应留白。 如果两项本来分别独立锚父起边与末边，分别用 API 12 起的 LocalizedAlignRuleOptions 在 RelativeContainer 绑 start/end 和各自边距。也可在同尺寸 Stack 上用 position({ start: LengthMetrics.vp(gap) }) 和 position({ end: LengthMetrics.vp(gap) }) 分别锚定，固定物理边用 left/right；保留源各项固有宽与绘制次序，扣除两端距后的父宽小于两项实得宽之和时仍按源重叠和裁剪。

## 可选检查

- 测中心与父域轴的 50% 及边到边间隔。贴底项量实际父底距。比例项量宽高比和是否落在扣过留白的可用区内。
- 用较长的译文及 RTL 核两端实测尺寸、相交部分的绘制顺序和裁剪。

来源支持：7 张卡 · 5 次迁移 · 5 个应用

## 来源（按需复核）

- [case-06c7df8f8d85e13580ac](../../../store/cases/case-06c7df8f8d85e13580ac/ca52540bea37bccd8d5ad10a7f6923c33ff17356042c3c86ff15c469f7a1ac44.json) · 结论：diagnosis, recommendation:1
  卡片版本：`ca52540bea37bccd8d5ad10a7f6923c33ff17356042c3c86ff15c469f7a1ac44`
- [case-50467dd451cd7c5be566](../../../store/cases/case-50467dd451cd7c5be566/5252de23fda80022e42e0854a0d037a0dc80da44f0e76686e72fd88823b11917.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`5252de23fda80022e42e0854a0d037a0dc80da44f0e76686e72fd88823b11917`
- [case-5b7b00a1deb25ed0b8d3](../../../store/cases/case-5b7b00a1deb25ed0b8d3/919bf87f71df8c5347bde16fb06fa3396a51d284ab648ce5d123265dfbf05b5e.json) · 结论：diagnosis
  卡片版本：`919bf87f71df8c5347bde16fb06fa3396a51d284ab648ce5d123265dfbf05b5e`
- [case-6448a485599bfc0740c6](../../../store/cases/case-6448a485599bfc0740c6/ee79f91fda0232a915c1fd976889b9b074c5a5ebef6177e7b7704b4c30211b79.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`ee79f91fda0232a915c1fd976889b9b074c5a5ebef6177e7b7704b4c30211b79`
- [case-cf6e5b0120e30d1395dd](../../../store/cases/case-cf6e5b0120e30d1395dd/b9d68df544a7243c08d693c40c5cc2e10739c6b1ade0979e0a38df5aaf8e78e4.json) · 结论：diagnosis, recommendation:3
  卡片版本：`b9d68df544a7243c08d693c40c5cc2e10739c6b1ade0979e0a38df5aaf8e78e4`
- [case-d53f19cb359b879b340c](../../../store/cases/case-d53f19cb359b879b340c/fdb06a9c57661465138e471a87aa9c64a2610ed9246cc863781e5acd92e42761.json) · 结论：diagnosis
  卡片版本：`fdb06a9c57661465138e471a87aa9c64a2610ed9246cc863781e5acd92e42761`
- [case-f103fbdcad4e6eeb7569](../../../store/cases/case-f103fbdcad4e6eeb7569/5d706aafc0da45514a48a3782137ff1793911c77a2acd5a116101a82ec0d0ba3.json) · 结论：diagnosis, recommendation:1
  卡片版本：`5d706aafc0da45514a48a3782137ff1793911c77a2acd5a116101a82ec0d0ba3`
