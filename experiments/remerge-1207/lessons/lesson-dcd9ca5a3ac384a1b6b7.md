<!-- lesson-dcd9ca5a3ac384a1b6b7 · 由 lesson-21db515a505be4845497 那组卡重新归并 · 改写库里的 lesson-dcd9ca5a3ac384a1b6b7 -->

# 源库或 Dialog 主题决定浮动窗口时，按提供方还原宽度、卡片轮廓、遮罩和内容留白

## 何时使用

规格提取和界面实现时，源码只出现 material-dialogs 的 Builder、MaterialAlertDialogBuilder、AndroidX 偏好对话框或 manifest 中的 Dialog 主题，目标却凭工程色和比例定宽、漏掉投影或填入自造的模板留白。

## 适用情境

自绘共享弹窗、居中的偏好弹窗和 Dialog 主题 Activity 对应的路由页，窗口参数由库、主题和配置决定，内容参数可能由独立模板决定。宽度公式随窗口和方向变化。

## 例外与边界

- 源端显示后明确用 Window.setLayout 或 LayoutParams.width 指定宽度时按该值。源端为 MATCH_PARENT 时目标可用整窗宽。

## 原因

浮动窗口的几何由窗口测量、资源限定和主题提供，内容模板也可以单独提供尺寸。把背景 inset 当成内容留白或借用其他面板宽度会同时改变卡片轮廓和内容位置。

## 做法

1. 源端用库 Builder、偏好框架或浮动 Activity 主题，目标却写 width('100%')、无出处的固定值或同族比例时，先把有效主题、窗口宽度来源和内容模板按依赖坐标写进规格，从 AAR、APK 合并资源或 SDK 取对应配置值，来源缺项或参照条件变化单独登记。
2. material-dialogs 0.9.5.0、0.9.6.0 的默认窗口宽取 min(md_dialog_max_width, 可用窗宽 − 2 × 28dp)，上限普通屏 356dp、sw600dp-v13 为 446dp、sw720dp-v13 为 496dp、sw720dp-land-v13 为 564dp。MaterialAlertDialog 用实际窗口宽（包含有效 windowMinWidthMinor/Major）减对应版本的左右背景 inset，M3 与 MaterialComponents 各自取有效样式。自绘窗口随可用宽和方向重算，复用已按源窗口核验的同族公式。
3. Dialog 主题 Activity 做成居中卡片页时，在窗口最小宽度实际命中且 AppCompat 资源未覆写时，普通竖屏/横屏用 95%/65%，large 用 80%/55%，xlarge 用 72%/45%，再减实际窗口背景 inset。纯 wrap_content 窗口按 ViewRootImpl 优先尝试 config_prefDialogWidth（常规 320dp、large 440dp、sw600dp 580dp，受可用宽和内容测量影响），内容放不下则按源窗口扩大，能取得参照机时以实测核对。
4. Activity 卡片页的 dim 取有效 backgroundDimAmount，点外取 windowCloseOnTouchOutside，允许时使遮罩点击与返回走关闭当前页。windowBackground 指向的形状决定底色与圆角，windowElevation 决定投影。使用成对主题资源。窗口继承未覆写的 AppCompat Dialog 样式时，非手表背景两侧各 16dp，Android API 21 起浮动窗口 elevation 为 16dp，圆角在 API 21 起取 dialogCornerRadius，旧版 drawable 圆角 2dp。
5. material-dialogs 0.9.6.0 的基本消息模板按 md_dialog_basic 与按钮 stub 实现，标题 20sp、正文 16sp、消息滚动区上下各 8dp、横排按钮栏高 48dp，发生纵排时按实际按钮测量。采用该库已解析的非零窗口背景时按 md_bg_corner_radius 画 2dp 圆角，投影与 dim 取实际窗口主题。自定义视图按被选中的模板和传入 padding，保留源真实按钮和分隔线。
6. AndroidX 默认 EditTextPreference 布局的滚动区上下外距各 48dp，消息两侧 24dp、下方 48dp，输入区两侧净外距各 20dp。1.0.0 由父列 24dp 加输入子项 −4dp 构成，1.1.0 起的已核模板直接定义 20dp，1.2.0 和 1.2.1 的输入最小高为 48dp。对话框维持居中，以实际 layout、主题及输入背景决定其余样式。

来源支持：3 张卡 · 迁移数未记录 · 应用数未记录

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 框架源码 android-36.1；平台资源 android-34、36、36.1；material-dialogs 0.9.0.0、0.9.5.0、0.9.6.0、3.3.0；Material 1.4.0、1.12.0、1.14.0；AppCompat 1.0.0、1.8.0；AndroidX Preference 1.0.0、1.1.0、1.2.0、1.2.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 2 步〕material-dialogs 0.9.5.0 与 0.9.6.0 的 DialogInit.init 取显示可用宽，减左右各 28dp，再与 md_dialog_max_width 取小。上限普通 356dp、sw600dp-v13 为 446dp、sw720dp-v13 为 496dp、sw720dp-land-v13 为 564dp，0.9.0.0 未使用该公式、3.3.0 的同名水平边距资源为 32dp。
- 〔做法第 2 步〕MaterialAlertDialogBuilder.create 在主题决定窗口后用 InsetDrawable 包背景，MaterialDialogs.getDialogBackgroundInsets 从有效 MaterialAlertDialog 样式取 start/end 并按布局方向换成左右，Builder 明确指定的 inset 覆盖相应边。
- 〔例外与边界 / 做法第 3 步〕ViewRootImpl.measureHierarchy 仅当窗口的 LayoutParams.width 为 WRAP_CONTENT 且可用宽大于 config_prefDialogWidth 时先尝试该宽，内容过宽再试首选与可用宽的中间值，都放不下则用可用宽测量。平台首选宽常规为 320dp、large 为 440dp、sw600dp 为 580dp。
- 〔做法第 3、4 步〕继承 AppCompat Dialog 且未覆写默认窗口资源时，abc_dialog_min_width_minor/major 普通屏为 95%/65%、large 为 80%/55%、xlarge 为 72%/45%，windowCloseOnTouchOutside 为 true。非手表的 abc_dialog_material_background 每边 inset 为 16dp，Android API 21 起圆角取 dialogCornerRadius、窗口 elevation 取 abc_floating_window_z=16dp，旧版背景使用 2dp 圆角资源。
- 〔做法第 4 步〕在未覆写 backgroundDimAmount 的框架 Material.Light/Material 主题下，该属性为 0.6，浮动窗口是否使下层变暗还受 backgroundDimEnabled 和窗口 FLAG_DIM_BEHIND 控制。
- 〔做法第 5 步〕material-dialogs 0.9.6.0 的 md_dialog_basic 使用 md_title_textsize=20sp、md_content_textsize=16sp 与消息滚动区上下各 8dp，MDRootLayout 用 md_button_height=48dp 布置横排按钮栏，纵排分支测各按钮高度。DialogInit 对解析为非零的背景色创建圆角 2dp 的 GradientDrawable，颜色取显式覆盖、md_background_color 或 colorBackgroundFloating。
- 〔做法第 6 步〕AndroidX Preference 未另设 dialogLayout 时，默认 preference_dialog_edittext 的滚动区上下外距各 48dp，消息所在宽度左右各缩 24dp、下距 48dp，输入净左右外距各 20dp。1.0.0 将 24dp 设在父列、输入设 −4dp，1.1.0 与 1.2.x 已核版改为子项直接设边距，1.2.0 和 1.2.1 还给输入设 minHeight 48dp。
