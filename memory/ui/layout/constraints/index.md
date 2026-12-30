# ui/layout/constraints

ConstraintLayout/RelativeLayout的锚点、叠放与默认对齐（含 Compose Column/Row 的默认对齐），Compose Box 子项在 Stack 中的定位，基线对齐与逐行内距的 Row 组，及ArkUI容器中的子项定位。源端运行时按设置与朝向重排控件时，页面按控制器的逐控件摆位解算渲染。Material3 单行 TopAppBar 改自绘 Row 时导航、标题与操作按钮的纵向居中。

[上一级](../index.md)

## 本级经验

- [ConstraintLayout 改写成 Column/Row 顺序流前先列出各子项锚点：左右上下顺序按约束链定，锚父底、锚兄弟与双 0dp 比例子项都要保留语义](lesson-3fe0026df9abc72ff788.lesson.md)
  - 时机：界面实现阶段，把 ConstraintLayout 转成 Column/Row 顺序流或 Stack 层级，确定锚点边距与比例子项尺寸时
  - 情境：源 ConstraintLayout 中有多个子项 constraintBottom_toBottomOf=parent（含 invisible 仍占位的行）、按钮上方的文字以 constraintBottom_toTopOf 锚在兄弟上、0dp×0dp 加 dimensionRatio 的子项夹在上下锚点之间；目标用 Column 顺序流、layoutWeight、Visibility.Hidden 或父 Stack 的 BottomStart。 也包括控件用 constraintEnd_toStartOf 一类约束横向排列，XML 声明顺序与屏上顺序相反。
  - 例外：第 2 步的常数底距只适用于兄弟行高度固定的情形；兄弟是 wrap_content、高度随文字、padding 或角标变化时，改用 RelativeContainer，以兄弟的 id 作锚（底边锚到兄弟顶边），margin 照源端写，不把当下量到的高度写成常数。
- [M3 单行 TopAppBar 改自绘 Row 时，导航、标题与操作按钮在内容区内纵向居中，状态栏避让单独算](lesson-427334c4324ecf0b24c0.lesson.md)
  - 时机：界面实现阶段，把 Compose Material3 单行 TopAppBar 改写成 ArkUI 自绘顶栏 Row，设置行高、顶部避让与交叉轴对齐时
  - 情境：源页用 androidx.compose.material3.TopAppBar（或只转一层的应用包装）放 navigationIcon 与 actions，源码没写对齐，槽位布局由组件内部决定；目标写固定高度的 Row，同时给前景加状态栏高度的顶部 padding；规格可能允许把滚动折叠简化成固定顶栏，但没规定行内对齐。
- [RelativeLayout 中没有相对规则的子 View 叠放在同一区域：用 Stack 或同一坐标定位，不改成 Column 顺序排列](lesson-7dcf2d92c689c96c190b.lesson.md)
  - 时机：界面实现与视觉返修阶段，把 RelativeLayout 或 FrameLayout 内的多个子 View（如两条曲线、图层）翻译成 ArkUI 容器时
  - 情境：源 item 在固定高度的 RelativeLayout 中放置多个子 View，它们没有 below/above/toEndOf 等相对规则，只有相同的 margin 或对齐，实际重叠绘制在同一区域；目标沿用了上一版的 Column 顺序结构。
  - 例外：子 View 之间写有 layout_below/above/toStartOf 等相对规则，此时按规则排布；改成 Stack 时要保留源端的贴边位置：RelativeLayout 中无规则的子项和 FrameLayout 中不写 layout_gravity 的子项都贴起始边和顶部，而 Stack 不写 alignContent 时子项居中，需写 alignContent: Alignment.TopStart 并保留各子项原有的 margin，或改用 position 给出同一坐标。
- [RelativeLayout 设了 android:gravity 时，测量末尾把全部子项（ignoreGravity 除外）作为一组按 gravity 平移：alignParentTop 的子项同样随 center_vertical 居中，目标让整组居中并保留组内相对偏移](lesson-c7eccff80bac02281029.lesson.md)
  - 时机：界面实现阶段，把带 android:gravity 的 RelativeLayout 映射为 ArkUI 容器对齐时
  - 情境：源 RelativeLayout 设 gravity=center_vertical 等，子项同时声明 alignParentTop/alignParentStart 等对齐规则；映射参考只写“容器级 gravity 无直接对应”。
  - 例外：Stack 的 alignContent 是让每个子组件各自在容器内对齐，不是对整组包围盒：组内只有一个子项、或各子项本来就同位叠放时可以直接用；组内多个子项之间有上下或左右的相对偏移时，先把它们包进一个按内容定尺寸的容器（如 Column、RelativeContainer）排好组内位置，再让外层对齐这个整体，否则组内偏移会丢。
- [Stack 中内容尺寸的子项按 alignContent 定位：子项自身的 .align() 不改变它在父容器中的位置，需要的对齐用满尺寸容器或显式 position](lesson-92aee54a305ea0bde363.lesson.md)
  - 时机：界面转换与巡检修复阶段，把 Compose 自定义 Layout 或 Box 中的文字改写为 ArkUI Stack 子节点并确定纵向位置时；修复或编译清理删除 height('100%')、.align() 等居中手段时；把 FrameLayout 中按 layout_gravity 叠放的角标、重叠头像翻译成 Stack 时；把 Compose Box 中以 Modifier.align(BottomCenter 等) 定位的子项翻成 Stack 子节点时；把 FrameLayout/CoordinatorLayout 的 layout_gravity、RelativeLayout 的 alignParent*/centerInParent 翻译为 Stack 中 FAB、多选浮层、工具栏、装饰条的定位并确定叠层次序时；把 ConstraintLayout 标题栏（左返回、居中标题、右侧操作）转换为 ArkUI 或抽取公共标题栏组件时
  - 情境：源端自定义 Layout 用 placeRelative(x, (maxHeight - height) / 2) 把定宽文字纵向居中，或 Box 中文字按居中对齐放置；目标用 Stack({ alignContent: Alignment.TopStart }) 同时容纳文字与图片等对齐需求不同的子项。也包括源端固定尺寸 FrameLayout 中的小角标以 layout_gravity=end|bottom 贴右下，目标写成 Stack({ alignContent: Alignment.TopStart }) 并只给角标加 .align(Alignment.BottomEnd)。也包括源 Box 中部分子项用 Modifier.align 放到非默认位置（如贴底的购买栏），目标 Stack 设了统一的 alignContent(TopStart)，规格写着“底部对齐”。也包括映射参考或兄弟页把 layout_gravity 写成 .align(Alignment.X)，工具栏、浮层、FAB 于是落在父 Stack 中部。也包括标题栏：返回图标约束到父 start、右侧入口约束到 end、标题 0dp 加左右 margin 居中，目标写成 Stack({ alignContent: Alignment.Center }) 并只给返回图标加 .align(Alignment.Start)，后写的页面与公共标题栏组件以它为模板复制。也包括编译修复：自定义组件调用上直接链的 layoutGravity 被编译器拒绝（10905204），修复者改成 .align()，按钮回到 alignContent 的位置与兄弟控件重叠。下面两种写法位置本身是对的，不在本条改动范围：子项已用 layoutGravity（API 20 起，父组件为 Stack 时生效）单独对齐；子项撑满父 Stack（宽高 100%），.align() 只用来摆放它自己的内容。
- [单视图对父容器居中、兄弟向下或向末端单向悬挂时（ConstraintLayout 单向约束、RelativeLayout layout_below），用 RelativeContainer 或不占位的挂层复刻，不把两者整组居中](lesson-e607a28fcd91acd2b40f.lesson.md)
  - 时机：规格提取阶段把 ConstraintLayout 约束翻译成容器与定位决策，或页面实现阶段落定容器时；转换 RelativeLayout 控件排（按钮 layout_centerVertical、标签 layout_below）时；标题单独居中、附属按钮挂在标题末端时
  - 情境：源 ConstraintLayout 中一个子视图以 start/end/top/bottom 四向锚定 parent 自身居中，另一个兄弟只以 constraintTop_toBottomOf 等单向约束挂在它下方，兄弟之间没有双向约束。也包括 RelativeLayout 控件排：按钮 layout_centerVertical，标签以 layout_below 挂在各自按钮下方，兄弟之间有固定 margin。也包括横向悬挂：标题两侧约束 parent 单独居中，附属按钮只以 constraintStart_toEndOf 接在标题末端并与标题上下对齐，按钮按条件出现时标题位置不变。
  - 例外：兄弟之间有双向约束构成 chain 时，按 chain 语义（chainStyle）另行转换，不适用本条
- [摘要行、价格行一类 Row 组：自定义组件不靠 Flex 基线对齐，内距逐行复制，靠右标签补文本对齐](lesson-c4990fef246323ffda03.lesson.md)
  - 时机：页面转换阶段，翻译源端为 Compose 的摘要行、价格行等由若干 Row 组成的列表块时
  - 情境：源 Row 用 alignBy(LastBaseline) 对齐文本与自定义组件（如数量选择器）；各子 Row 各自 padding(horizontal)，分隔线在行外全宽；标签用 weight(1) + wrapContentWidth(End) 靠右。
  - 例外：第 1 步只管基线对齐的一端是自定义组件的情形；两端都是 Text 时，Flex 加 ItemAlign.Baseline 能按文本基线对齐，原有这样的写法保留，不改成居中近似。
- [源端代码按设置与朝向重排控件时，页面按控制器产出的逐控件摆位解算渲染，不用固定百分比 position 代替](lesson-3166d9aa706cae5dbae1.lesson.md)
  - 时机：界面集成阶段，把布局控制器或 ViewModel 产出的逐控件摆位（贴靠边、沿边偏移、边距、顺序）接到页面按钮层时；实现该布局控制器、为贴边控件写边距时
  - 情境：源 Activity 在运行时按界面方位设置（如左右手布局）与系统朝向改写 RelativeLayout 规则与边距（addRule、setMargins），并给贴边控件加导航栏间隙；目标把这段逻辑移植为产出 placements 的控制器，页面按钮层负责消费；页面可能只读取其中的尺寸字段，或按默认方位写死坐标。
  - 例外：导航栏一类系统栏间隙只在目标窗口为沉浸式布局（setWindowLayoutFullScreen(true)，内容铺到系统栏下）时才要写进边距；窗口是非沉浸式布局时，布局已避让状态栏和三键导航栏，再按源端加一遍间隙会重复留空。写第 3 步的间隙前先查目标窗口的布局模式。
- [源端默认起始对齐和贴顶要显式写出：Android 与 Compose 纵向容器默认贴起始边、Compose Row 默认贴顶，ArkUI Column/Row 交叉轴、Stack 子项、Scroll 短内容默认居中](lesson-08b9064f678f1635e647.lesson.md)
  - 时机：界面实现阶段，把纵向 LinearLayout、带 constraintStart/Top 的 ConstraintLayout 或 ScrollView/NestedScrollView 转成 ArkUI Column 与 Scroll 时；以及把 Compose Column 中的文本块转成 ArkUI Column 子项时；把未写 verticalAlignment 的 Compose Row 转成 ArkUI Row 时；把 Compose LazyColumn 等从顶部排列的纵向列表落成 Scroll 包裹 Column 时
  - 情境：源纵向 LinearLayout 的布局、style 和代码都没设 gravity（子项默认贴起始边；子项自己写了 layout_gravity 的按子项的值摆放，不算默认起始对齐），或 wrap_content 子项以 constraintStart_toStartOf=parent 靠起始边、卡片以 constraintTop_toTopOf=parent 贴顶；目标 Column 宽度撑满，子项为固定或内容宽度；滚动页内容常不满一屏。或显示卡片用 layoutWeight 分高，源端卡内内容 wrap_content 自上而下排列并带上内边距。也包括 Compose Column 未声明 horizontalAlignment（默认 Start），文本只带水平 padding 而无 fillMaxWidth，仅个别项以 fillMaxWidth + TextAlign.Center 居中。给父 Column 补 alignItems(HorizontalAlign.Start) 时，源端单独居中的项要保住：满宽项保留 width('100%') 加 textAlign(TextAlign.Center)，内容宽项（如子项写了 layout_gravity=center_horizontal）给 alignSelf(ItemAlign.Center)，不随父容器一起贴到起始边。也包括 Compose Row 未写 verticalAlignment（默认 Top），子项高度不等。 也包括源端 LazyColumn(fillMaxSize)/RecyclerView 的条目从顶部排列，目标写成 Scroll { Column { ForEach } }.layoutWeight(1)，条目可能不足一屏。也包括 Stack 中应贴顶的块未设 alignContent（默认 Center），或修复缩短头部、内容后 Scroll 子项矮于视口。也包括列表页空态：空态容器是 wrap_content 的滚动容器、在父 RelativeLayout 中未声明居中，内层 LinearLayout 写 gravity=center；工程里已有全高居中的空态 Builder 可供参照，但照搬它的纵向位置会把本页空态错放成全高居中。
- [源行内文字相对整行居中、图标靠起始叠放时：文字占满整行对称留白，不在图标右侧剩余宽度里居中](lesson-df5eeadbeb0e5039658b.lesson.md)
  - 时机：界面实现阶段，编写图标加文字的菜单行、选项行，确定文字对齐与图标摆放方式时
  - 情境：item 布局里文字 gravity=center 且起止两侧相对整行对称约束（不是约束在图标末端之后），图标靠起始放在同一行内；适配器代码可能给带图标的行另设对称的左右边距。目标准备用 Row 放图标加 layoutWeight(1) 的 Text。
  - 例外：源端文字的起边约束在图标末端（只在剩余宽度里居中）或文字起始对齐时，按 Row 加 layoutWeight(1) 写；源控件是带 app:icon 的 MaterialButton 时按其库内排法处理，不套本条
