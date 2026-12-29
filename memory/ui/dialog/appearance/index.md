# ui/dialog/appearance

弹窗外观与窗口几何：只靠平台默认外观的 AlertDialog 的可见契约与按钮角色槽位，MaterialAlertDialog 按主题代际的卡片外观与遮罩，三方库或 Dialog 主题决定的窗口宽度公式与遮罩、点外关闭、底色圆角，非全屏窗口下 openCustomDialog 的遮罩与状态栏，bindPopup 气泡的整体着色；Compose AlertDialog 改自绘遮罩面板时的变暗量、面板宽度与操作区按钮

[上一级](../index.md)

## 本级经验

- [Compose AlertDialog 改自绘遮罩面板时，遮罩取 Activity 主题的窗口变暗量，面板限在平台默认对话框宽内](lesson-4f1badb72b1ff2cd3628.lesson.md)
  - 时机：界面实现与视觉返修阶段，把 Compose Material3 AlertDialog 或 Compose Dialog 改成页内 Stack 遮罩加自绘面板（或 openCustomDialog），确定遮罩浓度、面板宽度和点外、返回关闭时；同一宿主页承载多个对话框、要共用遮罩与宽度写法时
  - 情境：源端调用 Compose AlertDialog 或 Dialog，没传 DialogProperties 或只用默认值，调用处没有遮罩色和面板宽度：背景变暗由 Android 对话框窗口提供，面板宽度受平台默认对话框宽限制。页面规格只写对话框结构与显示条件；目标在同一宿主页用 Stack 叠遮罩与多个面板，首个弹窗写下的遮罩色和左右边距容易被其他弹窗照搬。 也包括目标自绘卡片里的标题、滚动内容或按钮行写 width('100%')，而 openCustomDialog 没给 width。
  - 例外：源端 DialogProperties 设了 usePlatformDefaultWidth = false，或给对话框内容传了宽度修饰符时，面板宽按源端设置算，不套做法第 3 步。；源端 DialogProperties 设了 scrimAlpha（androidx.compose.ui 的 ui-android 1.13.0 版本起才有）时，变暗量取这个值。
- [Compose AlertDialog 改自绘面板时按槽内组件还原操作区：Button 实心胶囊、TextButton 透明，按内容宽靠末端，不补取消钮](lesson-84d25014c6ee68a884a2.lesson.md)
  - 时机：界面实现与视觉返修阶段，把 Compose Material3 AlertDialog 的 confirmButton、dismissButton 与 title 槽迁成 ArkUI 自绘面板的操作区和标题，确定按钮外观、宽度、排列与标题位置时；复用同页已有弹窗的底栏写法时
  - 情境：源端 AlertDialog 的操作槽里放的是 Button（填充按钮）或 TextButton，也可能先包一层 fillMaxWidth 的 Box 再放按钮，或 confirmButton 放新增项输入框、整个调用没有 dismissButton，关闭只经 onDismissRequest；标题 Text 可能写了 textAlign = TextAlign.Center，宽度仍随内容。按钮行的排列、间距和标题槽的对齐由 AlertDialog 内部布局给出，源码里看不到。目标自绘面板，同页已有弹窗的透明文字底栏或等分按钮行可供照搬。
  - 例外：源端在槽里给按钮写了 colors、shape、contentPadding 或宽度修饰符时，按源端写的值还原；没写的项仍按做法第 1、2 步取默认。
- [MaterialAlertDialog 卡片外观按源主题代际取值，每个弹层显式设置取自源主题的遮罩](lesson-39077e6612d5f97b0731.lesson.md)
  - 时机：界面实现与规格提取阶段，把 MaterialAlertDialogBuilder 对话框转换为 ArkUI 自绘卡片或弹层，确定卡片宽度、圆角、底色与遮罩时
  - 情境：应用主题继承 Theme.Material3.*（或 MaterialComponents），对话框由 MaterialAlertDialogBuilder 构建；目标用 openCustomDialog、@CustomDialog 加 CustomDialogController、bindSheet 或页内遮罩自绘，工程中有被当作族先例的卡片，可能登记了按 M2 推断的近似值。 做法第 1 步的圆角与底色只对 Material3 基底成立；MaterialComponents 基底的底色取 colorSurface、圆角取 shapeAppearanceMediumComponent，按应用自己的主题解析。遮罩浓度要看应用依赖的 material 库版本：较新版本（如 1.14.0）的 MaterialAlertDialog 主题叠层在 MaterialComponents 基底下也设 0.32，较早版本（如 1.4.0）还没有这项、沿用 0.6。
- [只靠平台默认外观的 AlertDialog（含 DialogPreference 弹出的偏好对话框）迁移前写出完整可见契约：标题字号色与标题线、消息、按钮条与按钮集合、框体、宽度规则与进出场从源主题的平台资源取值；按钮按角色核对槽位，要求一比一时用共享自定义弹窗复刻；按钮排位与面板读对话框样式的 layout 资源，返回键与点外部两条取消路径分别核对](lesson-9c4de55af3c1ecd8eaa4.lesson.md)
  - 时机：规格提取阶段为源端系统对话框（代码中 AlertDialog.Builder 构造，或 PreferenceActivity 中 EditTextPreference、ListPreference 等点击弹出）写转换决策时，以及界面实现阶段按该决策落地 ArkUI 系统弹窗或自定义弹窗时；规格整合时在几条来源之间裁定按钮排位、面板样式与取消方式时；页内复刻多个同时显示的对话框、安排遮罩与遮罩点击时
  - 情境：源码用 AlertDialog.Builder 内联构造确认框，只设 title、message、setPositiveButton、setNegativeButton，无自定义布局或样式，外观由应用主题继承的平台默认警告框决定（指框架 android.app.AlertDialog 的 Builder；源端用 androidx.appcompat.app.AlertDialog.Builder 时布局是 AppCompat 库的 abc_alert_dialog_material，用 MaterialAlertDialogBuilder 时是 Material 库的对话框样式（Material3 主题下为 m3_alert_dialog），这两类的契约从对应库的 res 取，不套第 1 步的框架资源值）；目标准备用 ArkUI AlertDialog.show(primaryButton/secondaryButton) 等系统弹窗替代，项目要求与源端逐屏一致。 也包括应用主题为 Theme.Holo 等框架主题，多个对话框都由 Builder 或 DialogPreference 构造、没有自定义样式；规格只按经验摘要写了“标题左对齐、负左正右、遮罩、cancelable”几项，各页写者凭记忆或兄弟页先例自绘面板。 也包括 targetSdk≤20 或 values-v11/v14 中应用主题继承 Theme.Holo/Theme 的旧应用：Builder 未调用 setCancelable、setCanceledOnTouchOutside，源端可能同时叠放两个以上对话框；目标用页内遮罩加自绘面板复刻，同时要防止点击穿透到下层画面。
  - 例外：项目明确接受目标系统弹窗的固有外观、只要求文案与按键行为一致；此时仍按角色核对按钮槽位
- [对话框几何由三方库或 Dialog 主题决定时，自绘窗口宽度按提供方公式计算并随窗口重算，不写容器 100%](lesson-dcd9ca5a3ac384a1b6b7.lesson.md)
  - 时机：规格提取与界面实现阶段，为三方库对话框封装（如 material-dialogs）、MaterialAlertDialog 或 Dialog 主题 Activity 改成的卡片页确定窗口宽度，以及遮罩、点外关闭、底色与圆角等窗口属性，且源码只给出库或主题、没有窗口宽度数值时
  - 情境：源码只出现库的 Builder、库名或 manifest 的 Theme.*.Dialog 主题，源码树里没有宽度等数值；目标用 openCustomDialog 自绘，或把 Dialog 主题 Activity 做成 NavDestination 卡片页，需要显式给出卡片宽度；同族页面或共享弹窗组件可能已按 width('100%')、固定比例或工程里现成的半透明颜色资源写成先例。
  - 例外：源码在对话框显示后自己设了窗口宽度（Window.setLayout，或改 window 的 LayoutParams.width，如设为 MATCH_PARENT 或具体像素值）时，以代码设的宽度为准，不再套第 1 步的库或主题公式；设成 MATCH_PARENT 的，目标写整窗宽是对的
- [整体着色的气泡用 bindPopup 的 popupColor，而不是只给内容加背景](lesson-05dc4eb9548bf3fef6ae.lesson.md)
  - 时机：界面实现阶段，把 Balloon、Tooltip 等带箭头、源端背景色作用于整个气泡（含箭头）的气泡迁移为 bindPopup 自定义 builder 时
  - 情境：源 setBackgroundColor 作用于整个气泡（含箭头），目标的箭头与外框由 popup 容器绘制。
- [自绘框架或 Material 对话框时内部排法与行为按库：单选打开即滚到已选项，单选、复选在行首、字号取库行模板，图标与标题同行](lesson-a7846fda8312a801cca6.lesson.md)
  - 时机：界面实现与规格提取阶段，用自定义弹窗复刻源端 ListPreference、setSingleChoiceItems、setMultiChoiceItems 列表框或带 setIcon 的确认框，决定打开时的滚动位置、行字号与控件、图标、文字相对位置时
  - 情境：源端对话框由框架、AppCompat 或 Material 库生成（AlertDialog、MaterialAlertDialogBuilder），单选圆点或复选框在哪一侧、图标与标题怎么排、打开时列表停在哪由库布局和对话框主题决定，应用源码里没写；目标用 CustomDialog 或 openCustomDialog 自绘。
  - 例外：源端传了自定义 adapter 或行布局、用 setCustomTitle，或对话框主题改了列表项布局与标题样式时，按这些布局写
- [非全屏窗口用 openCustomDialog 承载源对话框窗口时，遮罩压不到系统绘制的状态栏、卡片按整窗居中：弹窗期间按 dim 切状态栏底色，按避让差下移卡片](lesson-4f60c8233a03d4676c92.lesson.md)
  - 时机：界面实现阶段，目标窗口保持非全屏、用 openCustomDialog（或其他系统弹窗）承载 Android 对话框、确定遮罩与显示位置参数时，包括共享弹窗工具与各页宿主的打开处
  - 情境：源主题由应用窗口绘制状态栏底色（Theme.Material 及以后 windowDrawsSystemBarBackgrounds=true、statusBarColor 不透明；且源应用 targetSdk 低于 35，35 及以上时主题里的 statusBarColor 被忽略，状态栏底色要另看源端怎么画），对话框窗口 dim（主题 backgroundDimAmount，Material 为 0.6）覆盖整块屏幕，窗口在状态栏与导航栏之间居中；目标窗口保持非全屏，状态栏由系统按 statusBarColor 绘制，对话框用 openCustomDialog 加 maskColor 与 DialogAlignment.Center 打开。
  - 例外：源对话框窗口不压暗（主题里 backgroundDimEnabled 为 false，或代码清掉了 FLAG_DIM_BEHIND）时，不切状态栏底色；源端改了对话框窗口的 gravity（不再居中，如贴底）时，第 2 步按系统栏之间居中算的偏移不适用
