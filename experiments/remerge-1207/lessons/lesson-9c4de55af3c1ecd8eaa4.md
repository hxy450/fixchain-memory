<!-- lesson-9c4de55af3c1ecd8eaa4 · 由 lesson-a58ebfe7a4c55b041b14 那组卡重新归并 · 改写库里的 lesson-9c4de55af3c1ecd8eaa4 -->

# 框架 AlertDialog 与 DialogPreference 按实际窗口样式复刻，ListPreference 保留默认取消键

## 何时使用

规格与实现遇到 android.app.AlertDialog.Builder 或 android.preference.DialogPreference 创建的对话框，由主题提供外观、内容槽或按钮。也用于核定各页的共享弹窗、叠放、按钮排序与取消契约。

## 适用情境

源端没写自定义样式，或偏好 XML 只有 ListPreference、EditTextPreference 等声明，目标用系统默认弹窗、Select、bindSheet 或定宽卡片近似。也包括 Theme.Holo 和旧目标 SDK 下的多层对话框。先从实际 Builder 类与继承主题确认提供方。

## 例外与边界

- 项目接受鸿蒙系统版式时可使用目标系统弹窗，仍保留源按钮角色、槽位顺序与取消行为。
- androidx.appcompat.app.AlertDialog 或 MaterialAlertDialogBuilder 由各自库提供布局和样式，以实际依赖版本与父主题的资源取值。Material3 MaterialAlertDialog 有自己的主题布局。
- 应用显式覆写按钮文案、dialogLayout、主题、窗口实际宽度、状态位或外部触摸行为时，应用配置优先。按钮文案设为 @null 时按实际最终显示。

## 原因

偏好控件通过框架生成独立对话框，资源与运行时代码共同决定内容槽、交互和形状。两个平台的同名弹窗也可能把默认按钮放在不同位置。若只转文字或控件名，外壳、窗口约束和默认取消入口会丢失。

## 做法

1. 先识别具体的源 AlertDialog 或偏好子类。源是框架 ListPreference 且按钮未覆写时，写成居中单选对话框，显示标题、已设置的 dialogIcon、选项和本地化 CANCEL。没有确定钮，点选立即关闭，变更监听放行后保存。
2. 沿源主题的 alertDialogTheme 与 alertDialogStyle 解析 layout、标题线、消息、面板 drawable 和按钮条。按实际有无标题、列表、消息、自定义内容和按钮落地间隔及标题换行。未改主题的框架 Theme.Holo 用 22sp 标题、2dp 蓝线和等分按钮，标题和分隔线取 Holo 蓝色资源，面板取对应的深浅主题。平台 Material 的槽位与文字按其自身资源。
3. 窗口契约一并写入宽高、底色、遮罩、覆盖范围、位置和进出场。框架 Material 普通窗宽下，先按 windowMinWidthMinor（竖 95%）或 Major（横 65%）测最小窗宽，再减标准面板两侧各 16dp 内缩。large 档为 80%/55%，xlarge 为 72%/45%，以内容、主题覆写和实测处理超过最小窗宽的情形。整窗叠层作屏幕参照，面板在系统栏之间居中。内容过高时只收缩并滚动内容槽，固定标题和按钮条。
4. 平台 Material 主题且无覆盖时，复刻 60% 黑遮罩和 2dp 圆角，单行标题 20sp Medium。单选行最小高 48dp，标签 18sp，圆环可见直径 20dp、线宽 2dp、选中点直径 10dp，取消钮 14sp Medium，按源 locale 大写。卡底、文字、主题色以及选中与未选中用原主题深浅资源，应用覆写时保留其取值。
5. 按角色对照目标的实际按钮位置。取框架 ok/cancel 在各目标语言的译文建资源，并保留源单选回调、编辑框聚焦和源 inputType 的键盘。要求逐屏一致时用共享自绘对话框承载，调用点只传标题、消息、内容、按钮和行为。用 openCustomDialog 且目标不全屏时按顶部与底部避让之差的一半校正卡片中心，应用负责的状态栏底色使用同一 dim。
6. 把按钮取消、返回和窗外触摸分别落实到源实际允许的路径。三者可用同一取消出口，返回仅关闭最上层。按钮、列表、输入框等已消费的按下拖到窗外松手时，保留源端不取消的行为。目标使用 TOUCH_OUTSIDE 时记住按下是否由面板控件消费，处理完本次触摸再清理。
7. 可叠放的同样式弹窗由整窗宿主共用一层遮罩，依据弹窗栈决定最上层及遮罩是否拦截。规格和代码的默认值有冲突时，回到实际已打开的主题、布局和运行期控件源码核实，列依据与未解差异给编排者。

## 可选检查

- 按源参照分别触发点选、取消键、返回和点外。用从按钮区拖出与直接点外区分触摸取消。横竖屏和短长文案分别核宽度与按钮位置。

来源支持：11 张卡 · 6 次迁移 · 6 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台资源 android-30、android-36；源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 原因 / 例外与边界 / 做法第 1 步 / 做法第 5 步〕框架 DialogPreference.showDialog 以 android.app.AlertDialog.Builder 填入标题、图标、自定义布局或消息及正负按钮，源未覆写的 preference style 通过 dialogPreferenceStyle 定义容器默认。ListPreference 通过 listPreferenceStyle 继承偏好对话框的文案。
- 〔例外与边界 / 做法第 1 步 / 做法第 5 步 / 做法第 6 步〕框架 ListPreference.onPrepareDialogBuilder 调用 setSingleChoiceItems 后移除正按钮。点选自行 dismiss，onDialogClosed 仅在条目有效且 callChangeListener 放行时保存。标准主题下未覆写的负按钮来自 android.R.string.cancel。
- 〔做法第 2 步〕框架 AlertDialog 取实际主题的 alertDialogTheme 与 alertDialogStyle，AlertController 通过布局中的槽位设置内容。有标题且有消息或列表且无自定义内容时会显示 titleDividerNoCustom，标准 Material 为 8dp 标题间隔。DialogTitle 单行溢出时重测为两行并取 textAppearanceMedium。
- 〔做法第 2 步 / 做法第 5 步〕未覆写的 android-30 框架 Theme.Holo 与 Theme.Holo.Light 均为 22sp 蓝色标题和 2dp 同色分隔线，holo_blue_light 为 #FF33B5E5。Holo 横向布局等分负、中、正按钮，面板 drawable 随主题。Material 的横向按钮栏按本地布局方向放中性项、弹性空间、负项、正项。
- 〔做法第 3 步〕在框架浮动对话框最小宽规则未覆写时，DecorView 竖向采用 dialog_min_width_minor、横向采用 dialog_min_width_major。android-30、android-36 的普通值为 95%/65%，large 为 80%/55%，xlarge 为 72%/45%，WRAP_CONTENT 的较宽测量结果仍可超过最小值。
- 〔做法第 3 步 / 做法第 4 步〕框架 Theme.Material 和 Theme.Material.Light 的标准 Dialog 背景由 dialog_background_material 提供，未覆写时四边内缩各 16dp，面板圆角由 dialogCornerRadius 取 2dp，两种主题 backgroundDimAmount 均为 .6。DeviceDefault 的圆角走 config_dialogCornerRadius，android-30 基线为 2dp，android-36 基线为 28dp，设备或主题可覆写。
- 〔做法第 4 步〕在标准 Material 对话框主题且未覆写文字外观时，手机的单行标题为 20sp sans-serif-medium，单选行字体为 18sp、最小高度 48dp，操作按钮为 14sp sans-serif-medium 的全大写外观。主题、字体缩放和内容仍参与实际测量。
- 〔做法第 4 步〕未覆写的 Material 单选行由 listChoiceIndicatorSingle 解析到 btn_radio_material_anim，32dp 的矢量盒里有直径 20dp、笔画 2dp 的可见圆环，选中态内点直径 10dp。control_checkable_material 按选中和启用状态解析 colorControlActivated、colorControlNormal 及 disabledAlpha。
- 〔做法第 4 步〕android-36 标准框架 Material.Light/Material 深浅两支未覆写相应资源时，面板 colorBackgroundFloating 为 #FFFFFFFF/#FF424242，启用态主要文字为 #DE000000/#FFFFFFFF，colorControlNormal 为 60% 黑/70% 白，默认 colorAccent 为 #FF008577/#FF80CBC4。主题覆盖层、应用自设主题值和状态选择器可以改变这些颜色。
- 〔做法第 5 步〕框架 EditTextPreference.showDialog 在显示后请求输入框焦点并设置 softInputMode 可见，具体输入约束取源端 EditText 的 inputType 等属性。
- 〔例外与边界 / 做法第 6 步〕在 android-36.1 中，AlertDialog.Builder.create 对未设 setCancelable(false) 的实例显式打开窗外取消。未显式设置的 Window 读取 windowCloseOnTouchOutside 时，AlertDialog 构造要求读取主题而无 targetSdk 限制，普通 Dialog 的主题读取受 targetSdk 至少 11 的条件限制。Dialog.dispatchTouchEvent 先交给窗内视图处理，再以未消费的窗外事件和可取消状态判断是否取消。
- 〔例外与边界 / 做法第 5 步〕ArkUI AlertDialogParamWithButtons 的 primaryButton 与 secondaryButton 是不同按钮槽，primaryButton 还可在弹窗获焦且未用 Tab 走焦等条件下响应 Enter。自 API 12 的 PromptAction.openCustomDialog(options: promptAction.CustomDialogOptions): Promise<number> 接收自定义面板配置。
- 〔做法第 1 步 / 做法第 3 步 / 做法第 4 步 / 做法第 6 步〕参照机的框架 Material 单选对话框在普通竖屏用整窗暗化和栏间居中，显示可见的取消键，并允许点外屏幕区域和返回键退出。
