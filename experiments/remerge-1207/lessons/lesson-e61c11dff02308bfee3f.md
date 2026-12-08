<!-- lesson-e61c11dff02308bfee3f · 由 lesson-75f4743dff663f50966b 那组卡重新归并 · 改写库里的 lesson-e4e65a99e545871f96ae -->

# 源 XML 有逐项覆盖、item 布局或绑定分支时，按生效值写控件，字号资源按数值匹配

## 何时使用

迁移或返修引用 XML style、item 布局和 Adapter 绑定的标题栏、文字区、按钮组、日历或列表行，目标用共享组件或命名资源承载视觉属性时。

## 适用情境

页面结构来自 Fragment/Activity 布局、include、item 和绑定分支；源控件可显式覆盖 style 的字号等属性，目标却按共享默认值、资源名称或同类页面近似。也包括弹出菜单行、分组标题和批量操作条只登记了行为，而实际是图文组合或按状态换图、换色。

## 例外与边界

- XML 没另设某项、且绑定代码也没有覆盖时，该项仍取源控件的 style 或生效主题。只有目标资源的实际值、单位与必要的配置变体均等价时才复用它。
- 源 RelativeLayout 有成组 gravity 时保留成组位移；下面单个子项的顶部对齐分支只用于实际锚在父顶的项。

## 原因

源端同一属性可能经历主题、style、控件节点与运行时绑定的覆盖。按资源名或旧模板写目标会错过最终的显式值、单侧几何和变体，继续复制也会扩大偏差。

## 做法

1. 当源控件自身写了与 style 不同的值、item 布局与共享模板不符，或绑定代码另有覆盖而目标沿用统一值时，给当前控件列有效属性。按节点、style/主题、运行时分支定位最终的背景、文本色字号、宽高、圆角、行高、内外间距、状态色与分隔线有无，缺项回对应 include、item 或绑定读取。
2. 独立设置各个控件最终字号：实例和运行时覆盖先于共用默认值。源 sp 用 fp，按 float 资源的实际数值、单位与生效配置选键；仅在现有键全都不对应时建键。同项目中数值相等的声明可以复用，注释与资源实际值一起核对。
3. 行高、圆角、内边距和外边距按当前 item 布局的具体值与边方向写；附属入口按绑定字段控制。源没有分隔线、卡片圆角或入口时，模板中的相应装饰不带入。
4. 源显示区是从上沿向下摆放的内容列时，保留子项顺序及顶部内边距；目标即使给外盒额外高度，内列仍用 justifyContent(FlexAlign.Start)。源 RelativeLayout 中只有某个子项实际锚定顶部而目标是 Row 时，仅该项用 alignSelf(ItemAlign.Start)。
5. 源只有相邻两项之间的一侧 margin 时，目标只保留这侧间隔，或在仅含这两项的 Row 上用等值 space；两端距外层的原 padding 分开保留。
6. 源文本条占满父宽、文字从起边排且没有同轴外边距时，Text 写 width('100%') 与 textAlign(TextAlign.Start)；源文本框经样式和背景解析后的起侧内边距确为 0 时，将目标 TextInput 对应内距设为 0，并保留其他边的源值。
7. 清单覆盖 ImageView、复合图与选中/模式变体的 drawable 和文字颜色。按状态成组映射，随主题切换的字色落实为 base 和 dark 的同名颜色资源；把菜单行、操作栏或新增入口的图文结构与标题色写进规格验收项。
8. 视觉数值能批量比对时，自己写脚本按源节点和目标引用展开单位、取值及边方向，只复查报出的差异。

来源支持：7 张卡 · 5 次迁移 · 5 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 做法第 1、2 步〕Android Theme.obtainStyledAttributes 先用 XML 节点直接值；节点未设时依次用 XML style、构造器默认样式和当前主题基值。defStyleRes 只有 defStyleAttr 为 0 或主题未提供该属性时才用。TextView 先读 textAppearance，再用合并后的具体属性覆盖其中显式设定的值。
- 〔做法第 2 步〕Android TypedValue.applyDimension 对 dp 乘屏幕 density，对 sp 则先按系统字号转换器取 dp 再换 px；没有字号转换器时 sp 使用 scaledDensity。
- 〔做法第 1、2、7 步〕ArkUI Text 的 fontSize(value: number | string | Resource): TextAttribute 自 API 7 提供；number 或无单位长度使用 fp，随系统字体设置与像素密度变化。采用自适应字号时该 fontSize 不生效；字体或色值使用 element 资源时，带颜色模式限定词的同名资源只在颜色模式匹配时参与取值。
- 〔适用情境 / 做法第 3 步〕Android View 的布局 MarginLayoutParams 描述子项外部偏移，整数布局测量通过 measureChildWithMargins 把同轴 margin 纳入已用空间；padding 由 View 解析为组件内容内沿，方向属性随布局方向解析。
- 〔做法第 3、6 步〕ArkUI padding(value: Padding | Length | LocalizedPadding): T 自 API 7 提供，数值以 vp 计，在边框内为内容留白；物理边可分别写入，API 12 起可用 LocalizedPadding 的 start/end，没设 margin 与 padding 时二者都为 0。
- 〔做法第 4 步〕RelativeLayout 的 layout_alignParentTop 在对应子项设定顶边为父 paddingTop 加该子项顶 margin；如果 RelativeLayout 另设成组 gravity，末尾还会平移全部参与 gravity 的子项，指定 ignoreGravity 的除外。
- 〔做法第 4 步〕ColumnAttribute.justifyContent(value: FlexAlign): ColumnAttribute 自 API 8 提供，FlexAlign.Start 使内容在 Column 主轴起点排列。Row 中单个子项的 alignSelf(value: ItemAlign): T 自 API 7 提供，其 ItemAlign.Start 覆盖该项的交叉轴对齐并使其置顶；Flex 有换行时 alignSelf 无效。
- 〔做法第 5 步〕Row 的 RowInterface(options?: RowOptions): RowAttribute 及 RowOptions.space?: string | number 自 API 7 提供，space 只添加相邻子项的主轴间距；API 18 新增可传 RowOptionsV2 的重载。
- 〔做法第 6 步〕ArkUI Text 的 textAlign(value: TextAlign): TextAttribute 自 API 7 提供，TextAlign.Start 控制文本段落在 Text 组件内容盒的水平方向起点，width(value: Length): T 决定盒宽；未设置时普通设备为 Start、穿戴设备为 Center。
- 〔做法第 7 步〕Android TextView 的 drawableStart/End 随布局方向解析；设置相对图时使用逻辑边，targetSdk 小于 17 或应用未声明 supportsRtl=true 的兼容模式只用它们补未设的绝对边。构造之后由 Adapter 调用的 setTextColor 或其他 setter 可覆盖初始化样式。
