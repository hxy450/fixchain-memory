# 自定义弹窗打开前软键盘已收起时先 clearFocus，否则关闭后焦点归还输入框会重新弹出键盘

## 何时使用

界面实现阶段，编写用 openCustomDialog 打开弹窗的公共宿主或封装、决定打开前如何处置页面焦点时

## 适用情境

源端用 AlertDialog 一类对话框，页面有输入框，用户收起键盘（输入框仍持焦点）后点按打开对话框；目标以 openCustomDialog（经 uiContext.getPromptAction() 调用）承载，TextInput 保持 enableKeyboardOnFocus 缺省值。

## 例外与边界

- 源端关闭对话框后本来就要弹出键盘

## 原因

弹窗关闭后焦点自动转回下层页面组件，TextInput 以单击以外方式获焦时非 TV 设备缺省拉起软键盘；安卓关闭对话框后键盘保持收起。

## 做法

1. 建弹窗前判断软键盘高度（取应用已订阅的 keyboardHeightChange 状态）：为 0 时先 uiContext.getFocusController().clearFocus()，键盘开着时不动焦点；清焦点后输入框关闭弹窗时不再带光标。
2. 把这一步收成一个方法，工程里每个自行调用 openCustomDialog 的入口都走它，不只改最常用的宿主。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1（android.app.Dialog、android.view.WindowManager）；AOSP android-16.0.0_r1（输入法服务 ImeVisibilityStateComputer、InputMethodManagerService）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1、2 步〕打开自定义弹窗的接口在 PromptAction 上：uiContext.getPromptAction().openCustomDialog(content: ComponentContent<T>, options?: promptAction.BaseDialogOptions): Promise<void>，或 openCustomDialog(options: promptAction.CustomDialogOptions): Promise<number>（返回弹窗 id），起始 API 12。
- 〔原因〕Dialog 属于焦点框架的层级页面：展示后立即抢占应用内焦点；关闭时焦点自动转到下一个可用的层级页面，非首次获焦的层级页面由上次获焦的节点获焦，即下层原输入框重新获焦。
- 〔原因〕TextInput 通过单击以外的方式获焦时是否主动拉起软键盘由 enableKeyboardOnFocus(value: boolean)（API 10 起）决定，未设置时 TV 设备为 false、其他设备为 true。
- 〔原因 / 做法第 1 步〕鸿蒙设备上，软键盘已收起而 TextInput 仍持焦点时打开 openCustomDialog 弹窗，关闭后焦点回到该输入框、软键盘再次弹出；打开前页面焦点已清除时，用取消或确定关闭后键盘保持收起。
- 〔做法第 1 步〕uiContext.getFocusController().clearFocus()（API 12 起）把焦点强制移到页面根容器节点，焦点链上其他节点失焦。
- 〔做法第 1 步〕输入框失焦时软键盘由下一个获焦组件决定去留，焦点转到不需要软键盘的组件（如页面根容器）时键盘收起；所以键盘开着时清焦点会把键盘收掉。
- 〔做法第 1 步〕window.Window.on('keyboardHeightChange', callback)（API 7 起）监听的是固定态软键盘：软键盘从本窗口唤出且与窗口有重叠区域时回调键盘高度（整数，单位 px）。它通知的是变化，订阅之前的状态拿不到；悬浮态键盘不在这个监听的范围内。
- 〔做法第 1 步〕BaseDialogOptions.focusable（API 19 起，默认 true）设 false 时弹窗不获取焦点：打开时不会收起已打开的软键盘，焦点保留在输入框；只有覆盖在当前窗口之上的弹窗才能获取焦点。
- 〔适用情境〕android.app.Dialog（含 AlertDialog）用自己的 PhoneWindow 显示，弹出和关闭它不改动下层 Activity 视图树里哪个控件持有焦点。
- 〔例外与边界〕安卓窗口的 windowSoftInputMode 为 stateAlwaysVisible 时，窗口从别的窗口拿回输入焦点时请求显示软键盘（系统记着的上一个获焦窗口仍是它时不再请求）；stateVisible 只在正向导航进入窗口时请求显示；targetSdk 28 及以上这两个值都只在当时获焦的控件是文本编辑器时生效。
