# openCustomDialog 的 builder 把正在编辑的对象作为参数或非响应式快照传入，关闭路径不同步清空它读取的 @Local 状态

## 何时使用

界面实现阶段，用 openCustomDialog 的 builder 实现带输入框或选项列表的设置/编辑弹窗，并编写保存、取消后的关闭与状态清理时

## 适用情境

源端 PreferenceDialogFragmentCompat、DialogPreference 等含 EditText 或单选/多选列表的偏好弹窗迁到 ArkUI，用 promptAction.openCustomDialog 的 builder 渲染当前编辑项；保存或取消时调 closeCustomDialog，并把组件里记录当前项的状态重置为 undefined。

## 原因

弹窗关闭过程中，内容节点仍可能在同一轮状态更新里按它读取的状态刷新；builder 直读可空的 @Local 当前项、只靠外层 if 收窄类型时，关闭路径同步置空后的刷新会解引用 undefined，JS 崩溃使应用退出（键盘打开时点确认即可触发）。

## 做法

1. 把当前编辑对象（key、kind、标题等）作为 @Builder 参数或打开时的非响应式快照传给 builder，构建器只读这份稳定值（打开时把当前项取到普通局部变量再按值传入；当前项是 @ObservedV2 类的实例时，按值传入后它的 @Trace 属性被改仍会刷新 builder，要一份不随状态刷新的快照就拷成普通对象再传；不要把读取 @Local 状态的对象字面量作为唯一参数传入——单个对象字面量参数按引用传递，字面量里读的状态变量变化时 builder 会跟着刷新）；草稿文本、勾选项、测试结果等需要刷新的值才放 @Local/@Trace。
2. 关闭路径（closeCustomDialog、onWillDismiss、保存成功后关闭）不同步把 builder 读取的响应式状态置为 undefined；确需清理时改为普通字段，或放到 onDidDisappear 之后（弹窗退场动画没走完时——例如同时触发弹窗关闭和页面切换——onDidDisappear 不触发，这类关闭路径只用普通字段）。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕openCustomDialog 的 builder 内容直接经 this 读取组件的可空 @Local 状态、只靠外层 if (该状态) 做类型收窄，又在调用 closeCustomDialog 的同一段代码里把该状态同步置为 undefined 时：设备上关闭后的同一轮状态更新（栈在 stateMgmt 的 updateFunc / onVSyncUpdate 里）仍执行了弹窗内 TextInput 的属性更新函数，读 undefined 的属性抛 TypeError「Cannot read property … of undefined」，应用 JS 崩溃、退回桌面。卡里是在弹窗输入框获焦、软键盘打开时点确认触发的；这一现象不依赖缺失的设备能力。
- 〔原因 / 做法第 1 步〕@Local（API 12 起，用在 @ComponentV2 组件里）装饰的变量变化时，刷新使用该变量的组件；它只观测变量本身——简单类型观测赋值，对象类型只观测整体赋值；支持 null、undefined 和联合类型；不能从外部初始化，必须在组件内初始化。
- 〔原因 / 做法第 2 步〕BaseDialogOptions 的弹窗生命周期回调（都从 API 12 起，类型 () => void）正常次序为 onWillAppear → onDidAppear → onWillDisappear → onDidDisappear：onWillDisappear 在弹窗退出动效开始前回调，onDidDisappear 在弹窗消失后回调；不设 transition 时用默认的显示、退出动效；弹窗退场动画没走完时（例如同时触发弹窗关闭和页面切换）onDidDisappear 不触发；快速点击弹出又关闭时 onWillDisappear 可能先于 onDidAppear。文档没有写关闭过程中弹窗内容是否还随状态刷新。
- 〔做法第 1 步 / 做法第 2 步〕UIContext.getPromptAction(): PromptAction 取到 PromptAction 对象后调用：openCustomDialog(options: promptAction.CustomDialogOptions): Promise<number>（@since 12，Promise 返回弹窗 id）和 closeCustomDialog(dialogId: number): void（@since 12，关闭该 id 的弹窗）；两者的错误码是 401（参数错误）和 100001（内部错误）；options 不另设 isModal 时弹窗为模态、带蒙层（isModal 不设为 true），蒙层下方的控件不可交互；isModal 与 showInSubWindow 同时为 true 时以 showInSubWindow 为准，在子窗口显示、不显示蒙层。模块函数 promptAction.openCustomDialog、promptAction.closeCustomDialog（声明首段 @since 11）从 API 18 起废弃，替代为 UIContext 的 PromptAction 同名方法；promptAction、PromptAction 都从 '@kit.ArkUI' 导入。
- 〔做法第 1 步〕CustomDialogOptions（继承 BaseDialogOptions）的 builder: CustomBuilder 必填，设置弹窗内容；文档要求 builder 赋值为箭头函数 () => { this.XXX() }（XXX 是组件内的 @Builder），全局 @Builder 要放在组件内的 @Builder 里调用；builder 根节点的宽高百分比相对弹窗容器，非根节点相对父节点。
- 〔做法第 1 步〕@Builder 的参数默认按值传递：按值传入的状态变量此后被重新赋值，不会让 @Builder 里的 UI 刷新（V1 的 @State 等、@ComponentV2 里按值传入的简单类型 @Local 都是这样）；例外是在 @ComponentV2 组件里按值传入 @ObservedV2 类的实例——不论持有它的字段有没有装饰器，修改实例上 @Trace 装饰的属性都会刷新 @Builder 里的 UI。只传一个参数、且直接传对象字面量时按引用传递：字面量里读取的状态变量变化会刷新 @Builder 里的 UI；在 @ComponentV2 里，字面量读取的是 @Local 装饰的对象的属性时，对该对象整体赋值会刷新 @Builder 里的 UI。传两个以上参数（没有用 API 20 起的 UIUtils.makeBinding 按回调传递）时不触发动态刷新。@Builder 里不允许修改参数：改参数值不触发刷新，改参数的属性会抛运行时错误（API 23 起返回错误码 140109）。
- 〔做法第 1 步〕在 @ComponentV2 组件里按值把 @ObservedV2 类的实例传给全局或局部 @Builder 时，修改实例上 @Trace 装饰的属性仍会刷新 @Builder 里的 UI；按值传入简单类型的 @Local（如 number）时，它变化不刷新 @Builder 里的 UI；组件内的私有 @Builder 经 this 读取组件的状态变量时，状态变量变化会刷新读取它的组件（这是状态变量自身的观测，不是 @Builder 的能力；文档建议组件内 @Builder 经 this 访问状态变量）。
- 〔做法第 1 步〕PromptAction 另有 ComponentContent 入参的重载 openCustomDialog<T extends Object>(dialogContent: ComponentContent<T>, options?: promptAction.BaseDialogOptions): Promise<void>（@since 12），对应 closeCustomDialog<T extends Object>(dialogContent: ComponentContent<T>): Promise<void>；这种弹窗内容与页面解耦，里面的自定义组件不能用 @Link、@Provide、@Consume 等装饰器同步弹出它的页面的状态，要改内容时调 ComponentContent 的 update(新参数)；builder 入参的形式则要与 UI 上下文绑定，带系统默认的弹窗样式。
- 〔做法第 2 步〕BaseDialogOptions.onWillDismiss?: Callback<DismissDialogAction>（API 12 起）是交互式关闭的回调：注册后，用户点遮罩、侧滑（左滑/右滑）、三键返回、键盘 ESC 关闭时弹窗不会立即关闭，要在回调里调 action.dismiss() 才关闭；action.reason 是 DismissReason（PRESS_BACK = 0、TOUCH_OUTSIDE = 1、CLOSE_BUTTON = 2、SLIDE_DOWN = 3，API 20 起另有 SLIDE = 4；这类弹窗返回的 reason 不含 CLOSE_BUTTON）；在 onWillDismiss 回调里不能再做 onWillDismiss 拦截。另有 autoCancel?: boolean（API 12 起，不设为 true）：为 false 时点遮罩不关闭弹窗。
