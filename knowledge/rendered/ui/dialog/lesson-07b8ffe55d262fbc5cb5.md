# CustomDialogController 在打开处直接赋给组件成员，不先存方法内局部变量

## 何时使用

界面实现阶段，用 CustomDialogController 承载对话框并写打开与关闭代码时

## 适用情境

源端点击时新建对话框、在按钮或选项回调里关闭（MaterialAlertDialogBuilder…show()、ListPreference 等）；目标用 @CustomDialog 加 CustomDialogController，弹窗内部靠 this.controller 关闭自身；写者准备写 const dialog = new CustomDialogController(...)，或由公共 helper 先存局部再分发给成员。

## 原因

编译器按赋值目标给弹窗内容注入控制器：写成局部变量时注入的是不存在的 this.<变量名>，事后转赋成员不起作用。编译照常通过、弹窗能弹出，点内部关闭路径时 controller.close() 抛 TypeError 闪退，controller?.close() 则点了不关。

## 做法

1. 宿主组件声明成员 private xxxController: CustomDialogController | null = null，打开处写 this.xxxController = new CustomDialogController({ builder: Dialog({...}) }); this.xxxController.open()；每次点击新建也用这个写法。
2. 一个公共 helper 服务多个弹窗时，让同一个成员字段直接接收 new 的结果，或在各分支里分别直接赋给各自成员，不先存 const 再按键分发。

## 可选检查

- 每个弹窗点一遍确定、取消和列表项，弹窗关闭且进程仍在

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 平台资源 android-36；框架源码 AOSP android-16.0.0_r1；appcompat 1.7.1、preference 1.2.1（官方源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕AlertDialog（框架与 androidx.appcompat 相同）的正、负、中按钮点击后，先发出该按钮的监听消息，随后无条件发消息关闭对话框：监听里没调 dismiss()、或 setXxxButton 传的监听是 null，对话框同样关闭（用 getButton(…).setOnClickListener 另换了点击监听的除外）
- 〔适用情境〕AlertDialog 的列表项：setItems、setAdapter 这类普通列表传了非 null 的监听时，点一项先回调监听、随后对话框自动关闭；监听传 null 时不挂点击处理，点项不关闭。setSingleChoiceItems、setMultiChoiceItems 点项最多回调监听（传了监听时），对话框不关
- 〔适用情境〕androidx ListPreference 的对话框：点某一项即按确定处理并 dismiss()，没有确定按钮（setPositiveButton(null, null)），只剩取消按钮
- 〔适用情境〕对话框主题和代码没有另设时安卓 Dialog 可取消：返回键会取消（cancelable 默认 true）；框架默认的对话框主题和 AppCompat 对话框主题下点对话框外部也会取消（windowCloseOnTouchOutside 为 true）；setCancelable(false) 后这两种都不关
- 〔原因〕ets-loader 编译 new CustomDialogController({ builder: X({…}) }) 时，把 builder 改写成一个闭包，闭包里先对新建的弹窗实例调 setController(目标) 再创建视图；目标取自这个 new 表达式的直接父节点：赋值表达式取左侧（this.xxx = new …），变量声明或属性声明取 this.<声明名>（const d = new … 得到 this.d），其他写法（直接 return、作函数实参、放在三元表达式里）不传控制器
- 〔原因〕控制器按局部变量写（const d = new CustomDialogController(…); d.open()，含把 d 赋给成员的写法）时，编译照常通过、弹窗能弹出，点弹窗内容里调 this.controller.close() 的按钮时抛 TypeError，应用退到桌面
- 〔做法第 1 步〕CustomDialogController 仅在作为 @CustomDialog 和 @Component struct 的成员变量、且在 @Component struct 内部定义时赋值才有效
- 〔做法第 1 步〕CustomDialogController 是全局声明、不用 import（API 7 起）：constructor(value: CustomDialogControllerOptions)、open()、close()；builder 是必填项（传 @CustomDialog 组件的构造调用）；close() 在弹窗已关闭时不生效
- 〔做法第 1 步〕@CustomDialog struct 里只有类型标注文本正好是 CustomDialogController 的无装饰器成员（controller: CustomDialogController 或 controller?: CustomDialogController）才会生成接收注入的 setController；标成 CustomDialogController | null 的不算，struct 里一个合格成员都没有时编译报错（10905211）
- 〔做法第 1 步〕一个 @CustomDialog 里声明两个及以上未初始化的 CustomDialogController 成员时编译给警告；要在弹窗里再开别的弹窗而传入多个控制器时，指向自己的那个控制器要声明在最后
- 〔做法第 1 步〕@CustomDialog 内容里的按钮点击不会自动关闭弹窗，文档示例在按钮的 onClick 里调 this.controller 的 close() 关闭
- 〔做法第 1、2 步〕全局控制器场景下对 controller 重新赋值后，无法再通过它关闭之前弹出的弹窗，文档建议重新赋值前先 close()
- 〔做法第 1 步〕CustomDialogController 构造参数不支持动态刷新（customStyle 设 true 并在内容组件上用状态变量绑定属性的写法除外）；builder 里要监听数据变化用 @Link 或 @Consume，@Prop、@ObjectLink 不适用
- 〔做法第 1 步〕点遮罩层（autoCancel 默认 true）、返回键或侧滑、ESC 会让弹窗退出，cancel 回调只在这几种退出时回调；autoCancel 设 false 只挡遮罩点击；要拦截返回等交互式关闭用 onWillDismiss（API 12 起）
- 〔做法第 1 步〕ArkUI 弹出框默认不是页面级弹出框：页面路由跳转时没有调 close() 的弹窗不会自动关闭
