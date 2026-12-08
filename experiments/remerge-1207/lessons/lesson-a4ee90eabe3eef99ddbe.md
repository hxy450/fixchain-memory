<!-- lesson-a4ee90eabe3eef99ddbe · 由 lesson-b3bb0bc33f4caded78a2 那组卡重新归并 · 改写库里的 lesson-a4ee90eabe3eef99ddbe -->

# Android 逐 Activity 开关 NFC 前台派发时，UIAbility 管注册，标签只交当前启用的栈顶页

## 何时使用

迁移 Activity 或其基类在 onResume 开、onPause 关的 NFC 前台派发和 onNewIntent 处理，目标在同一个 UIAbility 的 Navigation 中切页时。

## 适用情境

源端各启用页面在恢复时设置待处理组件，收标签后可能按卡片技术或设备能力转信息页，全局持有可含任意技术的 Tag。目标把 Ability 级派发挂在单页隐藏回调，或在组件创建时注册页面监听并向所有监听者广播。

## 例外与边界

- 源端既未继承这段逻辑、也未自行开启派发的页面没有接收资格，应遮住下层的接收方。
- 源端清单声明的贴卡拉起由系统入口处理，沿其启停条件接 Want，与运行中前台派发各自接线。
- 多窗口或嵌套 Navigation 需按实际交互宿主选定接收方，以下栈顶判定针对同一 UIAbility 的单个导航栈。

## 原因

Android 的前台派发由已恢复的 Activity 开关，HarmonyOS 用 Ability 标识注册。组件在被覆盖时仍可能存活，基于实例存活的广播会投错页。把全局标签对象建模成单一技术会漏掉其他标签。

## 做法

1. 源端用 onResume/onPause 控制前台派发并经 onNewIntent 收卡，而目标让单页注册或注销 Ability 派发、或让被覆盖的组件继续收卡时，把系统注册与页面接收资格分开。
2. 在清单声明 ohos.permission.NFC_TAG。UIAbility.onForeground 以含实际 bundleName、abilityName、moduleName 的 ElementName 调 tag.registerForegroundDispatch，使用非空的 NFC_A、NFC_B、NFC_F、NFC_V 轮询集合，在 onBackground 或尚未注销的正常销毁路径用同一标识注销。
3. 用 onShown/onHidden 调 pageShown/pageHidden 更新资格和待处理页，派发时只查实际栈顶实例，空栈或栈顶无资格时结束投递。API 19 起把 onReady 中的 navDestinationId 与 getPathStack() 最后一项的 ID 对照，ID 不可用时由入栈参数把自有实例标识传给目的页，派发时用 getParamByIndex(size() - 1) 取栈顶标识。
4. 实际收到标签时才向命中的页面仿真源端的暂停、处理新 Intent、恢复序列。默认处理放在共享入口，按源条件在卡片技术或设备不支持时转信息页。
5. 全局保存通用的 tag.TagInfo，是否存在当前标签按它判断。页面需要专用技术能力时再根据标签的技术信息处理。
6. 基座或服务切片没有页面写权时，先提供登记、释放和默认投递入口，再按继承链与自身注册点逐页登记负责方及接线位置。验收时核对服务和页面的调用点都已落地。

## 可选检查

- 在启用页、未启用的栈顶页、返回后的启用页分别投递，核对单次接收者和待处理页。覆盖和退到后台分别验证页面释放与 Ability 注销，再用其他技术的标签核对在场判断。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 框架源码 android-36.1（Activity、NfcAdapter、Tag）。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 原因 / 做法第 1、6 步〕Android 的 enableForegroundDispatch(Activity, PendingIntent, IntentFilter[], String[][]) 由已处于 resumed 状态的 Activity 在主线程调用，disableForegroundDispatch(Activity) 应在其 onPause 返回前调用，注册的 PendingIntent 负责向对应前台接收方投递标签。
- 〔适用情境 / 做法第 4 步〕Android 会先暂停已 resumed 的 Activity，再向它调用 onNewIntent，等该回调完成才走 onResume，未处于 resumed 状态的实例可直接收到新 Intent，等实际恢复时再走 onResume。
- 〔标题 / 原因 / 做法第 1、2 步〕从 @kit.ConnectivityKit 导入 tag，从 @kit.AbilityKit 导入 bundleManager，再从 @kit.BasicServicesKit 导入 AsyncCallback，API 10 起可调用 registerForegroundDispatch(elementName: bundleManager.ElementName, discTech: number[], callback: AsyncCallback<tag.TagInfo>): void 与 unregisterForegroundDispatch(elementName: bundleManager.ElementName): void，两者要求 ohos.permission.NFC_TAG 并以同一 UIAbility 的 ElementName 配对，前者只在前台注册并异步交付标签，后者结束优先派发。
- 〔做法第 2 步〕前台派发文档要求 discTech 非空，轮询可选 tag.NFC_A = 1、tag.NFC_B = 2、tag.NFC_F = 4、tag.NFC_V = 5，本机 SDK 的参数注释从 NFC_A 说到 MIFARE_ULTRALIGHT，轮询允许值以文档明确列出的四项为准。
- 〔做法第 2 步〕从 @kit.AbilityKit 导入的 UIAbility 自 API 9 起提供 onForeground(): void、onBackground(): void 和 onDestroy(): void | Promise<void>，分别在首次或再次进入前台、转入后台及正常销毁时触发，进程被异常终止时不触发 onDestroy。
- 〔适用情境 / 原因 / 做法第 1、3 步〕Stage 下 NavDestination.onShown 与 onHidden 从 API 10 起分别在页面显示和隐藏时触发（API 21 起声明为 onShown(callback: Callback<VisibilityChangeReason>): NavDestinationAttribute 和 onHidden(callback: Callback<VisibilityChangeReason>): NavDestinationAttribute），自定义组件的 aboutToAppear 和 aboutToDisappear 对应创建与析构，同一实例仅被页面覆盖时不会析构。
- 〔例外与边界 / 做法第 3 步〕DIALOG 类型的目的页覆盖标准目的页时，下层可以保持显示且没有 onHidden，API 19 起 NavPathStack.getPathStack(): Array<NavPathInfo> 返回实际路由栈，条目的 navDestinationId?: string 与 onReady 取得的 NavDestinationContext.navDestinationId（API 12 起）标识同一导航实例。
- 〔做法第 3 步〕从 API 10 起，NavPathStack.size(): number 返回栈内条目数，getParamByIndex(index: number): unknown | undefined 按从零开始的索引读该页路由参数，无对应条目时返回 undefined。
- 〔做法第 4 步〕NavDestination.onActive(callback: Optional<Callback<NavDestinationActiveReason>>): NavDestinationAttribute 自 API 17 起在页面从非激活转为可操作时触发，覆盖组件移除也可引起激活，页面保持同一激活状态时不重复触发。
- 〔例外与边界〕NFC 标签的清单拉起由 Ability 的 TAG_FOUND 与 tag-tech 配置匹配并经 Want 传入，而 registerForegroundDispatch 在调用方的 UIAbility 前台注册标签回调。
- 〔标题 / 适用情境 / 原因 / 做法第 5 步〕Android 的 Tag.getTechList() 返回标签支持的全部技术，HarmonyOS 回调中的通用 tag.TagInfo.technology: number[] 同样能保存多个技术（该字段自 API 9 起可用）。
