# 源壳键盘弹出时底栏只是被盖住、仍占布局时，目标移除底栏期间页面区限在原高度内

## 何时使用

应用壳实现阶段，把源端软键盘与底部导航栏的避让关系落到 ArkUI 壳布局时

## 适用情境

源端壳是 adjustResize，代码按 (键盘高度 − 底栏高度).coerceAtLeast(0) 给根布局加底边距，底栏始终在布局里、只是被键盘盖住；目标用 KeyboardAvoidMode.RESIZE，准备按键盘高度状态移除底栏、让页面区占剩余高度。

## 原因

移除底栏时页面区多拿到底栏的高度，键盘收起时又要交还；滚到底的内容被迫回移且不复位，键盘弹出时的静态画面看不出。

## 做法

1. 按键盘状态移除底栏时，同时给页面区设最大高度 = 窗口高 − 顶部避让 − 底栏高 − 底部避让（取壳的实际底栏与避让值；页面区本身是 layoutWeight(1) 的子项时，在外面套一层 Column 承担 layoutWeight，最大高度用 constraintSize 设在里层页面上），使键盘弹出、收起的每个时刻页面区都不占用底栏的位置。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕安卓 windowSoftInputMode=adjustResize 时系统把 ime() 计入传统的 system window insets：应用没走 edge-to-edge（内容仍按 system window insets 让位）时，窗口内容缩到键盘上方，内容里的底部栏跟着停在键盘上面而不是被盖住；窗口带 FLAG_FULLSCREEN 时 adjustResize 被忽略；该取值自 API 30 起废弃
- 〔适用情境〕targetSdk 35 及以上的应用在 Android 15 及以上、主题没有另设退出项时被强制 edge-to-edge，内容要由应用按 WindowInsets.Type.ime() 自己避让；targetSdk 35 可在主题里用 windowOptOutEdgeToEdgeEnforcement 退出，targetSdk 36 及以上在 Android 16 及以上退出无效（在 Android 15 上仍可退出）
- 〔原因 / 做法第 1 步〕页面键盘避让模式默认 KeyboardAvoidMode.OFFSET（上抬）；用 uiContext.setKeyboardAvoidMode(KeyboardAvoidMode.RESIZE)（API 11，从 '@kit.ArkUI' 导入）后页面按键盘压缩：百分比宽高跟着压缩，直接设定的宽高按原值布局，expandSafeArea([SafeAreaType.KEYBOARD],[SafeAreaEdge.BOTTOM]) 不生效；该设置对 Dialog、Popup、Menu、BindSheet 等弹窗类组件无效
- 〔原因〕RESIZE 避让下，页面区靠 layoutWeight 占剩余高度、又按键盘高度状态移除下方固定栏时，设备上键盘弹出时的静态画面看不出异常，打开再收起键盘后原本滑到底的列表内容下移且不自动复位
- 〔做法第 1 步〕constraintSize({ minWidth?, maxWidth?, minHeight?, maxHeight? }) 把组件尺寸限制在范围内，优先级高于 width、height，单位 vp
- 〔做法第 1 步〕Row/Column/Flex 里 layoutWeight 大于 0 的子组件按权重分主轴剩余空间，分配时忽略自身的 width/height 设置，保留 minWidth/minHeight 约束
- 〔做法第 1 步〕取高度用的接口单位都是 px：窗口高 window.getWindowProperties().windowRect.height；window.getWindowAvoidArea(type) 返回 AvoidArea，状态栏取 AvoidAreaType.TYPE_SYSTEM 的 topRect.height，底部导航区域取 TYPE_NAVIGATION_INDICATOR 的 bottomRect.height（三键导航显示时该避让区域始终存在）；作布局值前用 uiContext.px2vp 换算
- 〔做法第 1 步〕window 的 on('keyboardHeightChange')（API 7）在固定态软键盘从本窗口唤出且与窗口重叠时回调键盘高度，整数、单位 px
- 〔做法第 1 步〕window 另有键盘动画事件：on('keyboardWillShow'/'keyboardWillHide')（API 20，动画开始前；WillHide 在固定态切成悬浮态时也触发）和 on('keyboardDidShow'/'keyboardDidHide')（API 18，动画完成后），回调参数 KeyboardInfo，能力受限的设备上返回错误码 801
