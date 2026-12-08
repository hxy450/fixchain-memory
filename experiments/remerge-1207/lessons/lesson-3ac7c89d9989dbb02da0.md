<!-- lesson-3ac7c89d9989dbb02da0 · 由 lesson-08b9064f678f1635e647 那组卡重新归并 · 新建 -->

# 源线性容器的起始边或顶部约束迁到 Column/Row 时设在直接父级，嵌套列逐层落实，文字对齐留在文字框内

## 何时使用

把源端纵向 LinearLayout、Compose Column 或已明确起始边锚点的内容宽子项迁入 ArkUI Column，或把源码顶部对齐的横行迁入 ArkUI Row 时

## 适用情境

源容器按默认或显式规则把内容宽子项贴起始边，或把内容高子项贴顶部。目标对应的 Column/Row 省略 alignItems、用了 Center，或者只在父 Stack、内层列、Text 上设置对齐。源端还可能是内容包裹的纵向显示块，目标分了额外高度却把整组排到了底部。

## 例外与边界

- 源码把整组或单个子项明确居中、贴末端、底部或按基线对齐时，保留该层或该子项的实际规则。
- 文字本来用 fillMaxWidth 加 TextAlign.Center 时，保留满宽文字框和框内居中。已经在对应父子层实现同一位置的修饰链直接保留。
- 源端确实要求不同兄弟锚点或运行时几何时，保留相对约束，只有排成顺序流后几何仍相同的子项适用此处的对齐写法。

## 原因

源布局把未指定的对齐交给直接父容器。ArkUI 的 Column、Row 默认在交叉轴居中，内层列的对齐只摆它的孩子，Text 的段落对齐只影响文字框内部。目标额外分配的主轴空间也会放大错误的组对齐。

## 做法

1. 源纵向 LinearLayout 的有效 gravity 为 start 或未设，Compose Column 未传 horizontalAlignment 或传 Start，或改成顺序流的源内容宽子项明确锚在父级 start 时，把目标直接父 Column 写成 .alignItems(HorizontalAlign.Start)。源横行按顶部排布而目标 Row 省略对齐时写 .alignItems(VerticalAlign.Top)。
2. 嵌套线性容器按外层到内层逐层设置，内容宽的内层列本身也按源约束摆放。混合对齐时给有单独约束的直接子项用 .alignSelf() 传 ItemAlign.Start、ItemAlign.Center 或 ItemAlign.End，分别对应交叉轴的起始、居中、末端，Row 中分别对应顶、中、底。
3. 只需复现起始边文字的绘制且允许文字框填满时，可以把 Text 写成 .width('100%').textAlign(TextAlign.Start)。只有 padding 的内容宽文本保留内容宽并执行第 1 步，保留源码单独声明的框内居中和源 padding。
4. 源端纵向包裹块按顺序从顶部排列，目标因 layoutWeight 等有额外高度且已有 justifyContent(End) 时，去掉这项底对齐或写 .justifyContent(FlexAlign.Start)，保留源上内距和子项顺序。
5. 自己写一个脚本按源容器和目标直接父子关系批量核对缺失的 alignItems 或子项覆写，只看报告命中的层。把对齐写在实际代码的所属层后再记录完成。

来源支持：9 张卡 · 7 次迁移 · 6 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1；Compose foundation-layout 1.0.0、1.11.1、1.13.1；androidx.constraintlayout:constraintlayout 2.2.2。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 做法第 1、2、4 步〕Android LinearLayout 没有另设 gravity 时是 START | TOP。纵向布局以容器水平 gravity 摆放子项，子项的 layout_gravity 优先，START 按布局方向解析。纵向主轴缺省从父内容顶部起排。
- 〔做法第 1 步 / 例外与边界〕Android 横向 LinearLayout 的竖直 gravity 缺省为 TOP，子项显式 layout_gravity 可覆写。启用 baselineAligned 且子项提供基线时，顶部或底部排布还可能包含基线偏移。
- 〔标题 / 做法第 1、2、4 步〕Compose Column 未传 horizontalAlignment 和 verticalArrangement 时用 Alignment.Start 和 Arrangement.Top。Row 未传 verticalAlignment 时用 Alignment.Top。子项的作用域对齐修饰可覆写父容器的交叉轴选择。
- 〔标题 / 原因 / 做法第 1、2 步〕ArkUI 全局声明从 API 7 提供 ColumnAttribute.alignItems(value: HorizontalAlign): ColumnAttribute 和 RowAttribute.alignItems(value: VerticalAlign): RowAttribute。未设置时各自默认 Center。Column 的 Start / End 按语言方向取起始 / 末端，Row 的 Top / Bottom 分别取顶部 / 底部。
- 〔做法第 2 步〕ArkUI 全局声明 CommonMethod.alignSelf(value: ItemAlign): T 自 API 7 提供。作为 Column、Row 等支持布局的直接子项时 Start / Center / End 覆写父容器交叉轴对齐，省略或 Auto 时继承父容器。
- 〔做法第 3 步〕ArkUI TextAttribute.textAlign(value: TextAlign): TextAttribute 自 API 7 设置文字段落在本组件内的水平对齐，Start 与 Center 分别取起始边和居中。TextOverflow.MARQUEE 且文本可滚动时 textAlign 不生效。
- 〔做法第 3 步〕ArkUI 全局声明 CommonMethod.width(value: Length): T 自 API 7 提供，API 15 增加 width(widthValue: Length | LayoutPolicy): T。直接父级宽度确定时，width('100%') 取父级提供的宽度基准。
- 〔做法第 4 步〕ArkUI 全局声明 ColumnAttribute.justifyContent(value: FlexAlign): ColumnAttribute 自 API 8 设置 Column 子项的垂直主轴对齐，未设置时默认 Start。源于 layoutWeight 的确定高度仍给 Column 留出主轴可分配的空闲空间。
- 〔适用情境 / 原因 / 做法第 1、2 步〕跨轴有余量且未指定对齐的目标 Column 会把定宽图标、内容宽标题或仅设 padding 的内层列整体居中。只给内层列设 Start 时，内层文本彼此对齐，内层列在外层的位置仍由外层对齐决定。
- 〔做法第 1、4 步〕目标显示列被分配了高于内容的空间时，justifyContent(End) 使表达式和结果集中在列尾。
- 〔做法第 1、2 步 / 例外与边界〕ConstraintLayout 用 layout_constraintStart_toStartOf 连接目标对应起始边。子项取 wrap_content 且只连父起始边时，按该边布置其自然宽；若另有相反方向或兄弟约束，该子项的位置还取决于这些约束。
