<!-- lesson-b1f1c3da431ed0b325d4 · 由 lesson-5c6217b05bb4c266f254 那组卡重新归并 · 新建 -->

# Compose 留白在背景或裁剪之前时，ArkUI 把留白放到绘制层外，同轴撑满用外层内距或扣减尺寸

## 何时使用

规格提取或界面实现时，源端有画在 padding 或系统栏 inset 内侧的背景或形状，目标规格把它们列成并列属性，或 ArkUI 把留白与绘制写在一起、把同轴满尺寸与 margin 写在一起、漏掉外侧留白。

## 适用情境

以实际收到的 Compose 约束和 Modifier 顺序为准。固定尺寸、fillMaxWidth()/fillMaxHeight()，以及被填满交叉轴的子项撑开的 Column/Row，都可能在留白前确定外框。包装组件接收的 modifier 也可能在它内部施加的背景或裁剪之外。

## 例外与边界

- Compose 的 padding 在相关背景或裁剪之后，或 Button 使用的是 contentPadding 时，把该段内距留在相应绘制层里面。
- Android XML View 同一节点的 android:padding 与 android:background 按源 Drawable 边界承接，普通背景色的留白区随 View 一起着色。
- 同轴约束无上限、fillMax 带小于 1 的比例、尺寸取自兄弟之后的剩余量或权重时，以源端实际分到的槽位为基准，只有目标的百分比基准等于这个槽位时才套满尺寸公式。
- 目标常规布局已由窗口或宿主避开系统栏时，只补源端该层还需要的余量，已完全避让的边取 0。

## 原因

Compose 每段布局修饰符把约束传给内侧，背景和裁剪只在各自收到的边界上生效。ArkUI 同一节点的 padding 缩小内容空间，背景仍按该节点的区域绘制，margin 则另计在节点尺寸外。把两层合成一层会涂进留白，把满尺寸配上同轴外边距会多占空间。

## 做法

1. 按 Compose 源码圈出背景和裁剪前后的留白，沿包装组件确认实际挂载点，并在规格中记下顺序。目标把外侧留白写成同节点 padding、满尺寸加同轴 margin 或漏掉时，用外层承载留白，或从带 margin 的绘制层扣减同轴边距总和，已有等价边界则沿用。
2. 在常规布局中，把外侧留白写成无该背景和裁剪的外层 padding，把背景和形状放到留白以内的组件。位于某段背景或裁剪之后的 padding 留在那一层内部，背景和裁剪之间另有 padding 时分别保留两个边界。逻辑 start/end 按当前布局方向映射为物理边。
3. 源外框在同轴占满有界槽位时，让外层占满槽位并承担 padding，内层在百分比基准已扣除该 padding 时用 width('100%') 或 height('100%')。对 Column 的宽或 Row 的高，若沿用同节点 margin 且百分比基准就是留白前的槽位、槽位足以容纳两端边距，API 10 起把该轴尺寸写成 `calc(100% - ${sum}vp)`，其中 sum 是该轴两端边距的 vp 数值之和。API 7–9 或百分比基准不同、或该轴由权重覆盖尺寸时，把留白放到分到槽位的外层，以该槽位实际分配的尺寸扣除留白后定内层尺寸。
4. 源端在留白前给定宽高或最小尺寸时，把原尺寸或最小约束放在外层，内层在扣掉两端留白后的空间里按源约束排布。沿用单节点 margin 时，按原外框尺寸或相应约束先扣掉该轴两端边距，下限取 0。
5. 源端是纯色背景时，在对应绘制层用 backgroundColor 引用随主题切换的颜色资源，已有等价的其他绘制只调整层级。等半径的百分比圆角按该绘制层实际宽高的短边乘原比例，按源形状约束上限为短边的一半，算成 vp 写入 borderRadius。源端只有形状背景时只设背景与圆角，源端还按组件轮廓裁剪内容、且溢出部分也应排除手势时，才在裁剪所在层设 clip(true)。
6. 系统栏 padding 在绘制之前时，用当前窗口对应边尚未消费的 inset 在绘制层外让位。全屏叠放的顶部组件已有纵向平移、布局占位由叠放宿主承担，且源端为 heightIn(min = H) → 顶部 inset → offset → 背景时，可去掉同节点顶部 padding，把 minHeight 设为 Math.max(0, H - T)，把原 translate 的 y 加 T，T 取同一坐标基准下的剩余顶部 inset（vp）。

## 可选检查

- 同类节点成批迁移时，自己写脚本按节点核对满尺寸加同轴 margin，以及源外侧留白在目标缺失的情况，只看报出来的节点。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1，Compose BOM 2026.05.00、2026.08.00 对应 Foundation、Foundation Layout、UI、Material 1.11.1 和 1.12.0，Material3 均为 1.4.0（Google Maven Android 源码包）。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 原因 / 做法第 1、2、4 步〕Compose 的 padding 和 padding(PaddingValues) 先从传给内侧的约束中扣掉两端内距，再把内距计回外层测量结果并摆放内层。padding 的 start/end 随布局方向解析，absolutePadding 的 left/right 对应物理左右。
- 〔标题 / 做法第 1、2、5 步〕Compose 的 background 使用这一段修饰符收到的尺寸绘制颜色或 brush，然后绘制内容。background 的 shape 限定底图轮廓，显式 clip(shape) 则裁剪这一段修饰符内的内容。
- 〔适用情境 / 做法第 1 步〕Compose Material 和 Material3 的 Surface 在传入的 modifier 之后施加自己的背景与形状裁剪，Button 与 Card 把调用方 modifier 交给内部的 Surface。
- 〔例外与边界 / 做法第 2 步〕Compose Material 和 Material3 的 Button 把 contentPadding 施加在 Surface 内部的内容 Row 上，调用方 modifier 的外部 padding 则位于 Surface 的背景之前。
- 〔例外与边界〕Android View 绘制自身背景时把 Drawable 边界设为整个 View 的宽高，View padding 不参与这一步的边界计算，Drawable 自身仍决定其实际绘制形状。
- 〔适用情境 / 例外与边界 / 做法第 3、4 步〕Compose 的 fillMaxWidth()/fillMaxHeight() 在调用方省略 fraction 且该轴约束有上限时把内层同轴最小值和最大值设为该上限。显式 fraction 取对应比例，无上限时保留该轴原约束。width/height/size 及 widthIn/heightIn/sizeIn 会把请求的尺寸约束限制在收到的父约束内。
- 〔适用情境 / 做法第 3 步〕Compose Column 的宽或 Row 的高会计入最宽或最高子项的实测值。交叉轴有上限、子项在外侧内距以内收到扣减后的上限且以 fillMax 填满时，父容器计回外侧内距后可以撑满该轴。
- 〔原因 / 做法第 2、3 步〕ArkUI 组件链式 padding(value: Padding | Length | LocalizedPadding): T 从 API 7 起支持 Padding 和 Length，LocalizedPadding 从 API 12 起可用。固定尺寸下 padding 从内容测量空间里扣除，背景仍属于该组件的区域，数值内距使用 vp。
- 〔原因 / 做法第 3、4 步〕ArkUI 组件链式 margin(value: Margin | Length | LocalizedMargin): T 从 API 7 起支持 Margin 和 Length，LocalizedMargin 从 API 12 起可用。数值外边距使用 vp，在 Column 的宽或 Row 的高这类交叉轴布局中，节点尺寸和两端 margin 合计为定位占位。
- 〔例外与边界 / 做法第 3、4 步〕ArkUI 组件链式 width(value: Length): T 和 height(value: Length): T 从 API 7 起可设置组件区域，百分比宽与高分别按父容器提供的宽、高基准计算。父级尺寸未独立确定时，父级可把接到的祖先百分比基准传下去。
- 〔做法第 3 步〕ArkUI 链式 width(value: Length): T 和 height(value: Length): T 的长度字符串从 API 10 起支持带单位的 calc，运算符两侧留空格。API 15 起接受 LayoutPolicy 的重载，仅 Length 入参适用该 calc 语法。
- 〔例外与边界 / 做法第 3、4、6 步〕ArkUI 组件链式 constraintSize(value: ConstraintSizeOptions): T 从 API 7 起限制宽高，优先级高于 width、height，数值 minWidth 和 minHeight 使用 vp。父容器尺寸确定且子项在主轴获正权重时，分配忽略该轴的 width 或 height，但保留最小尺寸约束。
- 〔做法第 3 步〕ArkUI 在有界设置区的两层满宽布局中，外层卡片及其内的按钮各用父宽减本层左右边距总和的 calc 宽，再设置该层左右 margin，控件树上两层各自与其所在容器左右留边。
- 〔原因 / 做法第 2、5 步〕ArkUI 组件链式 backgroundColor(value: ResourceColor): T 从 API 7 起给组件区域设背景色，区域包括同节点的 padding。传 Resource 可以引用应用的颜色资源。
- 〔做法第 5 步〕Compose 等半径的 RoundedCornerShape(percent) 先以绘制区域的短边乘该比例求角大小，角尺寸之和超出短边时 CornerBasedShape 会按比例缩减。
- 〔做法第 5 步〕ArkUI 组件链式 borderRadius(value: Length | BorderRadiuses | LocalizedBorderRadiuses): T 的单值形式从 API 7 起接受数值 vp 半径或百分比，百分比按组件宽度计算。只设圆角时，超出组件的子内容是否裁剪由裁剪属性决定。
- 〔做法第 5 步〕ArkUI 组件链式 clip(value: boolean): T 从 API 12 起支持按组件轮廓裁剪超出的子内容，该超出部分也不响应绑定的手势。API 7–11 的 clip(value: boolean | CircleAttribute | EllipseAttribute | PathAttribute | RectAttribute): T 可传 true 获得轮廓裁剪和同样的手势限制。
- 〔例外与边界 / 做法第 6 步〕在 Android 上，Compose 的 statusBarsPadding()、navigationBarsPadding()、systemBarsPadding() 与显式 windowInsetsPadding(insets) 使用同类布局节点，以各边尚未被上级消费的 inset 缩小传给内侧的约束、摆放内侧，并向后代消费对应部分。
- 〔做法第 6 步〕Compose 的 offset(Dp, Dp) 和 offset { IntOffset(...) } 会沿用内侧实测宽高，并在摆放时施加偏移。纵向偏移量叠加在已有布局起点上，布局测量尺寸与原占位尺寸相同。
- 〔例外与边界 / 做法第 6 步〕目标窗口未开启沉浸式布局时，ArkUI 常规流默认排在安全区内。开启窗口沉浸式布局后，可布局区域延伸到包含状态栏和导航区域的窗口范围。
- 〔做法第 6 步〕ArkUI 组件链式 translate(value: TranslateOptions): T 从 API 7 起支持平移，TranslateOptions 的 x、y、z 可选 number | string，数值单位为 vp。改变 y 平移绘制位置，布局测量尺寸与其余节点的排布占位不因平移重算。
