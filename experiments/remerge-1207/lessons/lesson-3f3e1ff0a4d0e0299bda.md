<!-- lesson-3f3e1ff0a4d0e0299bda · 由 lesson-368c4592e4c7075c1871 那组卡重新归并 · 改写库里的 lesson-3f3e1ff0a4d0e0299bda -->

# 源端居中窗口对话框迁移时保留弹窗层和取消路径，V2 自定义正文用 openCustomDialog

## 何时使用

规格映射、共享组件实现及调用方接线阶段，迁移 Android 居中对话框或恢复其窗口行为时。

## 适用情境

源端用 AlertDialog、MaterialDialog、MaterialAlertDialogBuilder、Compose Dialog/AlertDialog、居中的 DialogFragment 或 CenterPopupView 一类窗口弹出内容，目标拟用普通 Stack/Column 条件子节点、底部半模态或替代系统样式，或者把 V2 struct 直接交给 CustomDialogController。列表选择、自定义确认和启动提示也按各自构造与显示调用判定。

## 例外与边界

- 源端实际贴底或全屏覆盖时分别用底部半模态或 bindContentCover，保留源按钮及取消路径。
- 源端 Activity 自身使用 Dialog 主题且需要保留页面路由时，可用透明 DIALOG 路由还原窗口几何和关闭路径。
- 项目明确允许页内自绘且宿主能完整承接遮罩、读屏及返回时，可用宿主根 Stack 条件渲染。源码为依附锚点的气泡或无遮罩居中菜单时，按锚点或菜单的弹出规则处理。
- 允许 V1 的 @Component 宿主可继续使用 CustomDialogController，builder 接受配套的 @CustomDialog 组件。

## 原因

布局节点只进入普通组件树，窗口原有的模态、取消、覆盖范围和回调顺序不会随之迁移。V2 struct 直接传给 CustomDialogController 也可能通过编译，却因构造调用未按 @CustomDialog 转译而在运行时出现 TypeError: class constructor cannot called without 'new'。

## 做法

1. 从源码的构造和 show 确认居中窗口、按钮集合、点外与返回取消。目标用普通 Stack/Column、底部 Sheet、声明式 AlertDialog(...) 或把 V2 struct 交给旧控制器时，换成居中窗口承载，含 setView(ListView) 的选择框也走这一支。已可用的共享窗口层直接沿用，已允许页内自绘的按第 6 步处理。
2. 有自定义正文、图标或自定义确认按钮时，在 Stage API 12 起使用 UIContext.getPromptAction().openCustomDialog，设 alignment: DialogAlignment.Center。组件内传 builder: () => { this.正文() }，模块级共享入口用 wrapBuilder 和 ComponentContent 重载，窗口级用默认层级，已有挂载的 Page/NavDestination 需要页面级时在 API 15 起设 showInSubWindow: false、levelMode: LevelMode.EMBEDDED。
3. 在 onWillDismiss 对照源取消原因放行 PRESS_BACK 与 TOUCH_OUTSIDE，允许的路径调用同一个源 OnCancel/onDismissRequest 分支并以 action.dismiss() 关闭，源禁用的路径消费而保持打开。点外禁用时设 autoCancel: false，确认及显式关闭走各自的处理函数。
4. 按本次 id 或 ComponentContent 关闭本实例。关闭结果只交付一次，退场后在 onDidDisappear 清理显示状态，宿主离开时按源要求主动关并走同一个幂等清理分支，串行弹窗只有在当前弹窗结束后才推进。
5. 按源各槽位设置的文字、图标和回调生成正、负、中立按钮，仅有正按钮时只画正按钮，把删除等动作放进源码指定的确认回调。定宽、底色、圆角、遮罩和动效取源主题或构造值，深浅放进主题资源。Compose M3 AlertDialog 保留源 Button/TextButton 类型及 280–560dp 的默认内容宽约束，并服从源窗口可用宽，源解析为深浅 0.6 暗化时用深浅同值的黑色遮罩资源。
6. 选用页内 Stack 时让卡片吞掉内容点击，遮罩按源配置处理点外。宿主 onBackPressed 有可见顶层时按源关闭或保持并立即 return true，所有弹层都关闭后的下一次返回才进未保存门禁或退页。模态显示时给独立背景子树设 accessibilityLevel('no-hide-descendants')，关闭后恢复。
7. 自己写脚本扫描 CustomDialogController 字段初始化、builder 的装饰器和清单中的条件渲染，复核命中位置。用该清单逐项覆盖打开、点外、系统返回与一次结果回调。

## 可选检查

- 规格只写 AlertDialog 或仅有相邻页先例时，回到本入口的构造和按钮回调再决定形态。

来源支持：6 张卡 · 已知 5 次迁移（部分未记录） · 已知 5 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台资源 android-30/34/36/37.0，源码 android-36.1，androidx.appcompat:appcompat 1.0.0 与 1.7.1，com.google.android.material:material 1.1.0 与 1.14.0，androidx.compose.material3:material3-android 1.2.0 与 1.5.0，com.afollestad.material-dialogs:core 0.9.0.0 与 0.9.6.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 原因 / 做法第 2、7 步 / 例外与边界〕CustomDialogController 的全局声明为 constructor(value: CustomDialogControllerOptions)、open()、close()，在 @Component 中使用并以 @CustomDialog 组件作 builder；文档给定的定义位置是 @Component struct 的成员字段，SDK 中 options.builder 的声明类型为 any。
- 〔原因 / 做法第 1、2 步〕ArkUI 的 AlertDialog 以静态 show(value: AlertDialogParamWithConfirm | AlertDialogParamWithButtons | AlertDialogParamWithOptions) 暴露，无供 build() 声明式调用的组件构造签名。
- 〔原因 / 做法第 1、6 步〕普通 NavDestination 内容中的 Stack 蒙层只有点击处理、宿主没有在 Back 分派中优先关闭它时，系统返回会直接退页或触发未保存确认。
- 〔适用情境 / 做法第 1、5 步〕框架 AlertDialog.Builder 将 setView 交给 AlertController 的自定义内容区域，setPositiveButton、setNegativeButton、setNeutralButton 分别设置对应槽位及监听器。
- 〔适用情境 / 做法第 1、5 步〕MaterialAlertDialogBuilder 的 create() 调用 AppCompat AlertDialog.Builder.create() 创建窗口，后续设置 Material 的窗口背景和外部触摸监听，列表和自定义内容沿用父 Builder 的配置。
- 〔做法第 2 步〕Stage 模型下，组件取 getUIContext().getPromptAction()，自 API 12 起 openCustomDialog(options: promptAction.CustomDialogOptions): Promise<number> 返回 id，closeCustomDialog(dialogId: number): void 按 id 关闭，options.builder 必须以箭头函数调用当前组件的内部 @Builder，居中场景的 alignment?: DialogAlignment 可设 DialogAlignment.Center。
- 〔做法第 2 步〕Stage 模型自 API 12 起，持有 UIContext 的调用方可从 @kit.ArkUI 导入 ComponentContent，调用 PromptAction.openCustomDialog<T extends Object>(dialogContent: ComponentContent<T>, options?: promptAction.BaseDialogOptions): Promise<void> 与 closeCustomDialog<T extends Object>(dialogContent: ComponentContent<T>): Promise<void>，根据同一个内容对象开关该弹窗。
- 〔做法第 2 步〕从 @kit.ArkUI 导入 LevelMode，自 API 15 起 BaseDialogOptions.levelMode?: LevelMode 在 showInSubWindow 为 false 时生效，OVERLAY 挂窗口根并跨页保持，EMBEDDED 挂已上树的 Page 或 NavDestination 并随导航隐藏，返回该页时原弹窗仍在。
- 〔做法第 3 步〕Stage 模型自 API 12 起，BaseDialogOptions.autoCancel?: boolean 未设时默认为 true 并允许点击遮罩关闭，设 false 屏蔽这条路径；onWillDismiss?: Callback<DismissDialogAction> 拦截按返回、侧滑、ESC 或点遮罩等交互关闭，其中按返回、侧滑、ESC 为 DismissReason.PRESS_BACK，点遮罩为 TOUCH_OUTSIDE，调用 action.dismiss() 才在该回调放行。
- 〔做法第 4 步〕自 API 12 起，BaseDialogOptions.onDidDisappear?: () => void 在退场动画结束后触发；关闭弹窗同时切换页面等因素打断退场时，回调可能缺席。
- 〔做法第 5 步〕material-dialogs 0.9.0.0 与 0.9.6.0 的 DialogInit 逐个按对应按钮文本是否为 null 控制初始可见性，MaterialDialog 收到 POSITIVE 点击时调用已提供的 positive 回调，再按 autoDismiss 设置关闭。
- 〔做法第 5 步〕AppCompat AlertController 的正、负、中立按钮分别在该槽位未设置文字也未设置图标时隐藏，MaterialAlertDialogBuilder 沿用这一按钮控制。
- 〔做法第 5 步〕Compose Material3 AlertDialog 在应用未另设 modifier 或窗口宽度时，内容按 280–560dp 约束测量并受外层窗口范围限制，确认和取消按钮由调用方提供的 composable slot 决定。
- 〔做法第 5 步〕平台 Theme.Material.Light.Dialog 与 Theme.Material.Dialog 的 backgroundDimAmount 分别继承自 Theme.Material.Light、Theme.Material，主题和代码均未覆盖且窗口开启 dim 时，深浅两套暗化比例均为 0.6，核过的手机竖横屏和平板取值相同。
- 〔做法第 6 步〕Stage 模型自 API 10 起，NavDestinationAttribute.onBackPressed(callback: () => boolean): NavDestinationAttribute 返回 true 消费系统返回，返回 false 时按默认行为导航。
- 〔做法第 6 步〕自 API 10 起 CommonMethod.accessibilityLevel(value: string): T 接受 no-hide-descendants，使该节点及其后代不进入无障碍焦点遍历。
- 〔例外与边界〕Stage 模型自 API 10 起 bindContentCover(isShow: boolean, builder: CustomBuilder, options?: ContentCoverOptions): T 可绑定随 isShow 显隐的全屏模态内容。
- 〔例外与边界〕Stage 模型自 API 10 起，CommonMethod.bindSheet(isShow: boolean, builder: CustomBuilder, options?: SheetOptions): T 在已上树的组件绑定半模态，isShow 控制显示，builder 生成正文，单向绑定下拖拽关闭不会同步 isShow，API 18 起可用 !! 双向绑定。
- 〔例外与边界〕自 API 11 起 NavDestinationAttribute.mode(value: NavDestinationMode): NavDestinationAttribute 默认 STANDARD，DIALOG 默认透明且进出栈时保持下层 NavDestination 的可见性和 onShown/onHidden，API 17 起可用 onActive/onInactive 表达下层激活态，DIALOG 自 API 13 起支持系统转场。
