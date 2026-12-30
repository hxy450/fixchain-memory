# ui/layout

页面几何与层级：按约束定位、尺寸与边距、滚动区域、运行时覆盖层选择分支；通用页面结构（源 XML 节点、gone 容器与工具栏菜单项的逐项落实，AppCompat 下菜单溢出与返回箭头）、视觉修复依据与未声明 supportsRtl 时的容器布局方向留在本级；声明 supportsRtl 时 start/end 边距与自动镜像图标保留逻辑方向；源端按其他控件实际几何计算的终点或尺寸取实测边界

[上一级](../index.md)

## 子主题

- [constraints](constraints/index.md) — ConstraintLayout/RelativeLayout的锚点、叠放与默认对齐（含 Compose Column/Row 的默认对齐），Compose Box 子项在 Stack 中的定位，基线对齐与逐行内距的 Row 组，及ArkUI容器中的子项定位。源端运行时按设置与朝向重排控件时，页面按控制器的逐控件摆位解算渲染。Material3 单行 TopAppBar 改自绘 Row 时导航、标题与操作按钮的纵向居中。
- [layers](layers/index.md) — 运行时addView、全屏底层、状态覆盖层与 BottomSheetBehavior 管理的布局内面板：确定视图挂在哪里、如何叠放及几何范围；点击命中与事件时坐标属于ui/interaction。
- [scrolling](scrolling/index.md) — ScrollView/NestedScrollView 与 weight 剩余区列表的滚动范围（固定头部留在外、剩余区空态居中）、LazyRow/横向滚动行的交叉轴尺寸、Lazy 列表 contentPadding 的内容偏移、带高度上限的滚动卡片、连续折叠顶栏与滚动区内跟随等高。，ScrollView 越界回弹的默认值（IF_CONTENT_SCROLLS）；LazyRow 摘要行转可横滑容器，程序滚动到某项的对齐方式（animateScrollToItem → ScrollAlign.START）；GridView/ListView 转 Grid/List 时的越界效果与滚动条初次显示；Compose LazyColumn/verticalScroll 默认无滚动条与自定义滚动条修饰符的复刻
- [sizing](sizing/index.md) — 宽高、比例、百分比与边距的组合（父尺寸减边距、占剩余空间，由内容定尺寸的父级里的百分比），Compose 修饰符链顺序与 Row 的测量顺序、固有高度，Material 按钮的布局占位与实绘尺寸，px 域整数布局公式与随进度收放的间距，以及随内容定尺寸的图片、背景和描边，以及非 Row/Column/Flex 父级中 layoutWeight 不生效时的显式尺寸；嵌入满高子组件时的剩余高度分配，居中的 wrap_content 子项组不被拉伸。；换容器（Tabs、Grid 槽位改自绘 Row）后子项的主轴尺寸，TableLayout 按内容测量的列宽；ContentScale.FillWidth 的等价实现，权重行中非权重子项与 @Builder 槽的尺寸契约

## 本级经验

- [values-sw&lt;N&gt;dp(-land) 覆盖按设备屏幕短边 min(宽,高) 判定再叠加方向，不译成 mediaquery min-width](lesson-51bf52bc666b921ef2e9.lesson.md)
  - 时机：规格提取与界面实现阶段，把源端 sw&lt;N&gt;dp 限定目录（可带 -land/-port）的覆盖值落成运行期分支时
  - 情境：源 res 有 values-sw720dp-land 一类最小宽度限定目录，覆盖尺寸、边距等取值，注释常写“for sw720dp devices (e.g. 10" tablets)”；目标没有对应资源限定词，要在运行期按屏幕配置取值，可用 mediaquery 或 display 查询；规格里写成“横屏 + 最小宽度≥N”。
  - 例外：源限定目录是 values-w&lt;N&gt;dp、values-h&lt;N&gt;dp（当前可用宽高）：按当前窗口宽高取值，不按短边
- [内距只属于内容子布局、旁边另有通栏子卡时，目标不把内距上移到公共容器](lesson-543e95759215b777e210.lesson.md)
  - 时机：界面实现阶段，改写卡片内的多层嵌套布局、决定每一层内距挂在哪个容器上时
  - 情境：源容器里有一个自带四边内距的内容子布局（常再套一层闪光、占位等包装层），它的兄弟是 match_parent 宽、无外边距、贴容器边的子卡或操作条；目标用 Column 依次摆放两者。
- [同一组件的内距来自两处时合成一次写：后写的 .padding(n) 覆盖前面的分边值](lesson-d6d54378e8c756fef1f7.lesson.md)
  - 时机：界面实现阶段，把背景 drawable 自带内距与布局内距一起落到 ArkUI 修饰链时
  - 情境：源控件的内距有两处来源（背景 drawable 的 padding 与布局里的 padding 或内层子视图内距），目标准备在同一组件上写两次 .padding。
- [导航图标与菜单分区按实际生效者实现：DrawerToggle 画汉堡、parentActivityName 默认 Up，showAsAction 按名额宽度分流](lesson-a6121cc7eaf207b702f7.lesson.md)
  - 时机：界面实现阶段，转换工具栏菜单 XML、自绘 ActionBar 或标题栏，决定导航图标（返回箭头或汉堡）、图标位与溢出菜单时；自绘框架主题提供的 ActionBar（应用图标、Up 尖角、溢出按钮、横竖屏高度与标题字号）时；同一菜单复用到自绘多选 CAB（ActionMode）时
  - 情境：源菜单项带图标与 showAsAction=ifRoom/always，或带 checkable=true。也包括 Activity 基于 AppCompat、菜单 XML 写的是 android:showAsAction（常带 tools:ignore="AppCompatResource"）。也包括判断导航图标的输入：Manifest 是否为 Activity 声明 parentActivityName 或 PARENT_ACTIVITY meta-data、代码是否调用 setDisplayHomeAsUpEnabled、基类 onPostCreate 是否以同一 Toolbar 构造 ActionBarDrawerToggle 并 syncState；目标套用自带返回箭头的标题栏模板、兄弟页标题栏，或保留自定义 Up 标题栏。除第 1 步①的 DrawerToggle 情形外，自建 Toolbar 不经 setSupportActionBar、直接在自身上设了导航图标（布局 app:navigationIcon 或代码 setNavigationIcon）的，导航图标和点击按 Toolbar 自己的设置与 setNavigationOnClickListener 实现，不套第 1 步的 Up 判定。也包括框架 ActionBar（Theme.Holo 等）带 manifest android:icon、setDisplayHomeAsUpEnabled 与 showAsAction="ifRoom|withText"，目标多个页面各自用 hideTitleBar 自绘标题栏。 也包括同一菜单 XML 在多选 CAB（ActionMode）里复用，部分项未声明 showAsAction；目标自绘工具栏与 CAB 栏，规格只登记了菜单 id 清单与显隐规则。 也包括同一页（如编辑页）可从列表与详情两处进入，Manifest 为它声明 parentActivityName 为列表页，工具栏 Up 没有自行处理，目标写成 pop。
- [源 manifest 未声明 android:supportsRtl 时布局方向恒为 LTR：有顺序或对齐语义的容器逐个显式 Direction.Ltr（Column 上不生效）](lesson-148a3e67bd557bafd722.lesson.md)
  - 时机：规格提取与界面实现阶段，为带多语言资源的应用确定布局方向契约，新建按钮条、对话框面板等有顺序或起止对齐语义的容器时（含返修中用自绘面板替换系统弹窗）
  - 情境：AndroidManifest 的 &lt;application&gt; 未声明 android:supportsRtl（安卓布局方向恒为 LTR）；应用含 fa 等 RTL 语言资源，或可能在 RTL 系统语言下运行；目标用 Row/Column 等容器实现按钮条、对话框或起始对齐的内容，未设 direction。
  - 例外：源端声明 android:supportsRtl="true"：按源布局的 start/end 语义让容器随语言方向翻转
- [源元素同时写 android:padding 或 layout_margin 与单边属性时按简写值，不按 CSS 让单边覆盖](lesson-1818ceee6a863716a72d.lesson.md)
  - 时机：界面实现阶段，把一个 XML 元素的内边距、外边距换算成 ArkUI padding、margin 时
  - 情境：源布局同一元素同时写了 android:padding（或 layout_margin）与 paddingTop、layout_marginTop 等单边属性且数值不同（例：padding=16dp 配 paddingTop=0dp）。
- [源布局（含 include 引入的布局）有 layout-land、layout-sw&lt;N&gt;dp 等变体时逐控件对照，在承载组件内按配置条件分支实现](lesson-c8e645a542254d96997e.lesson.md)
  - 时机：页面数据提取与规格阶段登记页面布局来源时；界面实现阶段，合并 layout 与 layout-land、layout-sw&lt;N&gt;dp 等变体，或实现替代带变体 fragment 的共享组件时；计划与派工阶段指派变体实现时
  - 情境：源 res/layout-land/、layout-sw600dp/ 等目录下有同名变体（也可能是被 &lt;include&gt; 或 setContentView 引入的子布局），控件的 background、weight、margin、textSize、排列方向或整体结构与 base 不同；Activity 代码在运行时只对部分控件 setBackgroundResource；页面元数据的布局来源清单只列 base 文件，或计划写“变体随迁”却未点名文件与负责方；布局由另一任务的共享组件承载，派工只写竖屏结构，横屏要求只出现在资源任务或移交登记里。
- [源应用声明 supportsRtl=true 时保留逻辑方向：start/end 边距写 LengthMetrics 的 start/end，AutoMirrored 图标加 matchTextDirection(true)](lesson-786a04847bf10d364d9d.lesson.md)
  - 时机：规格提取与界面实现阶段，为声明 supportsRtl=true 的源应用转换 start/end 边距与自动镜像图标，以及自绘开关、滑块等控件用 offset/position 摆放子件时
  - 情境：源 Manifest 声明 android:supportsRtl="true"；Compose 用 padding(start/end)、Icons.AutoMirrored.*（或 autoMirrored=true 的矢量），View 用 marginStart/End、paddingStart/End；应用含 RTL 语言资源或可能在 RTL 系统语言下运行；转换者准备写 left/right，把返回箭头等方向性图标转成普通 Image；页面规格可能没有携带 RTL 契约，资源映射可能把自动镜像图标当普通媒体。 也包括 View 布局用 paddingStart/End、layout_marginEnd、layout_gravity="bottom|end"，目标外层 Stack 用 Alignment.BottomEnd 定位而边距写成 right；或第三方容器（库 View）内部另有自己的排布规则。 也包括自绘控件在 Stack 等容器里用 offset/position 横向摆子件（开关滑块、滑块上的按压层）。
  - 例外：源 Manifest 未声明 supportsRtl：布局恒 LTR，按显式固定 LTR 的做法处理
- [源端按另一控件的实际位置或尺寸计算的值（动画终点、按按钮宽缩放的缩略图），目标取该控件的实测边界，不用布局常量推导或借用其他用途的尺寸](lesson-7f56d221132ccbf09955.lesson.md)
  - 时机：界面与覆盖层实现阶段，移植依赖其他控件运行时几何（getLeft/getTop/getWidth 等）的绘制终点或缩放尺寸时
  - 情境：源端以目标控件实际 left/top/width/height 计算动画终点，或按某按钮宽度等比缩放生成缩略图；目标中同一控件的摆位与尺寸随模式或配置变化，实现者手边有布局规格推导值、统一按钮尺寸常量或服务另一用途的尺寸档（如媒体库缩略图档）。
  - 例外：被参照的控件在触发时刻会平移或节点被复用：在触发回调里即时取坐标，onAreaChange 缓存只作兜底；被参照控件和消费方（如 Canvas 覆盖层）不在同一父容器时，取 Area.globalPosition（窗口坐标）再减去覆盖层自身的窗口位置换算；Area.position 是相对各自父组件的，不能直接当覆盖层坐标用。
- [源组件按实际行数切换单行/多行版式（Material3 ListItem 的说明折行）时，目标按实测布局判断，不看换行符](lesson-5033cfecedc3b045d567.lesson.md)
  - 时机：界面实现阶段，把 Compose Material3 ListItem（设置行、带说明的条目）改写成 ArkUI 自绘行，决定前置图标纵向对齐与上下内边距时
  - 情境：源行是带 supportingContent、以 headlineContent 参数写标题的 Material3 ListItem，调用处不写对齐，单行与多行两种形态由组件按测量结果切换（material3 1.2.0 起按说明实际行数定；更早版本只按有没有 overline 和 supporting 定，折行不切换；1.5.0 起另有以尾随 content 写标题的重载和带 onClick、选中状态的重载，它们在触屏上按内容区高度是否达到 60dp 定居中或顶部对齐、默认上下内边距固定 10dp，照它们自己的规则写，不套用多行时加大内边距）；说明来自字符串资源，会随宽度、语言、字号自动折行而不含换行符；目标自绘 Row 要自己判断是否多行。
- [视觉修复以源布局与源码分支为准：截图尺寸差先折算成 vp 对照，容器尺寸与自绘组件的绘制尺寸同源修改，截图里缺少的入口先查渠道与开关分支，截图里的元素先对应到所属组件，文档截图与 @Preview 示例不当应用真值](lesson-8119d8bf0b58e4daac24.lesson.md)
  - 时机：视觉校验与修复阶段，根据截图差异撰写工单，决定修改固定尺寸、列数、背景，删减截图中没有出现的入口与区块，或按基线截图选定空态等文案与图标时；按差异单调整包裹自绘组件（Canvas 日历等）的容器高度与折叠范围时；按参考截图补齐无数据空态、决定截图中某段文案归属哪个组件时
  - 情境：依据截图或视觉差异单修改页面尺寸、可见入口、文案或图标；基线可能跨设备密度、渠道或运行状态，也可能来自docs/assets或@Preview。页面含Canvas自绘组件时，外层高度、clip和折叠范围还可能依赖绘制端的行高等尺寸。 也包括按参考截图为无数据状态补边框、图例与“暂无数据”类文案：页面由图表 Canvas 与相邻侧栏列表等并列组件组成，截图里的文案在源图表代码中没有绘制逻辑。
- [页面分区由多处产出时按源端决定渲染顺序的那份列表摆放，只合写相邻分区](lesson-92c52ae215331854f68e.lesson.md)
  - 时机：界面实现阶段，把多个分区提供者组装成一个页面、确定自上而下顺序和哪些分区合写进同一个 Builder 时
  - 情境：源页面内容由多个 delegate、section 或 adapter 分别产出，最终顺序由一处显式列表决定（如聚合器里的 order）；目标准备把几个静态信息类分区（评分、反馈、版本、贡献者等）合写进一个 Builder。
- [页面转换逐项落实源 XML 的 gone 节点（代码只绑点击、没有设为可见的入口也不渲染）、固定尺寸点击容器与 tools:listitem 行布局](lesson-f1a98587fe72ff68c5a8.lesson.md)
  - 时机：页面转换阶段，把 Android 页面 XML 翻译为 ArkUI 结构与几何时；迁移标题栏或工具栏图标按钮并决定是否显示时
  - 情境：源布局含 visibility=gone 的标题等节点、固定尺寸的点击容器（如 40×48dp 的返回 ImageView），列表 RecyclerView 用 tools:listitem 引用独立的 item 布局；迁移用的页面快照是合成的，可能把 gone 节点列为可见文本。 也包括 Activity 对 visibility=gone 的标题栏图标 findViewById 并绑定跳转（如打开搜索页），全文没有 setVisibility(VISIBLE)；目标工程其他页面已有同类入口的现成写法。也包括页面声明并在更新函数中维护某个展示状态（如倍速文本），build 中却没有消费它的组件。也包括 gone 的结果标题行容器：Activity 只改它子控件的文案或可见性，从不让容器本身可见；合成 view.xml 列出了该节点却没有 visibility 属性。
  - 例外：判定「从不设为可见」时，Kotlin 源码里的写法要一并算上：属性赋值 xxx.visibility = View.VISIBLE，以及 androidx core-ktx 的 isVisible = true、isGone = false、isInvisible = false；只搜 setVisibility( 会漏掉这些，把运行时会显示的节点当成常驻 gone 删掉。
