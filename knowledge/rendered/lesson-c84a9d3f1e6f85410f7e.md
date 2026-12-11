# 源空态或短滚动内容贴顶、或应在有界余区居中时，分别设置视口与内容对齐

## 何时使用

源普通短内容从滚动区顶部顺排，目标 Scroll 包 Column 却在短于视口时整体浮到中央时适用。源空态容器是 wrap_content 或按内容定高，目标照搬全高居中的空态 Builder。或源 ScrollView、NestedScrollView、RecyclerView 有固定同级栏、0dp 加 layout_weight 的滚动区，目标把它们一起包进根 Scroll，或让应贴顶的短内容浮在中间。helper 动态添加空态时按实际父链识别。

## 适用情境

用于 ArkUI 纵向滚动视口、固定栏、列表及其空态。区分父级定位、视口大小与内层 gravity。Compose LazyColumn 的实际排列决定短条目位置。

## 例外与边界

- 源为整页滚动时栏随内容滚动，空态属于列表项时随原层级滚动。短内容原本居中、贴底或决定视口高度时保留其方式，普通内容无需全视口最小高。
- 固定栏、短长内容、空态位置与热区等效时沿用。

## 原因

父级规则决定空态盒的位置，内层 gravity 只在它自己的盒内分配剩余空间。给包裹内容的空态套整页高度会把文字移低，固定栏进滚动子树会跟内容一起移走。 在有余高的 Scroll 内，直接子树的对齐和 Column 内部排列是两次定位，单改交叉轴对齐不能使内容贴顶。

## 做法

1. 普通短内容从源视口顶起排、目标用 Scroll 包 Column 却整体下移时，先用第 4 步对齐；若同一有界宿主确认由子 Column 独立占其最小视口高才等效，接第 5 步。 从实际 XML、Compose 或完整规格分清固定兄弟、视口和空态承载层。空态容器 wrap_content，父级没有居中或贴底规则，也没有整体移动内容的纵向重力，且只有内层 gravity=center 时走第 3 步贴顶。源真正给有界空态盒居中时走第 6 步。
2. 固定项放在滚动子树外，有界 Column 先按源尺寸和间距摆固定项，再给直接 Scroll、List 或两态共用外壳 `layoutWeight(1)`。源 RelativeLayout 的 `layout_below` 对应锚点实得下缘加相邻边距，Stack 中让固定横幅与有界 Scroll 分属兄弟层，滚动区从该下缘开始。
3. 按内容定高且父级将空态置顶时把空态盒留在父级实际顶部或源顶部锚点，保留源留白和盒内横向对齐。复用有界 Column 承载时用 `justifyContent(FlexAlign.Start)` 使内部短空态贴顶。有已确认的顶部偏移时按该偏移实现。
4. 源普通短滚动内容应贴顶时，在同一有界 Scroll 上给满宽或横向居中的子树 `.align(Alignment.Top)`，左上定位用 `.align(Alignment.TopStart)`。逻辑方向需要镜像时让子树满宽贴顶，再由子树定义逻辑起始边。
5. 源 ScrollView 或 NestedScrollView 启用 `fillViewport`、短内容需至少充满视口，或同一基线已确认最小高等效时，确认百分比以视口内高为基准后给直接子 Column 设 `.constraintSize({ minHeight: '100%' })`，基准不确定则用实得视口内高。长内容可继续超出。 需从视口顶部起排时让该 Column 同时使用 justifyContent(FlexAlign.Start)，百分比按该 Scroll 的内高计算，仅设下限，保留长内容可滚动。
6. 源列表与 match_parent 且 gravity=center 的空态在同一有界区切换时，有数据渲染列表，无数据在同区用有界 Stack 的 `Alignment.Center`。空态在 Scroll 内时，给第 5 步取得最小高的 Column 只放空态并用 `justifyContent(FlexAlign.Center)`。
7. helper 动态加入空态时按实挂父链确定根区或栏下余区并保留原内外距。RelativeLayout 的 CENTER_IN_PARENT 对应同范围根 Stack 居中，只占 AppBar 下内容区就用该余高槽居中。纯显示空态覆盖下层且下层仍需响应时，给实覆盖层设 `HitTestMode.Transparent`。
8. 源普通纵向条目仍从顶部顺排且无需原 Scroll 子树时，可在同一有界视口用纵向 List 按源顺序生成 ListItem，条目由 ForEach 或 LazyForEach 提供。

## 可选检查

- 用不足一屏和超过一屏的内容核首块相对视口顶、固定栏位置与末块可达。短列表再比单项和多个不足一屏的条目。
- 空数据时分别核实际源条件里的顶部锚点或有界余区中心，保留应出现的留白和可操作热区。
