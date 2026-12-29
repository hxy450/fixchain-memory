# Compose AlertDialog 改自绘遮罩面板时，遮罩取 Activity 主题的窗口变暗量，面板限在平台默认对话框宽内

ID：`lesson-4f1badb72b1ff2cd3628` · 版本：3

[本主题](index.md)

## 何时使用

界面实现与视觉返修阶段，把 Compose Material3 AlertDialog 或 Compose Dialog 改成页内 Stack 遮罩加自绘面板（或 openCustomDialog），确定遮罩浓度、面板宽度和点外、返回关闭时；同一宿主页承载多个对话框、要共用遮罩与宽度写法时

## 适用情境

源端调用 Compose AlertDialog 或 Dialog，没传 DialogProperties 或只用默认值，调用处没有遮罩色和面板宽度：背景变暗由 Android 对话框窗口提供，面板宽度受平台默认对话框宽限制。页面规格只写对话框结构与显示条件；目标在同一宿主页用 Stack 叠遮罩与多个面板，首个弹窗写下的遮罩色和左右边距容易被其他弹窗照搬。 也包括目标自绘卡片里的标题、滚动内容或按钮行写 width('100%')，而 openCustomDialog 没给 width。

## 例外与边界

- 源端 DialogProperties 设了 usePlatformDefaultWidth = false，或给对话框内容传了宽度修饰符时，面板宽按源端设置算，不套做法第 3 步。
- 源端 DialogProperties 设了 scrimAlpha（androidx.compose.ui 的 ui-android 1.13.0 版本起才有）时，变暗量取这个值。

## 原因

Compose 对话框的遮罩和宽度不写在调用处：变暗量来自对话框窗口主题的 backgroundDimAmount，跟 Activity 的 XML 主题走，不跟 Compose MaterialTheme；面板宽是平台默认对话框宽，不是屏宽减两侧固定边距。凭设计规范的 scrim 不透明度或屏宽减边距填写，背景比源端亮、面板比源端宽，同页其他弹窗照搬后一起偏离。目标卡片只设最小、最大宽时还要看子项：写百分比宽的子项按祖先的百分比参照排版，比卡片宽、居中后两侧溢出。

## 做法

1. 遮罩照 Android 对话框窗口的变暗量写，不取设计规范的 scrim 不透明度或工程里现成的半透明色：Compose Dialog 的窗口主题取 Activity 主题的 android:dialogTheme。应用没另设 dialogTheme 时，变暗量取 Activity 主题的 backgroundDimAmount——平台 Material、AppCompat、MaterialComponents 主题为 0.6，com.google.android.material 1.12.0 版本起的 Theme.Material3 系主题为 0.32（1.11.0 及更早为 0.6），应用主题另设时取另设的值。Activity 主题是 Theme.DeviceDefault、Theme.DeviceDefault.Light 或 Theme.DeviceDefault.DayNight 时，对话框主题自带 0.6，不随 Activity 主题变。应用另设了 android:dialogTheme 时，取那份主题叠在 Activity 主题上之后的 backgroundDimAmount。手机、平板配置下深浅色的变暗量相同。
2. 蒙层色放进一个颜色资源（变暗量 0.6 的黑为 #99000000，换算是 0.6 × 255 ≈ 0x99；变暗量 0.32 的黑为 #52000000，换算是 0.32 × 255 ≈ 82 = 0x52；别的变暗量同样取 变暗量 × 255 四舍五入作 alpha），页内遮罩与 openCustomDialog 的 maskColor 都显式引用它（openCustomDialog 不设 maskColor 时默认值是 0x33000000），同一宿主承载的多个对话框共用这一个资源。
3. 面板宽：DialogProperties 的 usePlatformDefaultWidth 没另设时为 true，对话框窗口宽为 WRAP_CONTENT，系统先在平台 config_prefDialogWidth 的宽度内量内容（常见手机竖屏、横屏为 320dp，屏幕尺寸为 large 而最短边不到 600dp 的为 440dp，最短边 ≥600dp 的平板为 580dp；屏幕可用宽不超过这个值时按屏幕可用宽量），material3 的 AlertDialog 再把面板限在 280dp 到 560dp：内容较宽时面板宽取这两个上限中较小的（手机上 320dp，平板上 560dp），内容较窄时按内容宽、不窄于 280dp；应用主题和 dialogTheme 都没另设 windowMinWidthMinor、windowMinWidthMajor 时，对话框窗口不另加最小宽。卡内子项都按自身内容定宽时，目标面板不写固定宽度，用 constraintSize 设 minWidth 280vp、maxWidth 取同一规则下的上限（手机 320vp，最短边 ≥600vp 的平板 560vp，其余窗口照上面的分档取），宽度随内容。源内容含 fillMaxWidth（内容撑到上限）或目标子项写了百分比宽、而承载它的弹窗没设 width 时，卡片改给显式 width（取同一分档上限且不超过窗口宽）：卡片只设 min/max 时，子项的 width('100%') 不以卡片的 maxWidth 为参照，会比卡片宽、两侧被裁。目标不写成宿主宽度 100% 减固定边距，也不照搬同页已有弹窗的边距写法，承载多个对话框时逐个按这条定宽。
4. 点外与返回：DialogProperties 没另设时 dismissOnClickOutside、dismissOnBackPress 都为 true，点面板外、按返回键都调 onDismissRequest，点 confirmButton、dismissButton 不调；遮罩点击与返回处理都接到源端 onDismissRequest 的处理，面板自身消费点击，面板内的点击不落到遮罩。

来源支持：3 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-31bcccdd98d785f7f30b](../../../../store/cases/case-31bcccdd98d785f7f30b/38c37fb2eb2b0a561a19fbe278dc7d622e13e22392950abdc864c9b1307323a9.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`38c37fb2eb2b0a561a19fbe278dc7d622e13e22392950abdc864c9b1307323a9`
- [case-4be7553199c9d11bd252](../../../../store/cases/case-4be7553199c9d11bd252/d0f5007718070f55d6d24efb63d6c4ee2fb39e0d945af580487120aea8281821.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`d0f5007718070f55d6d24efb63d6c4ee2fb39e0d945af580487120aea8281821`
- [case-53ff9dc6034bcaca7072](../../../../store/cases/case-53ff9dc6034bcaca7072/b662bff6c603ffef741e9a2c564bc6a35107ddfc249070c6d46643eb163d188d.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`b662bff6c603ffef741e9a2c564bc6a35107ddfc249070c6d46643eb163d188d`
