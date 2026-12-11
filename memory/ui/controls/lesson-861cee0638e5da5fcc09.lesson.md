# EditText 用 Material inset 或 Holo 状态底图时，分开绘制区、文字内距和输入高度

ID：`lesson-861cee0638e5da5fcc09` · 版本：4

[本主题](index.md)

## 何时使用

源 EditText 未覆写背景，生效的 editTextBackground 是 Material inset 包住状态九宫格或 Holo 状态图。目标输入线满宽贴底、用 inset 当文字内距、只画静态灰线，或多行框按字号猜行距。源裸下划线、background=@null 或透明 Spinner 被目标套默认底也命中。

## 适用情境

用于紧凑横排、普通页、偏好对话框和自定义内容内的输入或关闭态选择。以实际主题、状态、输入行数和外盒为准。

## 例外与边界

- 源显示实色、OutlinedBox、显式无底或另设背景、字号、内距或光标时，用其实际设置。现有样式、内距和状态等效时沿用。

## 原因

背景 inset 缩小内部 drawable 的绘制区，也叠加到它报告的内容内距。混成同一层会使线跑到框底、文字贴线。多行最小行数和有效 gravity 还决定框高及首行位置。

## 做法

1. 先按生效背景分流：Theme.Material 浅深默认 edit_text_material 的 inset 状态图走第 5、6 步。Theme.Holo 浅深默认 edit_text_holo_dark/light 的裸九宫格走第 2 步。源直接给独立线、无底或明确背景走第 3、4 步及其有效覆盖。
2. 将 Holo 状态九宫格铺在输入外盒。窗有焦且输入启用时，未聚焦用 `textfield_default_holo_*`、聚焦用 `textfield_activated_holo_*`。activated 标记但未聚焦走选择器相应项，禁用、无焦窗及 multiline 按实际分支。Dark 和 Light 普通线分别为 #4DFFFFFF、#4D000000，聚焦线均 #FF0099CC，保留端点。内层 TextInput 用透明背景、零圆角、关闭内置线，按图的内容导线和源布局重现 padding 与外高，按实际浅深资源设置光标，并用 onFocus/onBlur 切换外框。若源 wrap_content，用同一包裹约束容纳原底图的最小高与文字盒，已有明确实例尺寸或源实测覆盖时按其有效值。
3. 源裸底加下划线的 EditText 用 TextInput.backgroundColor(Color.Transparent)，单行下划线在 API 10 起用 showUnderline(true)，API 12 起可按焦点、普通和禁用态设 underlineColor。源有独立下划线绘制层时用相同边界表达。源明确无底且无单行下划线时用透明底，API 10 起保留默认关闭或用 showUnderline(false)。源有效起始 padding 为零时在 TextInput 显式写该边为 0，其余边按源。逻辑 start 需要镜像时 API 12 起用 LocalizedPadding 的 start: LengthMetrics.vp(0)，旧版根据实际方向给物理边。marginStart 单独保留在外盒。
4. 源 Spinner 的关闭态为透明常规字重时，Select 设置透明固定按钮底和 .font({ weight: FontWeight.Regular })，下拉选项自身仍按源码的行款。OutlinedBox 只给源实际的外框与标签区域着色，源浅深色各按有效主题绑定。
5. 手持框架 Material 默认且无布局内距覆写时，用透明 TextInput/TextArea 与原状态资源叠放，九宫格绘制区左右各缩 4vp、上 10vp、下 7vp，文字内距等于 inset 加该状态图内容导线。自绘 Divider 同样左右缩 4vp、离底 7vp，线宽、端头和 alpha 取匹配的九宫格。普通、禁用取 colorControlNormal 的实际状态色，按下或获焦取 colorControlActivated，两色随源浅深主题和覆写分资源，保留显式内距。
6. 源为 minLines 的多行框时，取实际字体与字号缩放下的基线差和首末字体留量，最小高为有效上下内距加最少行数的源文字块高。内容不足且源 gravity 为 center_vertical 时在内容盒竖直居中。API 12 起以正确单位按源基线差设 TextArea.lineHeight，按源有效 gravity 放置可编辑内容区。已有限高的内容区超过上限时继续在框内滚动。单行按实际一行度量和背景最小高取较大者及有效约束。

## 可选检查

- 同主题量输入外框、普通和聚焦的线端点与离底位置、首文字基线。多行分别输入少于与多于 minLines 的内容。

来源支持：5 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-0ce95f901f7e409784a3](../../../store/cases/case-0ce95f901f7e409784a3/4aa26550cce3a384a4aa9ffe3848cf1c7c967010523cbc09787d6c214d2c67df.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`4aa26550cce3a384a4aa9ffe3848cf1c7c967010523cbc09787d6c214d2c67df`
- [case-8539606efd3a93a5fcb0](../../../store/cases/case-8539606efd3a93a5fcb0/af76f1f76eaf0311c2a30b87184083e11cab66893b16fe505d8c8563aee2185a.json) · 结论：diagnosis, recommendation:3, recommendation:5
  卡片版本：`af76f1f76eaf0311c2a30b87184083e11cab66893b16fe505d8c8563aee2185a`
- [case-85baa9234cc4f4798784](../../../store/cases/case-85baa9234cc4f4798784/1243dc28f5a4e89619d55835bc7a7b43cb63a97563ee91bef4b9ea9ed506757a.json) · 结论：diagnosis, recommendation:6
  卡片版本：`1243dc28f5a4e89619d55835bc7a7b43cb63a97563ee91bef4b9ea9ed506757a`
- [case-9d195db79dc4cccc7d1a](../../../store/cases/case-9d195db79dc4cccc7d1a/3ef58b6e05f43ead616304c92324166e074aa81e33e4c6ecad7b4910b60126e9.json) · 结论：diagnosis, recommendation:2, recommendation:7
  卡片版本：`3ef58b6e05f43ead616304c92324166e074aa81e33e4c6ecad7b4910b60126e9`
- [case-c40332380c19d002090d](../../../store/cases/case-c40332380c19d002090d/20bb7342349e54c008f9c46196d69487091c394890d3a5be07f12a43862455f9.json) · 结论：diagnosis, recommendation:1, recommendation:5
  卡片版本：`20bb7342349e54c008f9c46196d69487091c394890d3a5be07f12a43862455f9`
