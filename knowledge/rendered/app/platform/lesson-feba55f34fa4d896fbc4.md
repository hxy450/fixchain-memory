# 源端外链的启动封装找不到处理方就 Toast 时，目标 startAbility/openLink 拉起失败也给同一提示，不留空回调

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1（android.app.Instrumentation、android.app.Activity、android.widget.Toast、android.widget.ToastPresenter）；AOSP platform/frameworks/base main（NotificationManagerService）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕Android 的 Activity.startActivity 经 Instrumentation.execStartActivity 同步调用系统服务，再由 checkStartActivityResult 检查结果：START_INTENT_NOT_RESOLVED 或 START_CLASS_NOT_FOUND 时在调用线程同步抛 ActivityNotFoundException（Intent 带 component 的消息为 "Unable to find explicit activity class …"，否则为 "No Activity found to handle …"）；这条路径上框架只抛异常、不显示任何提示，提示由调用方 catch 后自己给；非 Activity 的 Context.startActivity（ContextImpl）同样经 execStartActivity 做这项检查，另在 Intent 没带 FLAG_ACTIVITY_NEW_TASK、也没指定启动任务 id，且 targetSdk 低于 N 或不低于 P 时先抛 AndroidRuntimeException
- 〔做法第 1 步〕Android 的 Toast.LENGTH_SHORT = 0、Toast.LENGTH_LONG = 1 只是两个时长档位；显示时长常量在系统服务 NotificationManagerService 里：SHORT_DELAY = 2000ms（注释 2 seconds）、LONG_DELAY = 3500ms（注释 3.5 seconds）。它排程隐藏时，getDuration() 为 LENGTH_LONG 取 LONG_DELAY、其余取 SHORT_DELAY，再经 AccessibilityManager.getRecommendedTimeoutMillis 取它与用户无障碍超时设置中较长的一个；由系统绘制的文字 Toast（TextToastRecord）再加 333ms 入场动画，前一条是文字 Toast 时再加 250ms（AOSP main）。android.widget.ToastPresenter 里的 4000ms、7000ms 只是窗口兜底超时（注释 exclusively used to guarantee window timeouts），不是显示时长
- 〔做法第 1 步〕UIContext.getPromptAction(): PromptAction（API 10 起）；PromptAction.showToast(options: promptAction.ShowToastOptions): void（API 10 起，参数错误抛 401，内部错误抛 100001）；ShowToastOptions.message: string | Resource，可直接传字符串资源；duration 单位 ms，不传时为 1500，取值范围 [1500, 10000]，小于 1500 取 1500、大于 10000 取 10000；promptAction 从 '@kit.ArkUI' 导入
- 〔原因 / 做法第 2 步〕UIAbilityContext.startAbility(want: Want, options?: StartOptions): Promise<void>（API 9 起；common、Want 从 '@kit.AbilityKit' 导入）只能在主线程调用；拉起失败经 Promise 返回错误对象：16000001 指定的 Ability 不存在（显式 Want 的 bundleName、moduleName、abilityName 不对或应用未安装），16000018 应用 API 版本大于 11 时显式跳转到其他三方应用（适用版本 12+），16000019 隐式启动找不到匹配的 Ability（适用版本 12+）；声明对 401 参数错误写 @throws，文档示例把入参错误放在调用外层的同步 try/catch、把业务错误放在 Promise 的 catch
- 〔做法第 2、4 步〕UIAbilityContext.openLink(link: string, options?: OpenLinkOptions, callback?: AsyncCallback<AbilityResult>): Promise<void>（API 12 起）只能在主线程调用，按隐式 Want 规则以 App Linking 或 Deep Linking 拉起；未设必选参数或 link 不是标准格式 URL 时直接抛出异常，参数校验通过后拉起目标方时的错误经 Promise 返回（错误码含 16000001、16000019 等）；不传 callback 时不接收被拉起方的返回结果
- 〔做法第 4 步〕wantConstant.Flags.FLAG_START_WITHOUT_TIPS = 0x40000000（API 11 起，wantConstant 从 '@kit.AbilityKit' 导入，写进 Want.flags）：通过隐式方式拉起应用、没有能匹配的应用时，系统默认弹出「暂无可用打开方式」提示框，设了这个标志不弹；文档只对隐式拉起写了这个提示框
- 〔做法第 4 步〕OpenLinkOptions（API 12 起，从 '@kit.AbilityKit' 导入）：appLinkingOnly?: boolean 默认 false，为 true 时没有与 App Linking 匹配的 UIAbility 就直接返回，为 false 时 App Linking 匹配不到就退化为 Deep Linking；hideFailureTipDialog?: boolean（API 21 起，默认 false）控制 Deep Linking 找不到应用时是否显示「暂无可用打开方式」弹窗，true 不显示，appLinkingOnly 为 true 时不生效
- 〔做法第 4 步〕openLink 只在 appLinkingOnly 为 false 的 Deep Linking 下拉起系统弹窗：只隐式匹配到一个应用时弹「想要打开」确认框，匹配到多个时弹应用选择框，目标应用未安装时弹「暂无可用打开方式」并返回失败；App Linking（scheme 为 https）在 appLinkingOnly 为 false 且目标应用未安装时跳转默认浏览器打开网页或应用市场；Deep Linking 的 scheme 为 https、http、file 时会拉起默认的系统浏览器；appLinkingOnly 为 true 时匹配不到一律静默返回失败、不弹窗
