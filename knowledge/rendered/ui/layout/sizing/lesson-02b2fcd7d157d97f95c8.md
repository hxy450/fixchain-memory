# LinearLayout 以 gravity=center 摆放的 wrap_content 子项组转成 Row 时保留居中与按内容定宽，不给中间输入框 layoutWeight(1) 拉满

## 何时使用

界面实现阶段，把数量步进器（减号、数量框、加号）一类居中的 wrap_content 子项组翻译成 ArkUI Row 时；把 Compose 居中 Column 里按内容测量的分段按钮行或按钮组转成 ArkUI Row 时

## 适用情境

源端 LinearLayout 设 gravity=center 与固定外边距，子项是 wrap_content 的按钮与 EditText；控件可能叠在带装饰的背景图（票券存根、竖虚线）上。也包括 Compose 源端把未写 fillMaxWidth 的 MultiChoiceSegmentedButtonRow、SingleChoiceSegmentedButtonRow 或按钮 Row 放在 horizontalAlignment = Alignment.CenterHorizontally 的 Column 里，调用处没给各段写 weight；目标准备给 Row 写 width('100%')、给各段 layoutWeight(1)。

## 例外与边界

- 只针对源端子项都是 wrap_content 的情形；源端中间项本来就是 layout_width=0dp 加 layout_weight，或 match_parent 撑满时，目标给它 layoutWeight(1) 是对的，保留，不改成按内容定宽。
- Compose 源端给分段按钮行或按钮 Row 写了 fillMaxWidth 或其他宽度修饰符时，按源端的修饰符定宽（fillMaxWidth 即撑满父宽），不改成按内容测量。

## 原因

给中间输入框 layoutWeight(1) 会把它拉满剩余宽度，两侧按钮被推到容器边缘，可能压住背景装饰；源端的居中与按内容定宽是需要同时保留的两条约束。来源中步进器把居中组改成拉伸，减号正好落在票券竖虚线上。

## 做法

1. Row 用 justifyContent(FlexAlign.Center)，子项按内容定宽（数量框按位数定宽），不给中间项 layoutWeight(1)。Compose 源端的组按内容测量时，Row 不写 width('100%')，由父 Column 的 alignItems(HorizontalAlign.Center) 居中，各段不加 layoutWeight(1) 去分父宽，组宽由各段文案、选中标记与段内留白决定：源端是 Material3 SingleChoiceSegmentedButtonRow 或 MultiChoiceSegmentedButtonRow 时各段等宽，每段取最宽那一段的内容宽，且不小于 58dp（源端没另传 contentPadding、icon 时，一段的内容宽是左右各 12dp 内边距加 18dp 图标位、8dp 间距与文案宽，未选中段不显示勾号也照算图标位；较短一段的内容在段内居中），目标给各段设同一宽度，不让各段按各自文案定宽；源端是普通按钮 Row 时，各按钮按各自内容定宽。
2. 控件叠在装饰背景图上时，先确定装饰在图中的相对位置，再按比例留出安全区。

## 可选检查

- 在选中、未选中与最长数值状态下对照源端截图，确认没有压住装饰。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 android-36.1 的源码；androidx.compose.material3:material3 1.1.2、androidx.compose.material3:material3-android 1.2.0、1.3.0、1.4.0、1.5.0-rc01、1.5.0 源码包（SegmentedButton、Button）；androidx.compose.foundation:foundation-layout-android 1.12.0 源码包（RowColumnImpl、RowColumnMeasurePolicy、Intrinsic）；复核另读 material3-android 1.3.1、1.3.2、1.4.0-alpha01 源码包（SegmentedButton 的内边距与 contentPadding 参数）；返工另读 material3-android 1.3.0、1.3.2、1.4.0-alpha01、1.4.0、1.5.0-alpha20、1.5.0-alpha21、1.5.0-rc01、1.5.0 源码包（ButtonDefaults.MinHeight、ComposeMaterial3Flags、PrecisionPointer）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 2 步〕padding 默认 0、单位 vp；设百分比时上下左右内边距都以父容器的 width 为基础值
- 〔适用情境〕安卓 LinearLayout 的 gravity 不写时为 Gravity.START | Gravity.TOP
- 〔做法第 1 步〕Row 的 justifyContent 不设时为 FlexAlign.Start；子组件不设 flexShrink 时默认不压缩，子组件主轴尺寸之和超过容器时，FlexAlign.Center、FlexAlign.End 的起始位置和 FlexAlign.Start 一致
- 〔做法第 1 步〕Row 的 alignItems 不设时为 VerticalAlign.Center
- 〔适用情境 / 做法第 1 步〕material3 1.2.0 到 1.5.0 的 SingleChoiceSegmentedButtonRow、MultiChoiceSegmentedButtonRow 是一个 Row：调用处传进的 modifier 后面接 defaultMinSize(minHeight = 40dp) 和 width(IntrinsicSize.Min)，横向排列为 Arrangement.spacedBy(-space)，space 参数没传时为 SegmentedButtonDefaults.BorderWidth 1dp（相邻两段的边框重叠这么宽，调用处另传 space 时按传的）；组件内部给每个 SegmentedButton 加 weight(1f) 和 defaultMinSize(minWidth = ButtonDefaults.MinWidth 58dp, minHeight = ButtonDefaults.MinHeight 40dp)（1.5.0 的 ButtonDefaults.MinHeight 另有一支：应用没有另设 ComposeMaterial3Flags.isPrecisionPointerComponentSizingEnabled 时它为 false，MinHeight 就是 40dp；应用把它设为 true、且设备同时接着键盘和鼠标时为 36dp；1.5.0-alpha20、1.5.0-alpha21、1.5.0-rc01 相同，更早的 1.5.0 预发布版未核）。调用处不给 Row 写宽度时，Row 宽取最小固有宽度：带权重的子项按各段最小固有宽度里最大的那个乘以段数计入（再减去重叠），布局时各段按相同权重平分这一宽度，所以各段等宽，每段宽等于最宽那一段的内容宽，且不小于 58dp；material3 1.1.2 及更早没有这两个组件
- 〔做法第 1 步〕material3 1.2.0 到 1.5.0 的 SegmentedButton 每段内容是一个内容居中的 Box，左右内边距 12dp（1.2.0 到 1.3.2 固定为 ButtonDefaults.TextButtonContentPadding；1.4.0 起（1.4.0 的预发布版自 1.4.0-alpha01 起已有）是 SegmentedButton 的 contentPadding 参数，没传时为 SegmentedButtonDefaults.ContentPadding，左右同为 12dp，调用处另传时按传的），里面是图标位和文案：宽为图标位（18dp，图标更宽时取图标宽）加 8dp 间距加文案宽；调用处不传 icon 时未选中段不显示勾号，图标位的宽度照样计入，文案移到这块宽度的正中
- 〔例外与边界〕调用处给 SegmentedButtonRow 传 Modifier.fillMaxWidth() 时，它排在组件内的 width(IntrinsicSize.Min) 之前；Modifier.width(IntrinsicSize.Min) 会把算出的固有宽度收进进来的约束（enforceIncoming 为 true），所以组宽等于父宽，各段按 weight(1f) 平分
- 〔做法第 1 步〕Row（Row(options?: RowOptions) 首段 @since 7）未设置宽度或高度时，在主轴或交叉轴方向上自适应子组件大小
- 〔做法第 1 步〕Column 的 alignItems(value: HorizontalAlign)（首段 @since 7）不设时为 HorizontalAlign.Center；Column 未设置宽度或高度时，在对应方向上自适应子组件大小
- 〔做法第 1 步〕layoutWeight(value: number | string): T（首段 @since 7）只在 Row、Column、Flex 里生效，默认 0：父容器尺寸确定时，没设 layoutWeight 的子组件先占位，设了大于 0 的从主轴剩余空间按权重分尺寸，分配时忽略子组件自己的 width/height、保留 minWidth/minHeight 约束；容器里有子组件 layoutWeight 大于 0 时，所有子组件不再按 flexShrink、flexGrow 布局
- 〔适用情境〕ArkUI Row 设 width('100%')、各段都设 layoutWeight(1) 时，设备截图上各段平分整行、铺到内容区边缘；同一界面的 Android 源端（MultiChoiceSegmentedButtonRow 不写 fillMaxWidth，放在 CenterHorizontally 的 Column 里）是内容区内居中的窄幅组合
