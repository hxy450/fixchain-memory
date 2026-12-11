# 源文字 Toast 用默认底部位置时，显式传相对导航区的偏移并保留长短、文案和偏好

ID：`lesson-1fb1e4e32ac9bf34d7bf` · 版本：4

[本主题](index.md)

## 何时使用

源 Toast.makeText 或源共享入口沿用 Android 默认重力和偏移，而 Stage 封装或页面、ViewModel 直调 showToast 没传 bottom。目标统一了 duration、跳过源提示开关或丢掉文案加工时也适用。

## 适用情境

用于前台文字 Toast 的规格、公共封装和直接调用，区分框架默认位置与生效的调用方位置覆盖。

## 例外与边界

- 系统无障碍延时和排队是 Android 调度层行为。已有另外批准的队列或无障碍策略按其合同处理。

## 原因

两端的 Toast 虽可同在底部，距导航区的默认偏移各自独立。只匹配 duration 仍会让提示偏高，默认时长和未加工字符串也会丢失可见行为。

## 做法

1. 看到源 Toast.makeText、继承 showToast 或封装时，记录实际位置、时长类别、字符串表达式及显示开关。目标遗漏 bottom 且源为手持默认底部居中时走第 4 步。先沿调用展开原本允许提示的布尔偏好，按源默认值读取且允许时才显示。公共入口每次接消息和时长，标准 LENGTH_SHORT 用 2000ms、LENGTH_LONG 用 3500ms，源确有自定义时长和形态就分别保留。
2. 直接使用的资源可交给 showToast。需要大小写或拼接的部分先用当前应用配置解析到 string，再以源的参数顺序加工。Java 无参 toLowerCase() 按有效 Java 默认 Locale，有参分支按其显式 locale。只对源表达式标出的子串加工。
3. 前台 Stage 用调用方的 UIContext.getPromptAction().showToast({ message, duration, bottom })，普通路径 duration 接受 1500–10000ms。可共享的默认 bottom 由同一配置或公共入口提供，直调也使用同一位置规则。有生效的自定义定位时改走第 5 步。
4. 源端使用标准手持底部居中且未覆盖时，按参考选相对导航区的源偏移并显式传 bottom，固定配置可用常量。源设备实测位置已明确时，以相对于同一导航边界的距离校准。目标不含导航条时 bottom 对应窗口底，软键盘出现还按该 API 的实际避让核对。常规底部定位省略 alignment。
5. 源自身定位生效时，以实得重力、偏移及 margin 定实际锚边和距离。仍为底部居中时可用换算后的 bottom。确有另一锚点且目标参照区可表达时，API 12 起用 alignment 加 px 单位的 offset，此时省略 bottom。两端参照或键盘行为无法等效时按源布局用等效承载。系统绘制的 makeText 文本分支忽略 setGravity/setMargin，继续用其实际默认位置。

## 可选检查

- 实际触发一短一长和一条局部大小写的提示，核时长参数、资源语言和组合顺序。
- 自己写脚本同时核本次公共及直接调用的 源时长、文案加工和位置参数，只看默认化或掉链的项。量源与目标吐司底边到同一导航边界的距离。

来源支持：4 张卡 · 已知 3 次迁移（部分未记录） · 已知 3 个应用（部分未记录）

## 来源（按需复核）

- [case-16e909b950f12edb0251](../../../store/cases/case-16e909b950f12edb0251/28d112a27b9b47906a4e3406f86c88a5bea25e266e222866401d9558335f86b6.json) · 结论：diagnosis, recommendation:2
  卡片版本：`28d112a27b9b47906a4e3406f86c88a5bea25e266e222866401d9558335f86b6`
- [case-56a3f041703075bb802d](../../../store/cases/case-56a3f041703075bb802d/9d0b6f23346eae47f937bd9dc829def2a6bf4434a9a33cbea6756ecf7eb63cf1.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4
  卡片版本：`9d0b6f23346eae47f937bd9dc829def2a6bf4434a9a33cbea6756ecf7eb63cf1`
- [case-65c33c4172d6d208c5a5](../../../store/cases/case-65c33c4172d6d208c5a5/4e791966064653aae211dd9e75146c57c5901190c92a109e0510543ca7268152.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`4e791966064653aae211dd9e75146c57c5901190c92a109e0510543ca7268152`
- [case-f3d590ba381f544833aa](../../../store/cases/case-f3d590ba381f544833aa/325219ee0b387ba129bb7f81d453f59f12c49ab4a600282dca41d129b45ee3f4.json) · 结论：diagnosis, recommendation:2
  卡片版本：`325219ee0b387ba129bb7f81d453f59f12c49ab4a600282dca41d129b45ee3f4`
