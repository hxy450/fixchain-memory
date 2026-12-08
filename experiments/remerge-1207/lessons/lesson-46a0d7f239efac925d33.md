<!-- lesson-46a0d7f239efac925d33 · 由 lesson-08b9064f678f1635e647 那组卡重新归并 · 改写库里的 lesson-46a0d7f239efac925d33 -->

# 源滚动区从顶部排且短内容仍贴顶时给 Scroll 设顶对齐，固定兄弟留在外，满高居中空态留在剩余区

## 何时使用

迁移页面竖向滚动区、可变长度列表或空态，决定哪些节点随滚动、内容不足一屏时如何摆放时

## 适用情境

源 ScrollView、NestedScrollView、IonContent 或非反向 Compose LazyColumn 从顶部排，目标用有确定视口的 Scroll 包内容列，短列未设顶部对齐。源还可能有滚动容器之前的固定标题栏、用户栏或横幅，或由 weight 分配定高列表区并在其上叠放满高居中空态。另一种空态只包内容且在父布局顶端。

## 例外与边界

- 源空态是叠在剩余列表区内的 match_parent 且 gravity=center 时，按第 4 步在该区域内居中。
- 源空态 helper 把视图加到整页根并以 CENTER_IN_PARENT 居中时，保留实际挂点和整页中心。
- 源反向列表、显式底对齐或有自定义滚动偏移时，保留源排列和起始位置。

## 原因

固定兄弟放进滚动区会随内容滑动。Scroll 自身把默认对齐作用于唯一内容子项，内容变短后才出现居中偏移。空态的 gravity 管其容器内部，居中区域取决于实际父级和该父级给出的可用高度。

## 做法

1. 源端从顶部排，目标定高或占剩余高的竖向 Scroll 内是可能不足一屏的内容列时，在 Scroll 上写 .align(Alignment.Top)。源也要求短内容框贴水平起始边且这侧坐标与目标枚举一致时用 .align(Alignment.TopStart)，列中子项的横向对齐另在列上设置。源固定栏、横幅与滚动容器是兄弟时把它们留在 Scroll/List 外，用 layoutWeight 或明确的父区域定位让滚动区占余下的空间。
2. 已经用 Scroll 子 Column 的 .constraintSize({ minHeight: '100%' }) 保留了顶锚时，保留这一只限最小高度的修法，并在该 Column 上用 .justifyContent(FlexAlign.Start) 起排。该分支用于百分比基准确为视口且需要内容层至少满一屏的情境，长内容允许继续增长。
3. 源是从首项开始的普通纵向列表时可用 List 承载条目，保留源项距和首尾偏移。若继续用 Scroll 加 Column，使用第 1 步的显式对齐。
4. 源标题栏下的列表区域用 0dp 高加 layout_weight 分配剩余高时，在目标外层 Column 下让该区域以 layoutWeight(1) 取得确定高度。区域内叠放的满高居中空态交给区域内 Stack 或在该有界区域里用 Column 的 justifyContent(FlexAlign.Center) 条件呈现。源顶端的 wrap_content 空态按内容定高放在同一源锚点，保留内层文字对齐。
5. 规格写出实际开闭位置、固定元素、顶部间隔和随滚动的子树。借兄弟页骨架前和本页源结构对照，源固定栏在 Scroll 内时把它移回同级。短内容偏低时按第 1、2、4 步处理对应层级和对齐。

## 可选检查

- 用只有一项或不足一屏和超出一屏的两组数据检查首块起点与长内容可滚动性。空态按其实际挂点检查，不把视觉试调出来的间隔升为默认值。

来源支持：9 张卡 · 8 次迁移 · 8 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1；Compose foundation 1.0.0、1.11.1、1.13.1；Ionic iOS 内容流由卡片实测。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 原因 / 做法第 1 步〕ArkUI 全局声明 CommonMethod.align(value: Alignment): T 自 API 7 提供，API 20 声明增加 Alignment | LocalizedAlignment。Scroll 支持 Alignment，未另设时默认 Center，Top 使短内容贴顶并横向居中，TopStart 布局在顶部起始位置。Scroll 的通用 align 属性目前没有 LocalizedAlignment 镜像能力。
- 〔做法第 1、2 步〕纵向 Scroll 只承载一个内容子项。该子项的主轴内容尺寸大于实际视口才能滚动。目标内容区的高度超过屏幕剩余空间时，在有界的 Column 中可用 layoutWeight(value: number | string): T 为 Scroll 分配剩余高度。
- 〔做法第 2 步〕ArkUI 全局声明 CommonMethod.constraintSize(value: ConstraintSizeOptions): T 自 API 7 提供。只传 minHeight 时最大高度仍没有额外上限，ColumnAttribute.justifyContent(value: FlexAlign): ColumnAttribute 自 API 8 可把内容排到该子列的顶部。
- 〔做法第 3 步 / 例外与边界〕ArkUI 纵向 List 初始索引默认为 0，默认从顶部排各项。API 19 增加 ListAttribute.stackFromEnd(enabled: boolean): ListAttribute，默认 false，设 true 时从末尾布局且默认初始索引取最后一项。List 的 space 表示主轴项间距。
- 〔适用情境 / 做法第 3 步〕Compose LazyColumn 没有另传 verticalArrangement 时，reverseLayout=false 取 Arrangement.Top，reverseLayout=true 取 Arrangement.Bottom。源码显式传入排列或首尾内距时，其首块位置包含这些选择。
- 〔适用情境 / 做法第 4 步〕Android ScrollView 在应用没有另设 fillViewport 时默认 false。其内容高度依自身测量结果。RelativeLayout 按自己的规则摆放整个 ScrollView，子容器的 gravity 只确定其内部布局。
- 〔做法第 4 步 / 例外与边界〕在有确定主轴尺寸的 Row、Column 或 Flex 下，CommonMethod.layoutWeight(value: number | string): T 自 API 7 按正权重分配剩余空间且保留最小约束。在该定高区域的 Stack 里，未覆盖对齐的子项默认居中。
- 〔适用情境 / 原因 / 做法第 1 步〕定高纵向 Scroll 中较矮的单个 Column 未设外层 Scroll 对齐时会整体垂直居中，给未定高的 Column 自身设主轴 Start 时该列在视口中的位置不变。
- 〔做法第 2 步〕纵向 Scroll 的百分比基准为视口、子 Column 最小高度取 100% 的卡载布局中，顶部起排的卡片或弹窗内容以视口顶部为起点。
- 〔做法第 4 步 / 例外与边界〕内容包裹且在父布局顶部的空态，若迁入占满内容区且主轴居中的 Column，会在屏内比源挂点更靠下。其文字左右居中与整个空态纵向位置是两个约束。
