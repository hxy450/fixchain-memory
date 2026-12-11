# 框架对话框迁共享卡片时，按槽位定间隔和限高，按原窗口定遮罩、中心与点外取消

ID：`lesson-eb694f960d88d46be63c` · 版本：14

[本主题](index.md)

## 何时使用

源 AlertDialog、DialogPreference、MaterialAlertDialog 或对话框主题 Activity 有实际窗级样式，目标共享卡片把 setView 当消息加垫片、让负按钮离开尾侧按钮簇、让长内容撑出窗口，或只设置 Center、maskColor 和无条件点外关闭。源 ListPreference 未显式建 Builder、间隔初始 gone、DialogTitle 初始单行、按钮只有最小高或不同页同款漏投影时也适用。

## 适用情境

用于规格与共享居中弹窗实现，涵盖消息、自定义内容、单选、多选、输入和滚动 setView。按实际框架 Holo、框架 Material、Material3 库和应用覆写分支。规格分别定系统返回、点窗外、负按钮的关闭层和回调。普通 Dialog、MaterialDialog、使用 Dialog 主题的 Activity 分别按它们实际使用的窗口和 Builder 分支交付。

## 例外与边界

- 显式主题、内容、窗口背景、inset、dim、按钮或取消监听优先。旋转、尺寸与设备限定按有效配置，源 BottomSheetDialog 走其原有形态。目标已等效时沿用。
- 源不同窗口或层间暗化有可见差异时保留实测层级。竖排、局部 RTL、按钮条宽度和颜色有覆写时沿生效资源，已等效外观和操作直接沿用。
- 设置 statusBarColor 的分支只用于支持该配置的主窗口。目标实际遮罩已盖住应变暗的底色、源状态栏未暗化或既有弹窗已经按同一可用区居中时，沿用相应画法与位置。不透明底色乘法只用于纯黑遮罩。

## 原因

窗体样式决定几何、字阶和取消规则。Column 的交叉轴对齐决定子盒位置，而 textAlign 与 justifyContent 只在盒内对齐，按内容收缩的盒会继续留在卡片中线。框架在偏好点击时才装配内容和负按钮，源 XML 省略文案不会让已默认生成的取消入口消失。AlertController 的布局资源决定槽位，分区 drawable 决定标题、内容和按钮的覆盖，窗口暗化由有效 dim 控制。只有标题上底会透出下层画面，重复叠加 dim 会使背景过暗。返回依赖有效 cancelable 和拦截逻辑，窗外还取决于有效窗外开关。只接返回会让允许点外取消的顶层一直留在屏幕上。AlertController 会按实际槽位重设间隔，DialogTitle 会在初测省略时重测。静态属性直译会让标题贴住内容、长标题截断，或使共用外形在不同窗口不一致。

## 做法

1. 先按 Builder 包名及弹窗 Context 的 alertDialogTheme、alertDialogStyle、实际 layout 与 buttonPanel 识别标题、消息/列表、AlertDialog.Builder.setView 与按钮槽。规格记录各槽运行时显隐和最终测量、可用区域和限高、遮罩浓度及覆盖、居中参照、动效、返回与点外各自的回调和消费条件。ListPreference 的装配槽与 ListView setView 仍用真实居中内容，MaterialDialog、Dialog 主题 Activity 按实际库与窗口父链取同类值，未命中配置的值留待确定。已有等效系统框时复用，否则共用还原了这些条件的模态卡片。
2. 命中标准 alert_dialog_holo 且没有按钮栏覆写时，LTR 按负、中、正的有效槽排列，保留文案大小写。可见槽按源等权布局，源双键等分时各半，单键占满源行时填满，非等宽内容用源实得盒。标题 22sp、#FF33B5E5 及 2dp 同色线，标准消息 18sp，按钮 14sp。标题、内容、按钮连同容器铺实际浅深 9-patch，暗色主体 #FF282828、Light #FFF5F5F5。默认初始按下叠层暗 #40CCCCCC、浅 #33999999，长按取原状态素材。按参考给分隔、最小高和各区边界。
3. DialogPreference 的标题、消息和自定义文案直接传给同一壳。EditTextPreference 用实际 preference_dialog_edittext 的内容、消息字阶、背景与内距。保留源正负按钮，仅正向听取校验并保存输入原串。源打开即编辑时，字段上树后在 Stage API 12 起用当前 UIContext 的 getFocusController().requestFocus 与输入框 ID 请求焦点，再用 enableKeyboardOnFocus(true) 保证非单击获焦能拉键盘，纯数字分支用 InputType.Number，带符号或小数时保留实际限制。框架 ListPreference 移除正按钮，保留实得负按钮（省略时取当前语言的平台 cancel，显式空值时随源隐藏）。点击单选行即关闭，变更监听接受才提交，负按钮、点外和返回按各自取消规则关闭且不提交。Holo 单选行用 select_dialog_singlechoice_holo 的 48dp 最小高、18sp 、两侧 16dp 及浅深选中资源。Material 按参考落实框架单选行和圆环。MultiSelectListPreference 用源暂存选择，只有正向确认才提交。AndroidX 的 ListPreferenceDialogFragmentCompat、MultiSelectListPreferenceDialogFragmentCompat 和 EditTextPreferenceDialogFragmentCompat 也由 AlertDialog.Builder 承载。AndroidX 1.0.0 或 1.2.1 的未覆写 preference_dialog_edittext 保留滚动容器上下各 48vp、输入两侧各 20vp、最小高 48vp。有消息时按实际显隐保留其两侧各 24vp 和下距 48vp。
4. 框架 Material 的普通手持样式未覆写时，标题 20fp Medium 靠 start，按钮 14fp Medium，绑定有效浅深主题的 colorAccent 与 textAllCaps。自绘居中 Column 给标题和消息 Text、按钮 Row 可用内宽，文字用 textAlign(TextAlign.Start)，按钮用 justifyContent(FlexAlign.End)。也可让 Column 用 alignItems(HorizontalAlign.Start) 并单独撑满按钮条。标准手持 Material 标题按实际可用宽测源 20sp 对应的单行。发生省略时，取有效 textAppearanceMedium（普通手持未覆写为 18sp）对应的字号，重测至多两行并保留原字重与前景。
5. 当前 Material 按钮布局够宽时按中性、负、正的有效槽顺序，LTR 双按钮负左正右，允许堆叠且不足宽时反序竖排靠 end。源未启用 supportsRtl 且固定 LTR 时，外壳和 Row 都设 direction(Direction.Ltr)，Column 纵向主轴不变。按参考和实际主题处理 Material/Material3 窗外形，Material3 默认用 colorSurfaceContainerHigh、28dp 圆角、#52000000 dim，保留有效投影。MaterialDialog 的正、负、中性按钮只按源实际创建结果显示，省略或隐藏的槽位按该库分支处理。删除等动作只从原确认回调提交。com.afollestad.material-dialogs:core 0.9.6.0 默认窗口设宽 min(356vp, 当前可用宽−56vp) 及内容上限 当前可用高−104vp，旋转或窗口约束改变后重算，源有生效资源限定则用该配置。标准消息布局按标题 20fp、正文 16fp、正文字色取有效 textColorSecondary 的浅深值、正文上下各 8vp 及左右各 24vp、按钮盒 48vp 高和 2vp 圆角还原。只有源滚动状态出现分隔线时画 1vp 分隔，绑定源当前浅深或覆写色，窗口有效暗化和投影由实际主题承载。同版标准消息未设 contentLineSpacing 时相邻基线采用源自然字体行距的 1.2 倍。Stage API 22 起可用 lineHeightMultiple(1.2) 并核首末边界。若自然度量不同则按源实得基线间距定位，API 20 起可用 lineSpacing(LengthMetrics.vp(实际正差), { onlyBetweenLines: true })，较低版本按实得基线排版。Builder 覆写时用实际倍数。标准 Material 水平条用 [中性][伸缩空白][负][正]，省略未定义按钮，负与正留在同一逻辑尾簇。按 Widget.Material.Button.ButtonBar.AlertDialog 的生效背景 inset 与文字内距定按钮盒，不用只写最小宽的裸 Text。
6. 用源窗外宽减左右 inset 得卡宽。没有固定宽度时以 windowMinWidthMinor、windowMinWidthMajor 计算 minWidth，按实际配置应用上下限。框架 Material 的普通消息 contentPanel 最小高 48vp，按钮间距取有效布局。ScrollView 等长内容迁成 Scroll 时，从安全可用高扣未计入的 inset、固定标题、操作、内距与分隔线，把剩余高写入 constraintSize.maxHeight，标题与操作留在滚动区外。已铺满且尺寸确定的实际页面 Stack 中，卡片按源实得外宽减 inset。仅在对应竖屏手机源外窗确实测成可用宽 95% 时，用该有界窗口宽的 95% 减左右各 16vp（或 95% 外盒加两侧内距）。其余配置用实际外宽规则。AppCompat/Material 窗的 95%（minor）／65%（major）仅在这些最小宽值实际命中并决定源外宽时作计算，再扣有效两侧背景 inset。Dialog 主题 Activity 实际走 wrap_content 时，先用参考中的 config_prefDialogWidth 作首轮上限。宽不够并返回 TOO_SMALL 时再试首轮上限和可用宽的均值，再不够才试全可用宽。首轮内容刚好占满且主题无其它约束时得到 min(首轮上限, 可用宽)，实际更窄时用实测宽。普通手持 Material 标准布局有标题、消息或列表且无 customPanel 时，在标题下放 titleDividerNoCustom 的 8vp 间隔。setView 启用 customPanel 时由实际标题槽决定，标准布局没有这段间隔。无标题或无按钮时显示仍可见内容槽里的相应 textSpacerNoTitle 或 textSpacerNoButtons，按钮盒按实测高或完整度量和 fontScale 输出。只有标题和无消息/列表的普通 Material setView 走 customPanel 并隐藏 contentPanel，其 Space 不计入自定义区。有实际自定义内距时照 setView 的传参。长自定义输入以可用窗高扣实际上下背景 inset 得卡上限，再扣固定标题、按钮、分隔和内距得到输入区上限，分别以 constraintSize.maxHeight 约束两者，让该 TextArea 或原可滚动内容内部滚动。
7. 用居中模态自绘遮罩或 CustomDialog，API 12 起也可从实际 UIContext 的 PromptAction.openCustomDialog 承载。maskColor 或自绘遮罩用有效 dim 的黑色 alpha（默认 Holo 浅深同为 0.60，即 #99000000），禁用时透明。源同宿主叠放且实测底页只暗一次时，宿主在整组面板下只画一层，面板自身只画框体。源按系统栏之间居中而目标按全窗居中时 offset 纵移 (上避让 − 下避让) / 2。自绘模态的遮罩拦住下层，顶层卡片接收操作。源确实独立覆盖工具栏及当前内容时使用同宿主 UIContext 的 openCustomDialog 等独立居中模态，或具备等效返回、点外和全窗覆盖的承载。源 Dialog 主题 Activity 若由导航页承载，用实际全窗遮罩及透明周边承接同一取消语义。同款 Material 框体从有效 windowElevation 取投影，未覆写的普通手持平台浮窗取 16dp。按当前密度换算并校准阴影范围，共用件承接同款窗口的标题、按钮和投影。源不透明状态栏背景确被黑色 dim 压暗、目标页面保留系统栏避让且该栏在遮罩之外时，在支持系统栏属性的全屏或最大化主窗口，用 onWillAppear/onWillDisappear 配对维护需染色的顶层实例。按基底 RGB×(1−有效 dim) 经 setWindowSystemBarProperties 更新 statusBarColor，图标属性照有效源分支，最后一个关闭后恢复基底。主窗口用 getWindowAvoidArea 和 avoidAreaChange 维护 TYPE_SYSTEM.topRect.height 及两个底部避让矩形的高度（TYPE_SYSTEM 与 TYPE_NAVIGATION_INDICATOR），底部同边时取较大值。仅目标本来以整窗 Center 时才将差值换成显式 vp 后写入 offset.dy，已开的 ComponentContent 弹窗可用 updateCustomDialog 更新位置。
8. 规格按调用顺序算取消：框架 Builder 的 cancelable 缺省为 true，create 在该值为 true 时同时开启点外。设为 false 的两个取消入口都关闭，后续显式调用按先后覆盖。普通 Dialog 若无显式窗外设置，按实际主题父链的 windowCloseOnTouchOutside 与 targetSdk 门槛，常规 targetSdk ≥11 的手持 Holo 浅深对话窗默认 true。setCanceledOnTouchOutside(true) 会同时开启 cancelable，之后再设 setCancelable(false) 会挡返回和窗外。只把窗外设 false 时按有效 cancelable 处理返回，显式键监听先于默认。原生目标用 autoCancel 落窗外，用 onWillDismiss 分原因和实际拦截。页内遮罩可取消时与返回共用仅关闭最上层的处理并触发对应取消回调，禁止时拦外触且保留顶层，内部点击留给顶层。确认、取消和单纯 dismiss 各走源路径。Holo 未覆写时按参考绑定进退 transition，其余沿源动画。派工中单个弹窗的裁决按该实例应用，其它实例继续按各自调用和有效主题。Android 允许窗外取消且当前触摸序列已由按钮、列表、输入或其他实际消费区接管时，拖出再抬手仍应保留对话框。未消费的抬起越过源窗外判定边界时按源取消，窗口收到 ACTION_OUTSIDE 也走窗外路径。目标实测按抬起点发出 TOUCH_OUTSIDE 时，在对应消费区的 onTouch 用触点 ID 登记 Down 来源，Up/Cancel 待同次关闭判定结束再清除。onWillDismiss 仅对允许的 TOUCH_OUTSIDE 和 PRESS_BACK 调用 action.dismiss() 并走对应回调。

## 可选检查

- 核短内容自然高、长内容滚动的末尾、固定标题和操作，以及源有效方向下的按钮顺序、大小写、返回与遮罩关闭。
- 源固定 LTR 时在 RTL 系统语言下核实际按钮条，包含没有相应译文而回落基础文案的情形。
- 同一源主题分别量一键、双键及遮罩叠放，检查非标题区底色、分隔、按下态与最上层操作。
- 同一叠窗分别按返回和点面板外部，逐次核层数与剩余界面。再核点面板内部和源显式禁止窗外取消的分支。
- 同一源主题分别比消息／列表／setView 三种，含无标题或无按钮、长标题两行及实高，核复用页中卡片投影和标题间隔一致。
- 确认与取消各打开一次自定义表单，核按钮尾簇、首焦是否按源契约、标题下无额外垫片、长文本只在可编辑区滚动。
- 量打开与关闭时状态栏背景和图标、卡片上下边界，并在窗口或导航方式变化时复量。从消费区、未消费区及遮罩分别起手，核拖出和返回行为。

来源支持：19 张卡 · 已知 7 次迁移（部分未记录） · 已知 7 个应用（部分未记录）

## 来源（按需复核）

- [case-20015832edaeb45f53bb](../../../store/cases/case-20015832edaeb45f53bb/c5b354b6bb37ff1dccf5f009e901cc7aa26ff2d922b0dd77dda899f9632e66a4.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`c5b354b6bb37ff1dccf5f009e901cc7aa26ff2d922b0dd77dda899f9632e66a4`
- [case-21e1e83afaa8d814dc37](../../../store/cases/case-21e1e83afaa8d814dc37/ca414833340bf1b9bc1cc58bf84fee86761e2d34439da34c71d729729161668a.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`ca414833340bf1b9bc1cc58bf84fee86761e2d34439da34c71d729729161668a`
- [case-48eaca54675fe3fdc6e9](../../../store/cases/case-48eaca54675fe3fdc6e9/9283fa6e90e778a2dc6c106a56b9aebd6325101a62f315b2d72098adbd765c93.json) · 结论：diagnosis, recommendation:4
  卡片版本：`9283fa6e90e778a2dc6c106a56b9aebd6325101a62f315b2d72098adbd765c93`
- [case-5056fd5bebd86cb55f92](../../../store/cases/case-5056fd5bebd86cb55f92/9f7f4eea6d10982480411eb8944ad17142de59175bbc8279e080883f95919c6b.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:5
  卡片版本：`9f7f4eea6d10982480411eb8944ad17142de59175bbc8279e080883f95919c6b`
- [case-5b8257f101e304280326](../../../store/cases/case-5b8257f101e304280326/164d1cbeb11290a96f31f9f35177938c28226a4ec54c8365397e5da180b2ec6a.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`164d1cbeb11290a96f31f9f35177938c28226a4ec54c8365397e5da180b2ec6a`
- [case-641f7da5b5891df89eeb](../../../store/cases/case-641f7da5b5891df89eeb/16f46e4f6f215fb2f10e2b7ff5dd6a307552a7daa531cc0d24311d7c8b29b4f0.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`16f46e4f6f215fb2f10e2b7ff5dd6a307552a7daa531cc0d24311d7c8b29b4f0`
- [case-720d51456fccb920411f](../../../store/cases/case-720d51456fccb920411f/cb836c6c0f284a6eec8dcfbb471e960e7916c569a4d57e0748c336ad042305ae.json) · 结论：diagnosis
  卡片版本：`cb836c6c0f284a6eec8dcfbb471e960e7916c569a4d57e0748c336ad042305ae`
- [case-8539606efd3a93a5fcb0](../../../store/cases/case-8539606efd3a93a5fcb0/af76f1f76eaf0311c2a30b87184083e11cab66893b16fe505d8c8563aee2185a.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`af76f1f76eaf0311c2a30b87184083e11cab66893b16fe505d8c8563aee2185a`
- [case-96bad1fc979bd25d24d3](../../../store/cases/case-96bad1fc979bd25d24d3/e9aae85b3c4653261a6cb758cbd6089a333eeb7fde4380278a15e24aa285615e.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`e9aae85b3c4653261a6cb758cbd6089a333eeb7fde4380278a15e24aa285615e`
- [case-9c819765c4d3d422d7bb](../../../store/cases/case-9c819765c4d3d422d7bb/edb469cf43fa95e5f671d901b420faffde0e1854f7090f89b85e3fd4d635e247.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`edb469cf43fa95e5f671d901b420faffde0e1854f7090f89b85e3fd4d635e247`
- [case-9d195db79dc4cccc7d1a](../../../store/cases/case-9d195db79dc4cccc7d1a/3ef58b6e05f43ead616304c92324166e074aa81e33e4c6ecad7b4910b60126e9.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4, recommendation:5, recommendation:8
  卡片版本：`3ef58b6e05f43ead616304c92324166e074aa81e33e4c6ecad7b4910b60126e9`
- [case-a767fbce6dbdeb152c90](../../../store/cases/case-a767fbce6dbdeb152c90/89be36740c387ae24ae94ed98391b3c233f903f9dfb845c26339844a0cc5108d.json) · 结论：diagnosis, recommendation:4
  卡片版本：`89be36740c387ae24ae94ed98391b3c233f903f9dfb845c26339844a0cc5108d`
- [case-ac1b65b76f72e7be3fa6](../../../store/cases/case-ac1b65b76f72e7be3fa6/cdb9faac1ebcaa9e773f9d8554ce300513bd212e668336b1f874cbab05359895.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5, recommendation:6
  卡片版本：`cdb9faac1ebcaa9e773f9d8554ce300513bd212e668336b1f874cbab05359895`
- [case-bee1ccf417ac7e3b453c](../../../store/cases/case-bee1ccf417ac7e3b453c/068040f8788f96fdef9193826f1b953f434b4436bdfe72355d6b81975952282b.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`068040f8788f96fdef9193826f1b953f434b4436bdfe72355d6b81975952282b`
- [case-dadda7b6820516f5f415](../../../store/cases/case-dadda7b6820516f5f415/550a74cac527a7a37d9d1cb7aae1e487f44b8b49eb75ea53d1918d9a05d3ca0b.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5, recommendation:6, recommendation:7
  卡片版本：`550a74cac527a7a37d9d1cb7aae1e487f44b8b49eb75ea53d1918d9a05d3ca0b`
- [case-e485c29b5b8cabfc9f01](../../../store/cases/case-e485c29b5b8cabfc9f01/a8e485f8e03e133b583406cbe9ebb22bb3f5d623076d62b99bab73fa82a762cb.json) · 结论：diagnosis, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`a8e485f8e03e133b583406cbe9ebb22bb3f5d623076d62b99bab73fa82a762cb`
- [case-e91d2b9a9a156d1023ec](../../../store/cases/case-e91d2b9a9a156d1023ec/3558471f038583b62bb0d5d4b2516ab8ea7ee5c983b222032cb253201c25aec8.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`3558471f038583b62bb0d5d4b2516ab8ea7ee5c983b222032cb253201c25aec8`
- [case-ed0c3a60e7342aa867b4](../../../store/cases/case-ed0c3a60e7342aa867b4/72a121533a777b3f391b3c19ced6417310c07f19590b2c0971726410e40c7715.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`72a121533a777b3f391b3c19ced6417310c07f19590b2c0971726410e40c7715`
- [case-f4ebb1d613a2d9343ee5](../../../store/cases/case-f4ebb1d613a2d9343ee5/42debda6548084b597fd3fae3277c26d5564470d9fea934415a27bdc2e0c3a95.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`42debda6548084b597fd3fae3277c26d5564470d9fea934415a27bdc2e0c3a95`
