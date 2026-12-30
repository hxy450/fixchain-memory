# 进页即聚焦的输入框在 if/ForEach 动态挂载的组件里时，挂载后 requestFocus

## 何时使用

界面实现阶段，决定源页面“进页即聚焦输入框（并弹键盘）”在 ArkUI 里由什么触发时

## 适用情境

源页面由代码对输入框调 requestFocus/showSoftInput（如仅新建态）；目标输入框位于自建路由栈、覆盖层等用 if/ForEach 挂到已显示页面上的自定义组件里，不是随 Page、NavDestination、弹窗这类层级页面首次展示。

## 例外与边界

- 输入框随新创建的层级页面（Page、NavDestination、弹窗等）首次展示时，用 defaultFocus 指定默认焦点即可

## 原因

defaultFocus 只指定层级页面首次展示时的默认焦点（OpenHarmony 文档 ts-universal-attributes-focus.md 的 defaultFocus 节、arkts-common-events-focus-event.md 默认焦点节）；组件动态挂到已显示页面上时没有这一时机，写了也不获焦，用户要先点一下输入框。

## 做法

1. 不只写 defaultFocus：给输入框设每个页面实例唯一的 id，组件挂载完成后延时调 getUIContext().getFocusController().requestFocus(id)，调用时确认该页仍在最上层；源端的进页条件（如仅新建态）照搬。
2. 源端同时弹键盘的，TextInput 的 enableKeyboardOnFocus 保持 true（API 10 起默认 true，TV 默认 false），代码获焦即拉起输入法。

## 可选检查

- 从入口进一次新建页，不点任何控件看输入框有没有光标；代码里有 defaultFocus 或 requestFocus 不算已核实。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 原因〕defaultFocus 设置当前层级页面的默认焦点，只在层级页面初次创建、第一次进入时生效
- 〔适用情境 / 例外与边界〕层级页面指普通页面、全屏模态、半模态、Dialog、Menu、Popup、NavBar、NavDestination 等容器；自定义组件本身没有获焦能力，用 if/ForEach 挂到已显示页面上的自定义组件不是一个新的层级页面
- 〔原因〕层级页面里没有组件设 defaultFocus(true) 时，API 11 之后默认焦点在页面根容器上（输入框不会自动获焦），API 11 及之前是首个可获焦的非容器组件
- 〔做法第 1 步〕主动获焦用 this.getUIContext().getFocusController().requestFocus(id)（API 12 起），签名 requestFocus(key: string): void，key 是组件的 id，当前帧生效；失败时抛 BusinessError：150001 组件不可获焦、150002 祖先节点不可获焦、150003 节点未挂树或不存在
- 〔做法第 1 步〕组件 id 的唯一性由使用者保证，框架不保证
- 〔做法第 1 步〕onAppear 在组件挂载显示后触发，回调时机有可能在组件布局渲染之后；onAttach（API 12 起）在挂树时、布局渲染前回调
- 〔做法第 1 步〕requestFocus 不能跨窗口或跨 ArkUI 实例申请焦点，但可以跨层级页面申请焦点
- 〔做法第 1 步〕文档把“转场动画过程中父组件不可获焦”列为组件获焦失败的常见原因之一（写在 Web 组件获焦一节）
- 〔做法第 2 步〕焦点经代码转到系统输入框（TextInput、TextArea、Search、RichEditor）时软键盘默认自动弹出；enableKeyboardOnFocus(false) 时只有点击、按键走焦才弹系统软键盘；接了外接物理键盘时不弹系统软键盘
- 〔做法第 2 步〕enableKeyboardOnFocus(value: boolean) 自 API 10 起支持；未设置时 TextInput 在 TV 设备默认 false、其他设备默认 true，TextArea、Search 文档写默认主动拉起软键盘
- 〔适用情境〕Android 的 InputMethodManager.showSoftInput(view, flags) 要求 view 自身有焦点且所在窗口有窗口焦点，否则调用失败、返回 false
