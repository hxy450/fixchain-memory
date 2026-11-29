# 只收键盘不清焦点用 hideTextInput：show/hideSoftKeyboard 需系统权限，stopInputSession 会让输入框失焦

## 何时使用

界面与服务实现阶段，把 InputMethodManager 的显示、隐藏软键盘调用迁到 IMEKit 或 ArkUI 输入组件时

## 适用情境

源端用 InputMethodManager.hideSoftInputFromWindow 只收键盘、焦点仍留在输入框，或用 showSoftInput 弹键盘；规格写“inputMethodController，具体方法实现期核实”；目标是三方应用，调用方可能依赖输入框的焦点态。

## 例外与边界

- 源端收键盘时同时 clearFocus：此时结束编辑并失焦正是源端语义

## 原因

@ohos.inputMethod 的 InputMethodController 中几组方法副作用不同：showSoftKeyboard/hideSoftKeyboard 需要系统权限 ohos.permission.CONNECT_IME_ABILITY，三方应用调用被拒，catch 吞掉后键盘不受控；stopInputSession 结束输入会话并使编辑框失焦，依赖焦点的工具栏状态随之翻转；hideTextInput 只隐藏键盘。

## 做法

1. 写前在 SDK 的 @ohos.inputMethod.d.ts 核对所选方法的 @permission、@systemapi 与对焦点和会话的影响；只收键盘、保留焦点用 hideTextInput()（它和 showTextInput 要配对使用：收起后需要再输入时，先调 showTextInput 重新进入编辑状态；输入框仍在焦点上，不会再经获焦拉起键盘），弹出用 showTextInput() 或让 TextInput 自身获焦拉起；源端同时清焦点时才用 stopInputSession。 hideTextInput 在键盘已收起（如用户按返回键收起后）、编辑框失焦、从未获焦或输入法客户端未绑定时以 12800003 或 12800009 reject（两码的说明有重叠：12800003 含编辑框未获焦、没有编辑框绑定输入法，12800009 是当前应用未绑定输入法或客户端已解绑，同一场景报哪一码文档没有写明），不是静默成功：封装成收键盘 helper 时只把这两码视为已收起，其余错误照抛并转成带 message 的 Error。
2. 规格要求“实现期核实”而检索无结果时，继续查 d.ts 声明，不用 catch 吞掉调用失败收口；失败分支打日志，保持可观察。

## 可选检查

- 有设备时收起键盘后看焦点回调或 hilog，确认输入框仍处于聚焦。

来源支持：2 张卡 · 已知 1 次迁移（部分未记录） · 已知 1 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 源码 android-36.1（android.view.inputmethod.InputMethodManager）；未用平台资源和依赖库。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕安卓 InputMethodManager.hideSoftInputFromWindow 从当前接收输入的窗口请求隐藏软键盘，本身不清除视图焦点
- 〔原因 / 做法第 1 步〕InputMethodController.hideSoftKeyboard、showSoftKeyboard 需要 ohos.permission.CONNECT_IME_ABILITY，仅系统应用可用，三方应用调用时以 201（权限校验失败）报错
- 〔原因 / 做法第 1 步〕文档写明 InputMethodController.stopInputSession 结束当前输入会话并隐藏软键盘；hideTextInput 隐藏软键盘、让编辑框退出编辑状态，但不解除与输入法的绑定，之后要先调 showTextInput 才能再进入编辑状态
- 〔原因 / 做法第 1 步〕设备上调 stopInputSession 后编辑框失焦（hilog 可见），调 hideTextInput 只收起键盘
- 〔做法第 1 步〕InputMethodController.showTextInput 有三个重载：showTextInput(): Promise<void> 与 showTextInput(callback: AsyncCallback<void>): void 自 API 10，showTextInput(requestKeyboardReason: RequestKeyboardReason): Promise<void> 自 API 15；三者都在编辑框没有获焦、没有编辑框绑定当前输入法或 IPC 失败时抛 12800003，在输入法客户端未绑定（input method client detached）时抛 12800009，输入法管理服务异常时抛 12800008
- 〔做法第 1 步〕InputMethodController.hideTextInput(): Promise<void> 与 hideTextInput(callback: AsyncCallback<void>): void 都自 API 10，@throws 写在声明行之上：12800003（input method client error：编辑框未获焦、没有编辑框绑定当前输入法、IPC 失败）、12800008（输入法管理服务异常）、12800009（input method client detached）；错误码文档里 12800003「客户端应用异常」写的可能原因是应用没有获得焦点、应用客户端服务异常导致输入法与应用断连、传输数据超过约 1MB 等导致 IPC 失败；12800009「输入法客户端未绑定」写的可能原因是当前应用未绑定输入法时执行了 showTextInput、hideTextInput 等操作；声明里 12800003 的说明含「没有编辑框绑定当前输入法」，两码的适用情形有重叠，文档没有写同一场景报哪一码
- 〔做法第 1 步〕在 HarmonyOS 模拟器上，用户在输入框输入文字、按返回键收起软键盘之后，再调 inputMethod.getController().hideTextInput()，Promise 被拒绝，hilog 记 HideTextInput not bound，await 它的调用方随之中断；卡里没有记下这次的错误码是 12800003 还是 12800009
- 〔做法第 1 步〕在 HarmonyOS 模拟器上，hideTextInput 拒绝时给出的 BusinessError 用 String(error) 转成字符串得到 [object Object]，界面上看不到错误码和错误信息
- 〔做法第 1 步〕输入法接口的回调和 Promise 给出的错误对象类型是 BusinessError（import { BusinessError } from '@kit.BasicServicesKit'），声明为 interface BusinessError<T = void> extends Error，带 code: number 与可选的 data?: T，message、name 来自 Error
