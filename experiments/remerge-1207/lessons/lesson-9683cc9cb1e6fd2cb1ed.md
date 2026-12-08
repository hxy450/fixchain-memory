<!-- lesson-9683cc9cb1e6fd2cb1ed · 由 lesson-4e9507a2a793c5583aa8 那组卡重新归并 · 新建 -->

# 定宽父容器内 match_parent 加水平外边距，子项宽度取父内容宽扣去两侧边距

## 何时使用

源 View 在宽度已确定的父容器内用 layout_width=match_parent，目标把这一宽度译成 width('100%')，原水平 margin 仍加在同一项外侧。

## 适用情境

源端占满父内容宽的单列项可以带左右或起止外边距。目标在承载项的 Column 中把宽度和外边距叠加，会挤出父内容区；全宽信息条还可能因为文字盒只按内容收缩而对不齐。

## 例外与边界

- 父行或滚动项沿目标轴由内容定尺寸时，按该行的填充约束处理，百分比基准须先确定。
- 子项还有同一轴上独立占宽的兄弟项时，源契约是占剩余宽，先扣兄弟与间距，或在对等主轴容器中按源余量分配。

## 原因

Android 测量 match_parent 时把父内距与子项外边距从可用尺寸中扣除。ArkUI 百分比尺寸指组件本体，外边距另外计入它的占位。

## 做法

1. 对可用宽度固定、源端 match_parent 的独占行，API 10 起在目标保留左右 margin，并将组件宽写成 .width('calc(100% - <左边距> - <右边距>)')，把占位符换成带 vp 单位的长度。边距为零时用 width('100%')。
2. API 10 以下或行宽本来由外层承担时，在仅承载这一子项的满宽包装层上用左右 padding 表达边缘空白，内层占满包装层的内容宽。源空白应透出父背景时将包装层保持透明，背景与点击绑定在内层。
3. 源是 match_parent 且文字从逻辑起始侧对齐的信息条时，给文字盒填满可用宽，再设 .textAlign(TextAlign.Start)。源端另设输入框文字内边距时，将对应边的有效值写进 TextInput 的 padding，零值也显式承接。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 框架源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 原因 / 做法第 1 步〕Android 采用 ViewGroup.measureChildWithMargins 测量且父宽为 EXACTLY 时，MATCH_PARENT 子项宽使用父测量宽扣掉左右 padding、该项两侧 margin 与 widthUsed 后的非负可用宽。
- 〔标题 / 原因 / 做法第 1 步〕ArkUI API 7 起 width(value: Length): T 支持以父宽为基准的百分比，margin(value: Margin | Length | LocalizedMargin): T 的外边距另外参与占位，带起止语义的 LocalizedMargin 自 API 12 起支持。
- 〔例外与边界 / 做法第 1 步〕ArkUI 的 width(value: Length): T 自 API 10 起接受 calc，表达式的运算符与数值之间需要空格。
- 〔做法第 2、3 步〕ArkUI API 7 起 padding(value: Padding | Length | LocalizedPadding): T 在组件边和内容之间留空间，分边 Padding 可写 left/right，LocalizedPadding 自 API 12 起支持 start/end。
- 〔做法第 3 步〕ArkUI Text API 7 起 textAlign(value: TextAlign): TextAttribute 决定文本在文字盒内的水平段落对齐，TextAlign.Start=0 对齐逻辑首端，该属性不改变 Text 布局宽度。
