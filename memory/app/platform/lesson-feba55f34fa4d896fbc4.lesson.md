# 源端外链的启动封装找不到处理方就 Toast 时，目标 startAbility/openLink 拉起失败也给同一提示，不留空回调

ID：`lesson-feba55f34fa4d896fbc4` · 版本：3

[本主题](index.md)

## 何时使用

规格提取、页面实现与接线阶段，把源端经应用自己的启动封装打开外部网页或应用的入口（列表点击、长按菜单、设置项、捐赠或反馈链接）迁成 startAbility/openLink 并确定拉起失败时的用户反馈时；复用或更换工程里已有的浏览器打开函数时

## 适用情境

源端调用点只是一行对启动封装的委托，失败处理写在封装方法体里：startActivity 抛 ActivityNotFoundException 时 catch 中记日志并显示短 Toast（文案取源端字符串资源），规格往往只写成功目的地。目标用 UIAbilityContext.startAbility（viewData 隐式 Want 或显式指定浏览器）或 openLink 打开，失败经 Promise 拒绝到达；工程里已有的打开函数可能把拒绝留在空回调或只写 hilog、注释称“静默等同 Android 捕获异常”，或改成暴露 onLaunchFailure 一类回调、由调用页负责提示。

## 例外与边界

- 源端拉起前先做可用性预检（resolveActivity、queryIntentActivities 一类）或无接收方时改走回退路径（换网页、换应用）的：按“预检、权限与无接收方回退逐段落成显式步骤”处理，失败提示只是其中一段
- 源端封装在 catch 里只记日志、不给用户提示的：目标同样只记日志，不新增提示

## 原因

Android 的 startActivity 找不到处理方时同步抛 ActivityNotFoundException，提示由封装的 catch 给出，调用点和规格里都看不到；目标的拉起失败落在 Promise 拒绝上。只读调用点或照抄已有的空拒绝回调时，失败分支被写成静默，还被注释当作与源端等价，后续入口再复制这份写法；只有设备上没有能处理该链接的应用时才出现，常规测试发现不了。

## 做法

1. 从调用点追到源端启动封装的方法体，规格与实现都把“无链接（另有提示）”“拉起成功”“有链接但无处理方（封装 catch 后 Toast）”分成三支；目标在拉起失败的分支用同一个字符串资源调用 UIContext.getPromptAction().showToast，时长按源端 LENGTH_SHORT/LONG 映射。
2. 在 async 函数里用 try { await context.startAbility(want) } catch 一处接住失败（openLink 同样写法），不只写 .catch：startAbility 的拉起失败经 Promise 拒绝返回（显式 Want 指向的 Ability 不存在为 16000001；应用 API 版本大于 11 时显式拉起其他三方应用为 16000018；隐式找不到匹配应用为 16000019；后两个码 API 12 起）；startAbility 的入参错误（401），以及 openLink 缺必选参数或 link 不是标准 URL 时，调用即抛异常，参数校验通过后的失败才经 Promise 拒绝。
3. 共享打开函数以 onLaunchFailure 一类回调把失败交给页面时，每个调用页都在回调里显示提示；页面没有现成的提示助手就直接调用 showToast，只写 hilog 不算接上。复用工程里已有的打开函数前回源端封装核对失败分支，空回调或只记日志的先改正再复用。
4. 隐式拉起找不到应用时（startAbility 的隐式 Want，如 viewData Want；openLink 在 appLinkingOnly 为 false、走 Deep Linking 时），系统默认先弹“暂无可用打开方式”提示框，拉起再以失败返回：源端只有应用自己的 Toast 时，startAbility 的 Want 在 flags 加 wantConstant.Flags.FLAG_START_WITHOUT_TIPS（API 11 起），openLink 设 OpenLinkOptions.hideFailureTipDialog 为 true（API 21 起），再由失败分支显示提示；这两项只关掉系统提示框，调用仍以失败返回。openLink 打开 https 链接、appLinkingOnly 为 false 且没有 App Linking 匹配的应用时，跳转默认浏览器打开网页或应用市场，不弹这个框。

## 可选检查

- 对失败提示有疑问时，让拉起以拒绝返回（如传入没有处理方的链接或模拟拒绝的 Promise），逐个入口确认只出现一次源端提示，拉起成功时不提示，空链接仍走它自己的提示

来源支持：4 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-1bd04e821d98ce0f8377](../../../store/cases/case-1bd04e821d98ce0f8377/bf436de2ae0b20746a60619090f8a99b07ac0ed1c03c65bafc5de91873640b29.json) · 结论：diagnosis, recommendation:2
  卡片版本：`bf436de2ae0b20746a60619090f8a99b07ac0ed1c03c65bafc5de91873640b29`
- [case-502236d33abfbc31bb74](../../../store/cases/case-502236d33abfbc31bb74/c4cd3920460c2bbb35b149c91e1cd5e3ee33ecc4b7649ebdd5a893bc131343e8.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`c4cd3920460c2bbb35b149c91e1cd5e3ee33ecc4b7649ebdd5a893bc131343e8`
- [case-abf33bed43c9e8444c0a](../../../store/cases/case-abf33bed43c9e8444c0a/d1c747a43bebfcc2546fb839ae850f179aae21465455f9d0d1d2d19937255935.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`d1c747a43bebfcc2546fb839ae850f179aae21465455f9d0d1d2d19937255935`
- [case-faf659872519f07c62c0](../../../store/cases/case-faf659872519f07c62c0/65e03c1fa5bb1c4f057785f372b0851ad6b569073936ba34dab49f49efd077ce.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`65e03c1fa5bb1c4f057785f372b0851ad6b569073936ba34dab49f49efd077ce`
