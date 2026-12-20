# Row 子项同时有 weight 与 fillMaxHeight 时，layoutWeight 只管主轴，交叉轴另写 height('100%')

## 何时使用

界面实现阶段，把 Compose Row 里带 weight 的子 Column（卡片文字列、内容列）转成 ArkUI 并确定它的宽高时

## 适用情境

源 Row 有确定高度（固定高度，或用 height(IntrinsicSize.Min)、height(IntrinsicSize.Max) 让行高由定高的兄弟决定；Row 没有任何高度约束时，fillMaxHeight 撑到 Row 外层给的最大高度、外层无界时按内容取高，都不是兄弟撑出的高度），子 Column 用 weight(1f) 分配横向余量、用 fillMaxHeight() 占满父行高度，列内再用 verticalArrangement 纵向居中或分散；目标写成 Row 里带 layoutWeight 的 Column。

## 例外与边界

- 父 Row 没有确定高度、高度由这一列的内容撑开时，百分比高度无从落地：先按源端确定父行高度，再让子项撑满

## 原因

layoutWeight 只在主轴上分配尺寸；Row 的子项没设 height、也没设 alignSelf(ItemAlign.Stretch) 时，在交叉轴上按自身内容取高；没设 alignSelf 时按父 Row 的 alignItems 摆放（ArkUI Row 没设 alignItems 时默认 VerticalAlign.Center，竖直居中；Compose Row 没写 verticalAlignment 时默认 Alignment.Top，贴顶）。只写 layoutWeight 时文字列高度等于内容高度，列内的纵向居中或分散失去作用，纵向位置改由父 Row 的对齐决定，和源端占满整行高度后再在列内排布的结果不同。

## 做法

1. 两轴分开落实：weight 写成同值的 layoutWeight，fillMaxHeight 写成 height('100%')（源端父 Row 设了固定高度、目标父 Row 同样设 height 时；源端父 Row 用 height(IntrinsicSize.Min) 或 height(IntrinsicSize.Max) 让行高跟着定高的兄弟时，目标父 Row 不设 height，子项写 alignSelf(ItemAlign.Stretch)，拉伸到 Row 的交叉轴尺寸——父 Row 没设 height 时百分比高度以什么为基数文档没有单独写，总说明写的是参考最近设了固定大小的祖先，不能指望 height('100%') 等于行高；源端父 Row 没有任何高度约束时，fillMaxHeight 撑到 Row 外层给的最大高度，外层高度无界（如纵向滚动列表里）时不起作用、子项按内容取高，目标照这个实际高度写），列内的 verticalArrangement 照写成 justifyContent；写完对照源修饰链逐轴确认，不因写了 layoutWeight 就省掉交叉轴的尺寸约束。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 未用平台资源和框架源码；androidx.compose.foundation:foundation-layout 1.11.2（compose BOM 2026.05.01 对应的版本），另比对 1.0.0（Google Maven 源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 原因 / 做法第 1 步〕layoutWeight(value: number | string)（API 7 起）只在 Row、Column、Flex 里生效，让子组件在父容器主轴方向按权重分配尺寸：父容器尺寸确定时，没设 layoutWeight 或生效值为 0 的子组件先占位，设了大于 0 的子组件按权重占比分主轴剩余空间，分配时忽略子组件本身的 width/height 设置、保留 minWidth/minHeight 约束；默认 0，小于 0 按 0 处理；容器里有子组件设了大于 0 的 layoutWeight 时，所有子组件都不按 flexShrink、flexGrow 布局
- 〔原因〕height(value: Length)（API 7 起）：没设时组件取子组件内容需要的高度，子组件高于父组件时溢出显示到父组件外；单位 vp；传 undefined 时属性不生效，其他异常值恢复成没设时的行为；Row、Column、RelativeContainer 设 'auto' 时自适应子组件；API 15 起另有 height(heightValue: Length | LayoutPolicy) 重载
- 〔原因〕Row 的 alignItems(value: VerticalAlign) 设子组件在竖直方向（Row 的交叉轴）的对齐，没设时默认 VerticalAlign.Center（竖直居中）；VerticalAlign 取 Top = 0、Center = 1、Bottom = 2；Row 没设宽或高时，在该方向上自适应子组件大小
- 〔原因〕Compose Row 调用处没写 verticalAlignment 时默认 Alignment.Top（子项贴顶），没写 horizontalArrangement 时默认 Arrangement.Start；Column 调用处没写 verticalArrangement 时默认 Arrangement.Top，没写 horizontalAlignment 时默认 Alignment.Start；foundation-layout 1.0.0 与 1.11.2 相同
- 〔适用情境 / 做法第 1 步〕Compose Modifier.fillMaxHeight(fraction = 1f)：收到的最大高度有界时，把最小、最大高度都定为 最大高度 × fraction（四舍五入，并限在收到的约束内）；最大高度无界时（如纵向滚动容器里）不改约束，子项按内容取高。Row 给子项（带不带 weight 都一样）的交叉轴约束是最小 0、最大等于 Row 自己收到的最大高度，Row 的高取子项中最高的与收到的最小高度中较大的那个：Row 设了固定 height 时，fillMaxHeight 的子项等于这个高度；Row 设了 height(IntrinsicSize.Min) 或 height(IntrinsicSize.Max) 时，Row 收到的是按子项固有高度算出的定高，fillMaxHeight 的子项撑到这个定高；Row 没有任何高度约束时，fillMaxHeight 的子项撑到 Row 外层给的最大高度，而不是兄弟撑出的高度；foundation-layout 1.0.0 与 1.11.2 相同
- 〔做法第 1 步〕Compose RowScope.weight(weight: Float, fill: Boolean = true)：weight 须大于 0；Row 先量没有 weight 的子项，剩下的宽度按各子项 weight 占比分配；调用处没写 fill 时为 true，子项的最小宽度也设成分到的宽度（占满分到的宽度），fill 为 false 时分到的宽度只作上限；weight 只管主轴（宽），不改子项的交叉轴约束；foundation-layout 1.0.0 与 1.11.2 相同
- 〔做法第 1 步〕ArkUI 百分比尺寸的基数，文档有两处说法：尺寸设置的总说明写「组件尺寸用百分比设置时，参考最近设置了固定大小的祖先节点的尺寸」，height 的参数说明写「设置百分比时，以父容器的高度作为基础值」；线性布局文档「自适应缩放」的示例在设了 height 的 Row 里给子组件同时写 layoutWeight 和 height('100%')；父 Row 没设 height、高度由子组件撑开时 height('100%') 取哪个基数，文档没有单独写
- 〔原因 / 做法第 1 步〕alignSelf(value: ItemAlign)（API 7 起）设子组件在父容器交叉轴的对齐，覆盖父容器的 alignItems；只在 Flex、Column、Row、DynamicLayout、GridRow 里生效，父容器是 Flex 时只在 FlexWrap.NoWrap 下生效；没设时为 ItemAlign.Auto（随父容器的对齐设置）；ItemAlign 取 Auto = 0、Start = 1、Center = 2、End = 3、Stretch = 4、Baseline = 5，其中 Stretch 在 Flex 设了 Wrap 或 WrapReverse 时拉伸到当前行（列）交叉轴最长的元素，其余情况不论元素是否设了尺寸都拉伸到容器尺寸
- 〔做法第 1 步〕height(LayoutPolicy.matchParent)（API 15 起）让组件等于父组件内容区，不含 padding、border 和 safeAreaPadding；API 15 起只有 Row、Column 的 width、height 支持 LayoutPolicy（其他组件设了等于没设宽高），API 20 起所有基础组件都支持；LayoutPolicy.wrapContent、fixAtIdealSize 自 API 20 起；容器设 wrapContent、子组件设 matchParent（含只一边设）时，容器先由确定大小的子组件撑大，matchParent 的子组件再匹配容器大小，没有确定大小的子组件时两者都为 0；同时设了 constraintSize 时 constraintSize 优先；Row、Column、Flex 主轴尺寸自适应子组件、子组件只在交叉轴设 matchParent 时，API 26.0.0 之前该子组件不参与主轴尺寸测量，API 26.0.0 起参与（超出本机 SDK 的 API 23），交叉轴方向同理
- 〔做法第 1 步〕Column 的 justifyContent(value: FlexAlign)（API 8 起）设子组件在竖直方向（Column 的主轴）的排列，没设时默认 FlexAlign.Start；FlexAlign 取 Start、Center、End、SpaceBetween（首尾贴边、相邻等距）、SpaceAround（相邻等距，首尾到边为相邻间距的一半）、SpaceEvenly（相邻与首尾到边都等距）；子组件没设 flexShrink 时默认不压缩，子组件主轴尺寸之和超过 Column 时 Center、End 失效；取 SpaceBetween、SpaceAround、SpaceEvenly 时 Column 的 space 不生效；Column 的 alignItems(value: HorizontalAlign) 没设时默认 HorizontalAlign.Center
