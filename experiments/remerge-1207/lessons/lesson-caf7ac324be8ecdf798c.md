<!-- lesson-caf7ac324be8ecdf798c · 由 lesson-21db515a505be4845497 那组卡重新归并 · 新建 -->

# 源 AlertDialog、偏好框和无坐标上下文菜单保留居中模态，返回先处理弹窗，按源保留按钮与提交时机

## 何时使用

规格提取与界面实现时，源端由对话框构造器、偏好框架、弹窗 Helper 或 ContextMenu 打开界面，目标已把它接到半模态、锚定菜单或无返回处理的页内遮罩。

## 适用情境

源端的列表、输入、自定义视图和确认动作都可能处在真正的居中对话框中。判断时以实际调用、主题与布局为准，特别是 Builder 没出现在应用代码里的 DialogPreference、同一 View 分别绑定点按和触点长按，以及要求通过路由承载的浮动 Activity。

## 例外与边界

- 源端本身是 BottomSheetDialog 或按触点坐标弹出的上下文菜单时，分别保留源半模态或锚定形态。
- 只有源端确属 Dialog 主题 Activity 且目标已指定路由承载时，使用居中的 Dialog 形态页并保持宿主页可见。

## 原因

把内容类型当成弹出类型，会丢掉源端窗口的层级、取消入口和提交条件。条件渲染的遮罩也不会自带独立对话框的返回处理。

## 做法

1. 源端出现居中 AlertDialog、MaterialDialog、DialogPreference 或居中 Helper，目标却写成 bindSheet、锚定菜单或只有点外回调的 Stack 时，先恢复居中模态和每一种退出路径。把实际构造、setView 或 inflate 的布局、按钮角色、取消入口及提交触发写进规格，源端确属底部半模态或触点菜单时分别走对应分支。
2. 需要真弹窗语义时，复用能完整承载源内容的共享对话框，或用主窗口的 openCustomDialog 设 DialogAlignment.Center 并保留模态。页面级弹窗在 API 15 起用 LevelMode.EMBEDDED 且在宿主页挂载后打开，应用窗口级用 OVERLAY。用 onWillDismiss 按 PRESS_BACK 和 TOUCH_OUTSIDE 分别匹配源端是否允许取消，点外允许时开启 autoCancel，命中允许分支时只执行一次对应的取消回调并调用 dismiss()，禁止的交互由回调拦住。
3. 已采用页根遮罩复刻且能接管返回时，将遮罩和居中卡片放在覆盖工具栏的宿主根，卡片消费内部点击。点外按源规则处理，在 Navigation 的 NavDestination.onBackPressed 先判断最上层弹窗，允许则触发取消并清理状态，打开期间返回 true 消费返回，遮罩关闭后再进入未保存提示或页面返回流程。
4. MaterialDialog 的 customView、标题、单选和导入导出确认沿用源构造器设置的正、负、中性的非空按钮与回调，破坏性动作只在对应确认回调里执行。Dialog 主题 Activity 若由路由承载，按实际 windowBackground、backgroundDimAmount、窗口最小宽度与 inset 画居中卡片，并按 windowCloseOnTouchOutside 和返回语义关闭当前路由。
5. 框架 Activity.openContextMenu(view) 的无坐标入口使用带标题、图标或自定义头部的居中模态列表。同一已注册 View 的长按若按触点坐标打开，则另外绑定长按及触点位置并保留浮动菜单，使用同一菜单项分发。
6. 框架和 AndroidX 的默认 ListPreference 用带选中标记的居中单选对话框，点选后立即关闭并按源 change listener 决定是否写入。保留解析出的负按钮（默认取系统 cancel，按源语言加入目标资源，最终为空则隐藏），按钮样式启用 textAllCaps 时按当前 locale 转大写，并把点外与返回分别接到取消。EditTextPreference 与 MultiSelectListPreference 保留默认 OK 和取消及显式覆盖，分别在确认时提交输入或暂存的勾选，取消不写回。
7. 框架 Material 主题未覆写对话框外观时，默认单选框在普通竖屏且内容只达到窗口最小宽时按 95% 可用窗宽减左右各 16dp 布局，横屏及大屏取对应比例。用源主题的 2dp 圆角、0.6 dim、20sp Medium 标题及 Material 单选样式显式绘制（常规手机行最小 48dp，标签按 textAppearanceMedium，圆环与内点按 btn_radio_material_anim 的选中和未选态），颜色取源主题并配浅深资源，在定尺寸页根按实际窗口重算宽度。
8. Helper 的定长格子输入若在 isComplete 校验，按 XML 保留格数、尺寸和两态文本，读全回调并在输入达到格数时自动比对，失败按源分支提示，源端只设输满提交时保留无提交按钮的布局。

## 可选检查

- 用相同入口对照点按、触点长按、选择即关闭、负键、点外和返回。弹窗显示时按返回应先处理当前弹窗，宿主页停留且不叠弹，涉及格子输入时同时对照成功与失败。

来源支持：6 张卡 · 已知 4 次迁移（部分未记录） · 已知 4 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 框架源码 android-36.1，平台资源 android-34、36、36.1；AndroidX Preference 1.0.0、1.2.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 做法第 1、2 步〕android.app.AlertDialog.Builder.create() 把 mCancelable 和 OnCancelListener 交给对话框，Builder 可取消时会启用点外取消，之后显式调用 setCanceledOnTouchOutside(false) 可关闭点外路径而保留返回取消。Dialog.cancel() 通知 OnCancelListener 并关闭，dismiss() 本身不发取消通知。
- 〔做法第 1、2 步〕ArkUI 自定义对话框从组件的 UIContext.getPromptAction(): PromptAction 打开，API 12 起有 PromptAction.openCustomDialog(options: promptAction.CustomDialogOptions): Promise<number>（options.builder: CustomBuilder，ID 供 closeCustomDialog(dialogId: number): void）及 openCustomDialog<T extends Object>(dialogContent: ComponentContent<T>, options?: promptAction.BaseDialogOptions): Promise<void>（同一内容句柄供 closeCustomDialog<T extends Object>(dialogContent: ComponentContent<T>): Promise<void>）。选项类型的命名空间和 ComponentContent 可从 @kit.ArkUI 导入。
- 〔做法第 2 步〕BaseDialogOptions.alignment?: DialogAlignment 自 API 11 起存在，API 12 起可在 UIContext 的对话框重载中使用该选项，并支持 autoCancel?: boolean 与 onWillDismiss?: Callback<DismissDialogAction>。主窗口中 isModal 为 true 时遮罩阻止周围交互，autoCancel 控制点遮罩关闭。注册 onWillDismiss 后返回、手势返回或 ESC 属于 DismissReason.PRESS_BACK，点击遮罩属于 DismissReason.TOUCH_OUTSIDE，交互发生时弹窗等待 DismissDialogAction.dismiss(): void。
- 〔做法第 2 步〕API 15 起 @kit.ArkUI 的 promptAction.LevelMode 提供 OVERLAY 与 EMBEDDED，BaseDialogOptions.levelMode?: LevelMode 在 showInSubWindow 为 false 时生效。默认 OVERLAY 挂应用窗口根并随路由保留可见，EMBEDDED 挂已上树的 Page 或 NavDestination，页面被覆盖时同页隐藏，回到原页弹窗仍在。
- 〔做法第 3 步〕Stage 下 NavDestinationAttribute.onBackPressed(callback: () => boolean): NavDestinationAttribute 自 API 10 起可用，在 Navigation 栈有内容时，回调返回 true 接管返回，返回 false 则回退到上页。
- 〔做法第 3 步〕可取消的居中框由页内 Stack 绘制且页面返回处理只感知页面状态时，设备上按返回可以直接退出宿主页，带未保存提示的页面也会在原框上再显示提示。
- 〔做法第 5 步〕框架 Activity.openContextMenu(view) 调无坐标的 View.showContextMenu()，DecorView 选择 MenuDialogHelper 的 AlertDialog 列表并传入标题和图标，有自定义头部时用该视图。带有效 x、y 的 View.showContextMenu(x, y) 才走 MenuPopupHelper。未被消费的长按带有效触点时走该分支，无触点时仍走居中列表。
- 〔做法第 6 步〕android.preference.DialogPreference 用 AlertDialog.Builder 传标题、图标与正负按钮，在应用未另设按钮文案时系统默认用 ok 和 cancel。ListPreference 移除正键，点项按确认关闭，只有 change listener 接受才持久化。EditTextPreference 与 MultiSelectListPreference 的写入要求确认，后者还要求有勾选变更。
- 〔做法第 6 步〕AndroidX Preference 1.0.0 和 1.2.1 的 PreferenceDialogFragmentCompat 默认用 AppCompat AlertDialog，未另设按钮文案时样式默认使用 android:string/ok 和 android:string/cancel。ListPreferenceDialogFragmentCompat 移除正键并点选后关闭，EditTextPreferenceDialogFragmentCompat 和 MultiSelectListPreferenceDialogFragmentCompat 在确认并通过 change listener 后保存。
- 〔做法第 7 步〕框架 Theme.Material.Light 与 Theme.Material 的默认 AlertDialog 在常规手机使用竖屏 95%、横屏 65% 的窗口最小宽，large 为 80% 和 55%，xlarge 为 72% 和 45%。背景 inset 每侧 16dp、圆角 2dp、默认 dim 为 0.6，适用于未覆写相应主题属性和窗口背景的配置。
- 〔做法第 6、7 步〕常规竖屏手机上采用 Material 默认形制的框架 ListPreference 单选对话框，实测卡片为屏宽的 95% 减 32dp、圆角 2dp、黑遮罩 60%，标题 20sp Medium、单选行实高 48dp、标签 18sp、圆环外径 20dp、描边 2dp、内点 10dp，取消为强调色的 14sp Medium 全大写按钮。
- 〔做法第 6、7 步〕框架 Material 的 select_dialog_singlechoice_material 用 textAppearanceMedium、listPreferredItemHeightSmall 和 listChoiceIndicatorSingle，常规手机 Theme.Material 与 Light 的后两项为 48dp 和 btn_radio_material_anim。应用未另设负键文案时，默认 cancel 对应系统语言资源，例如基础 Cancel、德语 Abbrechen、加利西亚语 Cancelar、挪威语书面语 Avbryt 和俄语 Отмена，显示大小写由按钮自己的样式决定。
