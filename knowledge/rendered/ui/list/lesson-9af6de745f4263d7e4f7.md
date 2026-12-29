# clipToPadding=false 时滚动方向内距写 contentStart/EndOffset，不写 padding、clip(false)

## 何时使用

界面实现阶段，为列表、瀑布流等滚动容器映射源布局的 clipToPadding、clipChildren，并把子页面嵌入宿主页内容区时

## 适用情境

源 RecyclerView 设 clipToPadding=false 并带内边距，内边距用来给首项留白、避让底栏与系统栏，或列表约束在搜索框、筛选栏、宿主工具栏之下；目标 List/WaterFlow 上方有同级的输入框、筛选按钮或顶栏，子页面嵌在宿主页的内容区里；映射参考里可能只有 clipToOutline 一行。

## 原因

clipToPadding=false 只让条目画进列表自己的内边距区，列表仍在自身边界内裁切（列表的父布局保持默认 clipChildren=true 时；父布局设了 clipChildren=false 时条目还能画出列表边界；不论哪种，画出列表边界的部分都接不到触摸）；ArkUI 的 .clip(false) 关掉组件边界裁切，滚动内容越过边界画到兄弟控件上，盖住顶栏、搜索框和筛选按钮，点击也落到卡片上。宿主内容区不裁切时，嵌入的子页面同样会越界。反过来把内距写进 .padding 再靠 clipContent 放开裁剪，只扩大绘制边界，整项落在内距区的条目仍不参与布局绘制。

## 做法

1. 源端滚动方向带内边距（含运行时叠加的系统栏 inset）时，该值写 contentStartOffset/contentEndOffset，不写进 .padding（List 自 API 11；Grid、WaterFlow、Scroll 自 API 22，版本更低时在内容首尾放等高占位项；只设单个方向模板的可滚动 Grid 把占位项序号写进 GridLayoutOptions.irregularIndexes 让它占满整行（横向滚动时整列），设了滚动方向的间距时占位项与内容之间还多一个间距，占位尺寸相应减去；WaterFlow 用分组布局（API 12+）在首尾各加一个 crossCount 为 1 的分组放占位项（分组后忽略 columnsTemplate/rowsTemplate、不能单独设 footer，中间分组用 crossCount 写原列数，各分组 itemsCount 之和须等于子组件数）；Scroll 把内距写在它里面那个内容容器的 padding 上）；滚动容器保持默认的边界裁切，不写 .clip(false)。clipContent 只改子组件画到哪里，不决定哪些子组件参与布局：整项落在 .padding 区里的条目静止时不绘制。交叉轴内边距照写 .padding。
2. 源布局把滚动区约束在顶栏、搜索框或筛选栏之下时，确认滚动容器或其宿主内容区至少有一层 .clip(true) 裁到该区域；把子页面嵌入宿主内容区时，也给宿主内容区加裁切。

## 可选检查

- 准备超过一屏、含高图片或长正文的列表与网格，滚动后点顶栏按钮、搜索框和筛选按钮，确认仍可见且点击不落到卡片上

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1（android.view.ViewGroup、android.view.View）；androidx.recyclerview:recyclerview 1.4.0（源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕安卓 ViewGroup 在布局 XML、style 和代码都没另设 clipToPadding 时默认 true，这项裁切只在内边距不为 0 时起作用：为 true 时 dispatchDraw 先把画布裁到内边距以内再画子 View（EdgeEffect 只按内边距区调整大小、不裁），为 false 时子 View 可以画进这个 ViewGroup 的内边距区
- 〔原因〕安卓 View 会不会被裁在自身边界内，由它的父 ViewGroup 的 clipChildren 决定（父布局的 XML、style 和代码都没另设时默认 true；硬件加速时经 RenderNode.setClipToBounds(父的 getClipChildren())，软件绘制时由父按子 View 边界 clipRect；View 另设了 clipBounds 或 clipToOutline 时还会按它们再裁）：列表的父布局保持默认 clipChildren=true 时，列表设 clipToPadding=false 只让子项画进列表自己的内边距区、画不出列表边界；父布局设 clipChildren=false 时，列表（clipToPadding=false 或没有内边距）的子项才能画出列表边界，但仍被裁在父布局自己的边界内，除非再上一层也设了 clipChildren=false
- 〔原因〕安卓 ViewGroup.dispatchTouchEvent 只把按下事件派给边界包含触点（按滚动和变换换算后）的子 View（isTransformedTouchPointInView → View.pointInView），与 clipChildren、clipToPadding 无关；子 View 画出父 View 边界的那部分接不到触摸
- 〔原因 / 做法第 2 步〕ArkUI 通用属性 clip(value: boolean)（CommonMethod，API 12 起；API 7 起的 boolean | 形状联合重载自 API 12 起废弃；API 18 起另有 clip(clip: Optional<boolean>)，传 undefined 恢复不裁剪）：true 时子组件超出当前组件范围的部分被裁掉、并且不响应绑定的手势事件；false 时不裁剪；没有设置时默认不裁剪，Stack、Column 这类容器的子组件可以画出容器之外
- 〔原因 / 做法第 1 步〕List、WaterFlow、Grid、Scroll 的通用属性 clip 默认值是 true（各组件「属性」的说明里写明），不写 clip 时按组件边界裁切子组件；对它们写 .clip(false) 就关掉这层按组件边界的裁切
- 〔做法第 1 步〕滚动组件通用属性 clipContent(clip: ContentClipMode | RectShape)（ScrollableCommonMethod，API 14 起）设内容层裁剪区域，只裁子节点、不影响背景；ContentClipMode.CONTENT_ONLY = 0 按内容区（内边距以内）裁，BOUNDARY = 1 按组件区域（含内边距）裁，SAFE_AREA = 2 按组件配置的安全区裁；默认值 Grid、Scroll 为 BOUNDARY，List、WaterFlow 为 CONTENT_ONLY（内边距区的内容裁掉不显示）；传 RectShape 时只认宽高和相对组件左上角的 offset，不支持圆角
- 〔原因〕ArkUI 命中测试在按下时自上而下、自右向左遍历组件树收集手势和事件；组件树里排在后面的兄弟（右子树）显示在排在前面的兄弟之上；触摸测试模式为默认 HitTestMode.Default 的组件命中后会阻塞兄弟组件
- 〔原因〕List、WaterFlow 写了 .padding(…).clip(false)、放在同一父容器里的顶栏、搜索框或筛选按钮下方时，设备上滚动内容越过列表上边界画在这些控件之上，点这些控件时点击落到越界的卡片上；子页面嵌在宿主页内容区的 Stack 里、这个 Stack 只设了宽、layoutWeight 和 padding 而没设 clip 时，子页面列表的越界内容同样盖住宿主的标题栏和菜单按钮
- 〔做法第 1 步〕List 的 contentStartOffset(value: number)、contentEndOffset(value: number) 自 API 11（number | Resource 重载自 API 22）：滚到起始、末尾位置时内容与显示区域边界保留指定距离，默认 0，单位 vp，负数按默认值；两者之和超过内容区长度时两个都置 0
- 〔做法第 1 步〕Grid、WaterFlow、Scroll 的 contentStartOffset(offset: number | Resource)、contentEndOffset(offset: number | Resource) 来自滚动组件通用接口 ScrollableCommonMethod，API 22 起：默认 0，单位 vp，异常值按默认值；两者之和超过内容区长度时两个都置 0
- 〔原因 / 做法第 1 步〕Grid 设了 padding 后，部分在内容区、部分在内边距区的子组件会显示，完全落在内边距区的子组件不显示
- 〔原因 / 做法第 1 步〕List 写 .padding 并设 clipContent(ContentClipMode.BOUNDARY) 时，未滚动状态下完全落在内边距区的整行在设备上不绘制、滚动后才出现；用 contentStartOffset、contentEndOffset 留同样距离时，这一行静止时就画出
- 〔原因〕RecyclerView 的 LinearLayoutManager（GridLayoutManager 继承它）布局时把起止两端的内边距长度加进额外布局空间，落在内边距区的条目静止时就已布局；clipToPadding=false 时它们因此直接可见
- 〔做法第 1 步〕Grid 的子项默认只占一行一列；仅设 rowsTemplate 或 columnsTemplate 时，GridLayoutOptions.irregularIndexes（API 10 起）里列出的序号在不设 onGetIrregularSizeByIndex 时占满一整行（纵向滚动）或一整列（横向滚动）
- 〔做法第 1 步〕WaterFlow 把新子组件放进累计高度最小的那一列，单个占位 FlowItem 只占一列；分组布局 sections（API 12 起）每组可单独设 crossCount（默认 1），使用分组时忽略 columnsTemplate、rowsTemplate，也不支持单独设 footer，尾部内容放最后一个分组；不分组时 footer 参数在末尾显示尾部组件
