# 自绘框架或 Material 对话框时内部排法与行为按库：单选打开即滚到已选项，单选、复选在行首、字号取库行模板，图标与标题同行

## 何时使用

界面实现与规格提取阶段，用自定义弹窗复刻源端 ListPreference、setSingleChoiceItems、setMultiChoiceItems 列表框或带 setIcon 的确认框，决定打开时的滚动位置、行字号与控件、图标、文字相对位置时

## 适用情境

源端对话框由框架、AppCompat 或 Material 库生成（AlertDialog、MaterialAlertDialogBuilder），单选圆点或复选框在哪一侧、图标与标题怎么排、打开时列表停在哪由库布局和对话框主题决定，应用源码里没写；目标用 CustomDialog 或 openCustomDialog 自绘。

## 例外与边界

- 源端传了自定义 adapter 或行布局、用 setCustomTitle，或对话框主题改了列表项布局与标题样式时，按这些布局写

## 原因

对话框内部排法不出现在应用源码里，按印象写会把指示器放到行尾、把图标居中放到标题上方。

## 做法

1. 列表框的单选圆点和复选框放在行首（文字起始侧），文字在其后（AppCompat 的 select_dialog_singlechoice_material 与 Material 的 mtrl_alert_select_dialog_singlechoice 都是 drawableStart）。 行样式也取库行模板、不按正文习惯定字号：框架与 AppCompat 的 select_dialog_singlechoice_material.xml / select_dialog_multichoice_material.xml 为 textAppearanceMedium（18sp）、最小高 48dp、指示器与文字间距 20dp；MaterialAlertDialogBuilder 走 Material 库的 mtrl_alert_select_dialog_*，字号另按它核；应用代码按比例缩小的副行乘这个基准字号。
2. setIcon 加 setTitle 时图标默认与标题同一行、位于起始侧；只有对话框主题是 *.MaterialAlertDialog.Centered 一类、或标题面板样式改为纵向时，才写成图标居中在标题上方。图标尺寸与间距取该主题指向的库布局和样式。
3. 单选框打开时已选项滚入可视区（库调用 ListView.setSelection），没另加 setView 面板时，有标题且列表还能往上滚时上缘、有按钮条且还能往下滚时下缘各画一条 1dp 滚动指示线；目标自绘单选框时有已选项就按它的下标定位（源端复选框打开时停在列表开头，不定位）：List 传 initialIndex；Scroll 没有按下标定位的接口（scrollToIndex 不支持 Scroll），用 initialOffset({ yOffset: 行高×已选下标 })（API 12 起，只在首次布局时生效）。列表放在共享对话框外壳的 Scroll 里时，外壳向内容方开放它的 Scroller（或提供定位入口），否则内容方无法在打开时定位。
4. 规格的对话框外观契约除卡片圆角、底色、宽度、遮罩外，把控件所在侧、图标与标题排法、打开时定位写成确定值并注明库布局出处。

来源支持：4 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 平台资源 android-36；框架源码 AOSP android-16.0.0_r1；appcompat 1.7.1、1.8.0、material 1.13.0（另比对 1.5.0、1.14.0）、preference 1.2.1。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕androidx.appcompat 的 AlertDialog.Builder（ListPreference 的对话框也用它）在 AppCompat、MaterialComponents、Material3 应用主题下默认仍是 AlertDialog.AppCompat(.Light) 样式：标题区 abc_alert_dialog_title_material、单选行 select_dialog_singlechoice_material、多选行 select_dialog_multichoice_material；MaterialAlertDialogBuilder 才经 materialAlertDialogTheme 换成 MaterialAlertDialog.MaterialComponents 或 .Material3，单选、多选行换成 mtrl_alert_select_dialog_singlechoice / multichoice；应用另设 alertDialogStyle、alertDialogTheme 时按所设
- 〔做法第 1 步〕AppCompat 与框架（Theme.Material 系）的单选、多选行都是整行宽的 CheckedTextView，指示器用 android:drawableStart（单选 ?android:attr/listChoiceIndicatorSingle，多选 listChoiceIndicatorMultiple），文字在指示器之后
- 〔做法第 1 步〕Material 库的 mtrl_alert_select_dialog_singlechoice、multichoice 用 app:drawableStartCompat（另带 drawableLeftCompat）放指示器，同样在起始侧
- 〔做法第 1 步〕上述 AppCompat、Material 选项行：最小高度 ?listPreferredItemHeightSmall（48dp），起始内距 20dp、指示器与文字间距 20dp，末端内距 ?dialogPreferredPadding（24dp）；手机与平板横竖屏同值，应用主题另设这两个属性时按应用的
- 〔做法第 1 步〕ArkUI Radio 选中样式从 API 12 起默认是对勾（RadioIndicatorType.TICK）不是圆点，安卓式圆点传 indicatorType: RadioIndicatorType.DOT；组件默认四周带 14px margin
- 〔做法第 1 步〕ArkUI Checkbox 从 API 11 起默认圆形，方框要设 .shape(CheckBoxShape.ROUNDED_SQUARE)；组件默认四周带 14px margin
- 〔做法第 1 步〕ArkUI Radio 的 checkedBackgroundColor、Checkbox 的 selectedColor 默认 sys.color.ohos_id_color_text_primary_activated，未选边框默认 sys.color.ohos_id_color_switch_outline_off，浅色与深色下都取系统资源、不取应用主题色；要跟应用主题走时用 radioStyle、selectedColor、unselectedColor 传应用的颜色资源（base 与 dark 各给值）
- 〔做法第 2 步〕AppCompat 标题区（abc_alert_dialog_title_material）横向排列、纵向居中靠起始：图标 32×32dp、scaleType fitCenter、与标题间距 8dp，左右内距 ?dialogPreferredPadding（24dp）、顶部 18dp（手表限定的布局变体才是图标居中在上）；框架 alert_dialog_title_material 手机上同样排法同值
- 〔做法第 2 步〕应用没有另设标题样式时，MaterialAlertDialogBuilder 在 MaterialComponents 主题默认的覆盖层 ThemeOverlay.MaterialComponents.MaterialAlertDialog 下：标题面板 horizontal，图标 32×32dp、与标题间距 8dp、靠起始纵向居中；左右内距 24dp、顶部 18dp；有列表或正文时标题区与内容间另留 8dp
- 〔做法第 2 步〕应用没有另设标题样式时，MaterialAlertDialogBuilder 在 Material3 主题默认的覆盖层 ThemeOverlay.Material3.MaterialAlertDialog 下：标题面板 horizontal，图标 24×24dp、与标题间距 16dp；左右内距 24dp、顶部 18dp；有列表或正文时标题区与内容间另留 16dp（material 1.5.0、1.13.0、1.14.0 相同）
- 〔做法第 2 步〕覆盖层换成 …MaterialAlertDialog.Centered（MaterialComponents 或 Material3）时标题面板改为 vertical：图标居中在标题上方、标题居中；Material3 版图标 24dp、与标题间距 16dp，MaterialComponents 版图标 32dp、图标与标题间不另设间距；应用没有另设时，库默认的 materialAlertDialogTheme 不带 Centered
- 〔做法第 2 步〕没有 setTitle（或标题为空串）时整个标题面板隐藏，setIcon 给的图标也不显示；有标题没图标时图标位为 GONE
- 〔做法第 3 步〕setSingleChoiceItems 的已选下标大于 -1 时，对话框装好适配器后对它 setItemChecked 并定位（appcompat 用 ListView.setSelection；框架版用 setSelectionFromTop，偏移在手机上是 0dp）；setMultiChoiceItems 不记定位下标，打开时停在列表开头，有已勾项也不滚
- 〔做法第 3 步〕ListView.setSelection 把该项顶边放到列表内容区顶部；它后面的项填不满列表时整体下移到最后一项贴底、上面补出前面的项，全部项总高不足一屏时不滚动
- 〔做法第 3 步〕对话框没有自定义 view 面板时，库给列表（无列表时给正文滚动区）设 scrollIndicators：有标题区才开上缘、有按钮条才开下缘，开着的一侧只在当前还能向那个方向滚时画出
- 〔做法第 3 步〕框架滚动指示线高 1dp，颜色是 #1f000000 按 ?attr/colorForeground 着色（约 12% 不透明）：框架 Theme.Material.Light 以及 AppCompat、Material 的浅色主题下前景为黑（即 #1F000000），框架 Theme.Material 以及它们的深色主题下为白（即 #1FFFFFFF），应用主题另设 android:colorForeground 时以应用的为准；目标侧用 base 与 dark 各给值的颜色资源承载。这是 API 23 起框架画的样子；API 23 以下由对话框布局里的 1dp 视图画，颜色随库布局而异
- 〔做法第 3 步〕应用没有另设列表样式或布局时，AlertDialog 列表声明 android:scrollbars=vertical（滚动时显示滚动条）；ArkUI List 的 scrollBar 从 API 10 起默认 BarState.Auto
- 〔做法第 3 步〕ArkUI List({ initialIndex }) 首次加载从该下标的项开始布局（默认 0；负数或超过最后下标按默认值）；API 14 起在首次布局前调不带动画的 scrollToIndex、scrollEdge 会覆盖它
- 〔做法第 3 步〕Scroller.scrollToIndex 只支持 ArcList、Grid、List、WaterFlow，不支持 Scroll；Scroll.initialOffset({ yOffset })（API 12 起，number 单位 vp）只在首次布局生效
- 〔做法第 3 步〕自绘上下指示线可用 Scroller.isAtEnd()（Scroll、List 等支持）和 currentOffset().yOffset 判断还能否继续滚；List 有懒加载，currentOffset 的总偏移是估算值
- 〔做法第 1 步〕AppCompat 与框架的 select_dialog_singlechoice_material、select_dialog_multichoice_material 行字样是 ?android:attr/textAppearanceMedium（应用没另设时手机、平板上 18sp）；AppCompat 行的文字色是 ?attr/textColorAlertDialogListItem，应用没另设时浅色主题 #DE000000、深色主题 #FFFFFF；目标侧文字色用分深浅色的颜色资源承载
- 〔做法第 1 步〕Material 库的单选、多选行布局 mtrl_alert_select_dialog_singlechoice / multichoice 里不写 textAppearance，字样来自弹窗主题覆盖层的 checkedTextViewStyle（普通列表行 mtrl_alert_select_dialog_item 另取 ?attr/materialAlertDialogBodyTextStyle）。MaterialAlertDialogBuilder 在 MaterialComponents 主题下是 Widget.MaterialComponents.CheckedTextView：?attr/textAppearanceBody1（16sp），文字色为 colorOnSurface 的 60%（默认色板浅色 #99000000、深色 #99FFFFFF）；在 Material3 主题下是 Widget.Material3.CheckedTextView：?attr/textAppearanceBodyLarge（16sp；字样样式里写的行高对 CheckedTextView 不生效），文字色 ?attr/colorOnSurfaceVariant（基线配色浅色 #49454F、深色 #CAC4D0）；应用改了这些主题属性时按应用的；目标侧文字色用分深浅色的颜色资源承载
