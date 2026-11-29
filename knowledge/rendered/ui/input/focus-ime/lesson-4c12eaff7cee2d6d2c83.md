# 插入行后聚焦新行：焦点目标落在尚未创建的行组件上时，在该行编辑器就绪回调里应用，不只靠 @Monitor

## 何时使用

界面实现阶段，把源端“插入列表项后延后聚焦新行”转换为目标端按状态驱动的聚焦逻辑时

## 适用情境

源端新增列表项后用 RecyclerView.post 等新 ViewHolder 出现再 focusEditText；目标用共享状态（焦点行位置）标记焦点目标，逐行组件的 @Monitor 按组件 id 调 requestFocus，行内编辑器（如 RichEditor）在 onReady 之后才可操作。

## 原因

@Monitor 只在被监听值变化时触发；新行组件在焦点目标设定之后才创建，它的监视器看不到这次变化，焦点留在原行，随后的键入落进旧行；编辑器未就绪时调用 requestFocus 或设置光标同样不生效。

## 做法

1. 把焦点、光标与选区的应用写成一个以“编辑器已就绪”为前提的函数，在 @Monitor 回调和行编辑器的就绪回调（如 RichEditor.onReady）末尾都调用它，就绪时重放当前的焦点目标；函数里先让编辑器获焦、再设光标与选区（setSelection 在组件未获焦时不产生选中；UIContext.getFocusController().requestFocus 在当前帧转移焦点，紧接着设选区即可；focusControl.requestFocus 到下一帧才转移，用它时选区要等下一帧焦点转过去再设；不论用哪一个，RichEditor 没设 enableKeyboardOnFocus(false) 时代码获焦都会同时弹出软键盘）。

## 可选检查

- 点“添加条目”后不额外点击直接键入，确认文字落在新行；回车新增、删除空行后的焦点转移同样检查

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 源码 android-36.1；复核另比对 AOSP android-5.0.0_r1、android-6.0.1_r81、android-7.0.0_r1 的 View.post。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕View.post(Runnable)：View 已挂到窗口时把 Runnable 投进 UI 线程 Handler 的消息队列；还没挂到窗口时，Android 7.0（API 24）起先存进 View 自己的 RunQueue、等挂上窗口时才投递，Android 5.0 到 6.0（API 21–23）存进当前线程共用的 ViewRootImpl RunQueue、在这个线程下一次有窗口做遍历时投递；ViewRootImpl 排定遍历时先在消息队列放同步屏障，所以 requestLayout、invalidate 排定遍历之后投递的普通（非异步）消息，要等这次 measure、layout、draw 遍历做完才执行
- 〔原因〕@ComponentV2 自定义组件里的 @Monitor 在组件的状态变量初始化完成之后才生效、组件销毁时失效，生效之前发生的变化不会触发回调；生效以后，被监听的属性按严格相等（===）判为变化才触发，同一次事件里多次修改同一属性按初始值和最终值比较，一个 @Monitor 监听的几个属性在同一次事件里一起变化只回调一次
- 〔原因 / 做法第 1 步〕RichEditorAttribute.onReady(callback: Callback<void>)（@since 10）在 RichEditor 初始化完成后触发，初始化完成后组件才能正常响应输入和交互
- 〔原因 / 做法第 1 步〕RichEditorBaseController.setCaretOffset(offset: number): boolean（@since 10）设置光标位置；controller 没绑定组件、绑定的组件已释放，或 offset 超出全部内容范围时返回 false，设置不成功
- 〔做法第 1 步〕RichEditorBaseController.setSelection(selectionStart: number, selectionEnd: number, options?: SelectionOptions): void（@since 11，options 自 API 12 起）选中 [selectionStart, selectionEnd) 并高亮背板，两个都传 -1 全选、都传 0 清空选中；组件未获焦时调用不产生选中效果。菜单（API 12 起）：非 PC/2in1 设备上 options 省略（即 MenuPolicy.DEFAULT）时，已有手柄菜单不关、跟着调整位置，已有不带手柄的菜单不关、位置不变，原本没有菜单也不弹出；PC/2in1 设备上不论 options 取何值都不弹菜单，已有菜单会被关闭
- 〔原因 / 做法第 1 步〕按组件 id 申请焦点有两种：this.getUIContext().getFocusController().requestFocus(key: string): void（FocusController，@since 12）当前帧转移焦点，目标不可获焦、有不可获焦的祖先、不在组件树上或不存在时分别抛 BusinessError 150001、150002、150003；focusControl.requestFocus(value: string): boolean（@since 9）在下一帧渲染时转移焦点，目标存在、已挂上组件树且可获焦时返回 true，否则返回 false。参数是组件用 .id() 绑定的组件标识
- 〔做法第 1 步〕RichEditorAttribute.enableKeyboardOnFocus(isEnabled: boolean)（@since 12）只管 RichEditor 通过点击以外的方式获焦时是否主动拉起软键盘，默认 true：没设时 requestFocus、defaultFocus 让 RichEditor 获焦的同时弹出软键盘，设 false 时只获焦、不弹软键盘；不论设没设，点击获焦都会弹出软键盘
- 〔原因〕列表新增一项、并在同一次状态发布里把焦点目标指向这一项时，只由各行组件的 @Monitor 按焦点目标调用 requestFocus 的写法，设备上焦点停在原来那一行：紧接着键入的文字落进原行，新增的行保持为空
