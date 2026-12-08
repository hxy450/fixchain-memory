<!-- lesson-7dcf2d92c689c96c190b · 由 lesson-08b9064f678f1635e647 那组卡重新归并 · 改写库里的 lesson-7dcf2d92c689c96c190b -->

# 源叠层按父边、角或同一锚点摆放时写 Stack 的子项位置，有不同锚点就分别定位，保留原叠放

## 何时使用

将 FrameLayout、CoordinatorLayout、RelativeLayout 的叠层或 Compose Box、自定义 Layout 的子项定位翻译为 ArkUI 时

## 适用情境

源子项由 layout_gravity、alignParent 边规则、BoxScope.align 或 placeRelative 放到父边、角、中心或特定区域。目标在 Stack 子项上写 .align()、漏掉定位，或把原来同坐标重叠的子项放进 Column 顺序排。

## 例外与边界

- 源 layout_below、layout_above、layout_toStartOf、layout_alignBottom 等锚在兄弟上时，按兄弟实际几何定位。只有目标的局部容器边与该锚边重合时才可直接贴该容器边。
- 源 RelativeLayout 自己设 gravity 并平移整组时，先排好组内关系，再按原父容器的 gravity 移动整组。
- 源端要求逻辑 start/end 时，按有效布局方向保留镜像。源端写物理 left/right 时，保留物理边。

## 原因

Stack 把未单独定位的子项交给父对齐规则，父级默认居中。通用 align 作用于当前组件绘制区内部。改用顺序流会把重叠层各算一份高度，丢掉源几何。

## 做法

1. 源 FrameLayout 无子项 gravity 或 RelativeLayout 无兄弟规则而各层共用起始角时，用同一个 Stack({ alignContent: Alignment.TopStart }) 并保留每层 margin，或以相同 position 叠放。源所有子项共用另一父边时，把 alignContent 写在该锚边所属 Stack 上。
2. 源 layout_gravity、alignParent 或 BoxScope.align 令同一 Stack 的直接子项分属不同边角时，Stage 的 API 20 起可用 .layoutGravity()，底边水平居中传 LocalizedAlignment.BOTTOM，底部末端传 LocalizedAlignment.BOTTOM_END。带明确的边距约束时按第 3 步定位，父对齐仍用于其他层。
3. 需要明确锚边距离，且父 Stack 有确定内容区并支持 API 12 时，在 .position() 中按实际边距给每轴传一条锚边。满宽贴底层写 .position({ left: 0, bottom: 原底距 })。逻辑边用 LocalizedEdges 的 start/end 和 LengthMetrics.vp，物理边用 Edges。定位已表达的边距无需再写同方向 margin。
4. API 7 起可用 .position({ x, y }) 按实得父、子尺寸计算到父内容区左上角的坐标。需要单层独立对齐而不适用边定位时，用与锚区域同尺寸的内层 Stack 表达该层对齐，保留并列层的绘制和点击关系。
5. 源自定义 Layout 把文本以 (可用高 − 文本高) / 2 放在一块已给定宽度的区域时，按源计算该区域的宽，给目标该区域等高 Column 写 .justifyContent(FlexAlign.Center).alignItems(HorizontalAlign.Start)，Text 需要填区域宽时给满宽。外层 Stack 仍按源放置该区域。
6. 源锚在别的子项上时，保留锚点 id 和相对边，可由 RelativeContainer 的 alignRules 表达。用局部 Stack 复刻时，把它的尺寸和原锚区域对应起来，再设置内部对齐。
7. 自己写脚本筛出直接 Stack 子项以 .align() 表示自身贴边或贴角的写法，只检查命中的父子层。源曾叠放且有固定高度时，对照目标子区块累计高度是否误把两层相加。

来源支持：6 张卡 · 4 次迁移 · 3 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1；Compose foundation-layout 1.0.0、1.11.1、1.13.1；Compose ui 1.0.0、1.11.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 做法第 1、3、6 步〕Android FrameLayout 子项未给 layout_gravity 时用 TOP | START，计算位置时使用其 margin。RelativeLayout 无兄弟约束也无父对齐规则时按父级起始边和顶部摆放。alignParentBottom 锚父底，alignBottom 锚指定兄弟的底边。
- 〔例外与边界〕RelativeLayout 设置容器 gravity 后，onMeasure 末尾以子项包围盒进行整组平移；ignoreGravity 指定的子项可排除在这一步之外。
- 〔标题 / 做法第 2、4、5 步〕Compose BoxScope 的 Modifier.align(alignment: Alignment) 由 Box 读取为单个子项位置。自定义 Layout 的 placeRelative(x, y) 使用父布局坐标，RTL 镜像横向位置，y 仍为同一个纵向偏移。
- 〔原因 / 做法第 1、4 步〕ArkUI 全局声明从 API 7 提供 Stack(options?: StackOptions): StackAttribute 和 StackAttribute.alignContent(value: Alignment): StackAttribute，未设置时为 Alignment.Center。alignContent 对该 Stack 的子项生效，TopStart 为顶部起始端，Bottom 为底部横向居中。
- 〔原因 / 做法第 2、7 步〕ArkUI 全局声明 CommonMethod.align(value: Alignment): T 从 API 7 设置当前绘制区内部的对齐，对用 Stack 包住的 Text 等子节点调用时，不改变该子节点在父 Stack 中的位置。API 20 增加 Alignment | LocalizedAlignment 重载，按组件支持情况使用。
- 〔做法第 2 步 / 例外与边界〕API 20 起 Stage 项目中，全局声明 CommonMethod.layoutGravity(alignment: LocalizedAlignment): T 专门设置直接 Stack 子项的放置，支持 TOP_START、TOP、TOP_END、START、CENTER、END、BOTTOM_START、BOTTOM、BOTTOM_END 及镜像。它由该子项覆写父 Stack 的对齐。
- 〔做法第 3、4 步 / 例外与边界〕CommonMethod.position(value: Position | Edges | LocalizedEdges): T 是 ArkUI 全局声明。API 7 的 Position 用 x/y 相对有确定尺寸的父内容区左上角定位。API 12 的 Edges 用 Dimension 表示物理边距，LocalizedEdges 用 LengthMetrics 表示 start/end 等逻辑边距。父级未定尺寸时，可能取首个具备固定宽高的祖先。
- 〔做法第 3 步〕API 12 的 Stage 项目从 @kit.ArkUI 导入 LengthMetrics，静态方法 vp(value: number): LengthMetrics 生成 vp 长度。LocalizedEdges 同时给垂直两边只取 top，同时给水平方向两边只取 start。
- 〔做法第 5 步〕ArkUI 全局声明 ColumnAttribute.justifyContent(value: FlexAlign): ColumnAttribute 自 API 8 沿垂直轴排列子项，已知高度且内容较矮时 Center 垂直居中。全局声明 ColumnAttribute.alignItems(value: HorizontalAlign): ColumnAttribute 自 API 7 单独控制水平跨轴。
- 〔做法第 6 步 / 例外与边界〕子项位于 RelativeContainer 时，CommonMethod.alignRules(value: AlignRuleOption): T 自 API 9 以父或兄弟 id 为锚配置 left/right/top/bottom 等边。API 12 的 alignRules(alignRule: LocalizedAlignRuleOptions): T 支持逻辑 start/end。子项设置 alignRules 时其 position 不生效。
- 〔适用情境 / 原因 / 做法第 1、2、3、7 步〕卡载 Stack 未为子项写自身定位时，子项的 .align(Alignment.Bottom) 或 .align(Alignment.BottomEnd) 仍把该层交给父 Stack 的对齐。在默认 Center 的叠层里，非满幅浮动层可因此出现在中部。
