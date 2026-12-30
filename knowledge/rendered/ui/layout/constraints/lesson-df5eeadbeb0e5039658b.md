# 源行内文字相对整行居中、图标靠起始叠放时：文字占满整行对称留白，不在图标右侧剩余宽度里居中

## 何时使用

界面实现阶段，编写图标加文字的菜单行、选项行，确定文字对齐与图标摆放方式时

## 适用情境

item 布局里文字 gravity=center 且起止两侧相对整行对称约束（不是约束在图标末端之后），图标靠起始放在同一行内；适配器代码可能给带图标的行另设对称的左右边距。目标准备用 Row 放图标加 layoutWeight(1) 的 Text。

## 例外与边界

- 源端文字的起边约束在图标末端（只在剩余宽度里居中）或文字起始对齐时，按 Row 加 layoutWeight(1) 写
- 源控件是带 app:icon 的 MaterialButton 时按其库内排法处理，不套本条

## 原因

layoutWeight 的剩余区从图标之后开始，居中点比整行中心偏向末端约半个图标占位。

## 做法

1. 文字占满整行并在左右写相等的 padding 后 textAlign(TextAlign.Center)，图标用 Stack 或 RelativeContainer 靠起始叠放，不进入文字的主轴分配；左右边距取源布局及适配器代码给该类行设的值。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1；constraintlayout 2.1.4、2.2.1；material 1.12.0、1.14.0。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕布局、style 和代码都没设 gravity 时 TextView 的 gravity 是 Gravity.TOP | Gravity.START；布局或 style 设 android:gravity="center"（CENTER_VERTICAL | CENTER_HORIZONTAL）时，文字在扣掉左右 padding 和左右 compound drawable 占位后的区域里逐行居中
- 〔适用情境〕ConstraintLayout 里子 View 起止两侧同时约束且没另设 layout_constraintHorizontal_bias 时居中（默认 bias 0.5）：宽写 0dp（MATCH_CONSTRAINT）时占满两约束间扣掉 margin 后的空间，写 wrap_content 时按内容宽居中且没另设时不受约束限宽（要限宽须设 app:layout_constrainedWidth="true"）；两侧锚在 parent 且 margin 相等时该 View 的中心即父容器中心（文字另有 gravity 水平居中时文字中心也在此），叠放的其他 View 不参与这段计算
- 〔原因〕ArkUI Row 里不带 layoutWeight 的子组件先占位，带 layoutWeight 的 Text 只拿主轴剩余空间：textAlign(TextAlign.Center) 是在这块剩余区域里居中，Row 左右留白相等、起始侧放了图标时，文字中心比整行中心向末端偏（图标宽 + 间距）的一半
- 〔做法第 1 步〕Text 的 textAlign(value: TextAlign) 默认 TextAlign.Start（穿戴设备默认 TextAlign.Center），文本段落宽度占满 Text 组件宽度；Text 不设宽度时组件宽度取内容所需宽度
- 〔做法第 1 步〕padding(value: Padding | Length | LocalizedPadding) 算在组件区域之内：内容区是 width 减去 border 和 padding，width('100%') 加左右相等的 padding 时内容区中心仍是组件中心；默认 0，数值单位 vp，写百分比时以父容器 width 为基础
- 〔做法第 1 步〕margin 在组件区域之外：组件布局边界等于组件区域加 margin；width 写百分比时以父容器宽度为基础，不会先扣掉自身 margin，width('100%') 再加左右 margin 时布局边界比父容器宽
- 〔做法第 1 步〕Stack 的 alignContent(value: Alignment) 默认 Alignment.Center（全部子组件居中叠放），Alignment.Start 是起始端、纵向居中；后声明的子组件盖在先声明的上面
- 〔做法第 1 步〕RelativeContainer 不设 width、height 时该方向表现与设 100% 相同（撑满父容器）；自 API 11 起可设 "auto" 按子组件自适应，但某方向有子组件以容器为锚点时该方向的 "auto" 不生效
- 〔做法第 1 步〕RelativeContainer 子组件用 alignRules(alignRule: LocalizedAlignRuleOptions)（自 API 12）定位：水平键 start、middle、end 取 {anchor: string, align: HorizontalAlign}，垂直键 top、center、bottom 取 {anchor: string, align: VerticalAlign}，容器的锚点名是 '__container__'；子组件的 margin 在这里是到该方向锚点的距离，没设锚点的方向 margin 不生效
- 〔例外与边界〕MaterialButton 的布局和 style 没另设 app:iconGravity 时取 start（1.12.0、1.14.0）：图标作为起始侧 compound drawable，按钮 gravity 保持居中时文字在图标之外的剩余区域里居中，左右 padding 相等时文字中心比按钮中心向末端偏（图标宽 + iconPadding）的一半；设 textStart 时只是把图标移到紧挨文字处，使图标加文字整体居中
