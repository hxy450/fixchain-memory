# ui/layout/scrolling

ScrollView/NestedScrollView 与 weight 剩余区列表的滚动范围（固定头部留在外、剩余区空态居中）、LazyRow/横向滚动行的交叉轴尺寸、Lazy 列表 contentPadding 的内容偏移、带高度上限的滚动卡片、连续折叠顶栏与滚动区内跟随等高。，ScrollView 越界回弹的默认值（IF_CONTENT_SCROLLS）；LazyRow 摘要行转可横滑容器，程序滚动到某项的对齐方式（animateScrollToItem → ScrollAlign.START）；GridView/ListView 转 Grid/List 时的越界效果与滚动条初次显示；Compose LazyColumn/verticalScroll 默认无滚动条与自定义滚动条修饰符的复刻

[上一级](../index.md)

## 本级经验

- [Compose LazyColumn 默认无滚动条：ArkUI List/Scroll 显式 BarState.Off，自定义滚动条按参数复刻](lesson-29b42ac7502c0f284b9a.lesson.md)
  - 时机：列表与滚动区实现阶段，把 Compose LazyColumn、verticalScroll 或自定义滚动条修饰符转成 ArkUI List/Scroll 时
  - 情境：源端 Compose LazyColumn/verticalScroll 没有滚动条修饰符，或用自定义修饰符（如 simpleVerticalScrollbar：按项数绘制、滚动时淡入淡出）画滚动条；目标 ArkUI List/Scroll 默认按 BarState.Auto 显示系统滚动条。
  - 例外：只管源端是 Compose 的列表和滚动区。源端是 View 体系的 ScrollView、ListView 时不照这条关掉：平台样式 Widget.ScrollView、Widget.AbsListView（Material 主题下的 ScrollView、ListView 样式沿用它们）默认 scrollbars=vertical，有竖向滚动条，按源端 android:scrollbars 的实际取值决定。
- [LazyListState.scrollToItem/animateScrollToItem 把目标项滚到可视区起始边：映射 scrollToIndex(index, smooth, ScrollAlign.START)，不自选居中；同一函数里的其他滚动副作用一并迁移](lesson-f0a40d990c62738fc04e.lesson.md)
  - 时机：界面实现阶段，把 Compose LazyListState 的程序滚动（scrollToItem、animateScrollToItem）翻译成 ArkUI Scroller.scrollToIndex 并选择对齐方式时
  - 情境：源端调用 animateScrollToItem(index) 或 scrollToItem(index)（scrollOffset 默认 0），同一函数可能还折叠顶栏等；目标 List 绑定 Scroller，scrollToIndex 的 align 可选 START、CENTER、END、AUTO。
- [LazyRow 摘要行转成可横滑容器，不降成普通 Row：少量固定项用 Scroll 包最小满宽的 Row 保留 Arrangement，item 内 AnimatedVisibility 的槽位恒在](lesson-caa043fb95ff63e321e2.lesson.md)
  - 时机：规格提取与界面实现阶段，把 Compose LazyRow（含只放几个固定 item 的摘要行、信息行）映射为 ArkUI 容器，确定是否可滚动、排列方式与条件项写法时
  - 情境：源端用 LazyRow(horizontalArrangement = Arrangement.SpaceEvenly 等) 放少量固定 item，每个 item 恒在、显隐由 item 内部的 AnimatedVisibility 或条件控制；窄屏或大字号下内容可能超出行宽；映射表或规格可能把它写成“Row + 若干子项”。
  - 例外：源端是普通 Row（没有 LazyRow 或 horizontalScroll），超宽时按源端的裁切或压缩处理；恒在槽位只对应「item 恒在、显隐在 item 内部」：条件写在 item { } 外面（不满足时根本不调用 item）的项，源端就不存在这一项、不参与间隙分配，目标端照样按条件增删，不补空槽位
- [LazyRow/LazyColumn 的 contentPadding 译为 contentStartOffset/contentEndOffset，不用 List.padding](lesson-4030f978a230df37de2b.lesson.md)
  - 时机：界面实现阶段为滚动列表确定首尾留白时；规格提取阶段描述 Lazy 列表留白时
  - 情境：源 LazyRow/LazyColumn 用 contentPadding 在滚动方向上给首尾项留白（LazyRow 是 PaddingValues 的 start/end，LazyColumn 是 top/bottom）；contentStartOffset/contentEndOffset 各只有一个沿滚动方向的数，交叉轴方向的留白（LazyRow 的 top/bottom、LazyColumn 的 start/end）不在这条的范围内；目标 ArkUI List 可写 .padding，也可写 contentStartOffset/contentEndOffset；映射参考只有通用的 padding → .padding()。
- [ScrollView 未写 overScrollMode、Compose verticalScroll/Lazy 列表未置空 overscroll 时，都按 Android 默认 IF_CONTENT_SCROLLS 映射：Scroll 写 edgeEffect(EdgeEffect.Spring 或 Fade, { alwaysEnabled: false })，按源设备版本选（API 31 起 Spring、30 及以下 Fade）；GridView/ListView 同此，滚动条按源端默认显式设置](lesson-80dd4e626e1c207028e6.lesson.md)
  - 时机：界面转换阶段，把 ScrollView/NestedScrollView（含对话框内的滚动区）转换为 ArkUI Scroll 并设置边缘效果时；把会滚动的 GridView/ListView 转成 Grid/List 并决定滚动条与越界效果时；把 Compose Modifier.verticalScroll/horizontalScroll 或 LazyColumn/LazyRow 转成 Scroll/List（含 bindSheet 半模态里的内容区）并设置边缘效果时
  - 情境：源 ScrollView 没有声明 overScrollMode（Android 默认 IF_CONTENT_SCROLLS：内容可滚时有越界效果（API 31 起为拉伸，API 30 及以下为辉光））；映射参考只列显式 overScrollMode，且把 ifContentScrolls 与 always 都映射为不带选项的 EdgeEffect.Spring；目标 Scroll 默认没有边缘效果。判断“没有声明”要连代码和样式一起查：代码里调过 setOverScrollMode、控件 style 或主题（scrollViewStyle、listViewStyle、gridViewStyle 一类）里设了 overScrollMode 的，按那个值映射；源端写了 android:scrollbars="none" 或在代码里关了滚动条（setVerticalScrollBarEnabled(false) 一类）的，目标写 BarState.Off，不套做法第 2 步的唤醒切换。 也包括 GridView/ListView 没有改写 scrollbars、overScrollMode（AbsListView 同样默认 IF_CONTENT_SCROLLS），目标 Grid/List 没有显式设置 scrollBar 与 edgeEffect。List 不写 edgeEffect 时默认就是 Spring 加 alwaysEnabled: false，源设备 API 31 起不写也和源端一致，已有代码没写不算偏差；只在源设备 API 30 及以下（取 Fade）或源端写了 always、never 时才要改。 也包括 Compose Modifier.verticalScroll/horizontalScroll、LazyColumn/LazyRow 的默认重载带平台越界效果（Android 12+ 拉伸；foundation-android 1.12.1 的默认重载经 LocalOverscrollFactory 取平台效果，字节码已核），源工程没有经 LocalOverscrollFactory/LocalOverscrollConfiguration 或 overscrollEffect 参数置空，页面规格只写 verticalScroll、不提边缘效果。
- [heightIn(max) 紧接 verticalScroll 的卡片拆成多节点时，把高度上限挂在 Scroll 上](lesson-420023d472f48bed8ef9.lesson.md)
  - 时机：界面实现阶段，把 heightIn(max) 紧接 verticalScroll 的卡片拆成“外层容器 + Scroll + 内容”结构时
  - 情境：源 Modifier 链里 heightIn(max = H) 紧接 verticalScroll，同一节点还带圆角、背景；目标需要拆成外层卡片包 Scroll 的多节点结构；迁移陷阱表有“滚动容器须显式给交叉轴尺寸”一类条目。
- [工具栏、FAB 等叠层压在满高滚动列表底部时，给列表末尾留出叠层高度与底部避让，或把叠层移出列表区域，保证末项可点](lesson-bea925c58a4981620edd.lesson.md)
  - 时机：界面实现阶段，决定悬浮工具栏（药丸导航、FAB、底部操作条）与满高滚动列表的层叠关系和列表末尾留白时
  - 情境：目标用 Stack 把工具栏作为列表的同级叠层压在底部（源端 Modifier.align(Alignment.BottomCenter) 一类叠放，或规格要求底部悬浮），列表占满高度且没有对应的底部 contentPadding 或末尾偏移；源端运行时末项可以完整显示和点按。
  - 例外：源端运行时末项本就停在叠层下、操作同样被挡时，照源端（以源端运行截图或实际操作为准）
- [横向滚动容器给交叉轴写数值高度，按内容算出，不写 'auto' 也不留空](lesson-2d7c6de68f604ae77caf.lesson.md)
  - 时机：界面实现阶段，把 Compose 可滚动 Tab 行、LazyRow、horizontalScroll 等按内容定高的横向滚动行翻译成 ArkUI 滚动容器时
  - 情境：源端横向滚动行的高度由子项固有高度决定；目标用 Scroll(ScrollDirection.Horizontal) 或横向 List/Grid 实现，所在父容器在纵向上还有剩余空间。
- [源列表开启 fastScroll 时用 ScrollBar 组件绑定 Scroller 做可拖动滑块](lesson-8e34b6ded2f732cbfe8f.lesson.md)
  - 时机：规格提取与界面实现阶段，转换带快速滚动滑块的列表时
  - 情境：源端 RecyclerView 或 ListView 声明 app:fastScrollEnabled="true" 或 android:fastScrollEnabled="true"，带自定义 thumb/track drawable（常同时把 scrollbarSize 设为 0）；目标是绑定 Scroller 的 ArkUI List。
- [源控件自带 ScrollView、目标弹窗外壳已用 Scroll 包内容时，同一段内容只留一层竖向滚动](lesson-737e3c9fb210c57d4e8b.lesson.md)
  - 时机：界面实现阶段，移植放进对话框、自身带 ScrollView 的自定义控件，或向默认滚动的公共弹窗放入自带滚动的内容，决定由哪一层滚动时
  - 情境：源自定义 View 内部用 ScrollView 包住内容、只作为对话框 contentView 使用；目标公共弹窗默认用 Scroll 包内容。
- [源端 RecyclerView 用无参 CarouselLayoutManager 时按多浏览轮播实现，不写固定宽横滑](lesson-6f41bce2c2add9ead102.lesson.md)
  - 时机：规格提取、派工与界面实现阶段，为源端挂 Material CarouselLayoutManager 的横向 RecyclerView 决定各卡宽度和滚动布局时
  - 情境：源端 RecyclerView 使用无参 CarouselLayoutManager()，item 根是 MaskableFrameLayout 并声明固定宽高；目标准备用 ArkUI 横向 Scroll/List 按该固定宽排卡，容器放不下下一张整卡。
  - 例外：源端给 CarouselLayoutManager 传了其他 CarouselStrategy 或改了对齐方式时，按所传策略与对齐实现
- [源端 exitUntilCollapsed 连续折叠顶栏按滚动偏移算折叠比例插值，不用首个可见行索引做两态切换；enterAlways 不降级为固定](lesson-67ab02abe6ec76f4129e.lesson.md)
  - 时机：规格提取阶段为 LargeTopAppBar/LargeFlexibleTopAppBar 配合 exitUntilCollapsedScrollBehavior 的顶栏写转换决策时；界面转换阶段把这类顶栏落成 ArkUI 时；源 TopAppBar 配 enterAlwaysScrollBehavior 时同样适用
  - 情境：源端顶栏由 collapsedFraction 驱动高度、标题、背景色与阴影，滚动行为可能带 fling 衰减、中间态吸附，以及 collapse() 一类程序化折叠动画；目标页用 List 或 Scroll 承载内容，ArkUI 没有现成的连续折叠顶栏组件。 也包括 small TopAppBar 配 enterAlwaysScrollBehavior 与 nestedScroll（上滑先收起、下滑先展开、停止按半高吸附、内容离顶时切换容器色），页面规格的转换决策把它写成“可选”或“可降级为固定”。
- [源端“右列 match_parent 跟随左卡等高”在 Scroll 内用实测高度传递实现，不用估算常量](lesson-8334433bea644f2a89ae.lesson.md)
  - 时机：界面实现与验证期修复阶段，为并排卡片确定跟随等高约束，而整行位于 Scroll 等纵向无界容器中时
  - 情境：Android 水平行里右列 height=match_parent 随左侧 wrap_content 卡片等高；整行在 NestedScrollView（ArkUI Scroll）中；目标在 Scroll 内用纵向 layoutWeight 或 height('100%') 会被撑高失控。
  - 例外：onSizeChange 从 API 12 起提供；工程最低兼容版本低于 12 时，改在左卡 onAreaChange 里取新区域的 height 写入状态，做法不变。代码里已用这两种回调之一把左卡量得的高度传给右卡的，保留，不改回常量或百分比。
- [源端底栏等随子页滚动显隐、目标自绘栏时，每个纵向滚动容器挂 onDidScroll 上报](lesson-d6a3c3f9acd0c0b6240a.lesson.md)
  - 时机：计划派工与页面实现阶段，迁移滚动时隐藏底栏、悬浮按钮一类壳层联动时
  - 情境：源端靠 CoordinatorLayout 嵌套滚动让任意子页的滚动联动外壳控件（BottomAppBar hideOnScroll、HideBottomViewOnScrollBehavior、AppBar scrollFlags、FAB 随滚动收起）；目标壳层控件自绘，子页的 List/Scroll 与壳由不同任务编写。
- [转换滚动区时只把源滚动容器内的子节点放进 Scroll/List，固定头部留在外面；weight 剩余区里与列表叠放的空态放在有确定高度的区域内居中](lesson-46a0d7f239efac925d33.lesson.md)
  - 时机：界面实现阶段，把 Android 页面转成 ArkUI 时确定固定区域与 Scroll/List 的包含范围，或借用相邻页面的页面骨架时；以及规格提取阶段书写滚动容器的转换决策时
  - 情境：源布局根为纵向 LinearLayout 或 RelativeLayout，顶部用户栏、工具栏或横幅位于 NestedScrollView 之前（RelativeLayout 中滚动容器以 layout_below 排在其下），滚动容器承载地图、主按钮、卡片、宫格等主体；目标用 ArkUI Scroll 实现。 也包括源根为纵向 LinearLayout：固定高度标题栏与 layout_height=0dp、layout_weight=1 的列表容器同级，容器内 RecyclerView 与 match_parent、gravity=center 的空态 TextView 叠放、按数据显隐；同工程相邻页面按其自身源码采用整页单一 Scroll，可能被当作骨架照搬。
