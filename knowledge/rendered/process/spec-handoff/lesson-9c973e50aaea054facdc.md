# 平台差异只收敛确实做不到的那一步：写“无对等”前查证并记录，替代方案只作用于源端同一路径，其余出口、分支与回退照源端保留

## 何时使用

规格提取与计划决策阶段，为源端平台专有能力（系统派发入口、商店跳转、系统设置深链、跨应用拉起、设备能力探测、运行时开关、画中画等系统窗口能力、系统取色、后台执行与通知动作），或目标没有现成组件的视觉与交互效果，登记平台差异、skip 或“已批准不可用”时；实现阶段消费这类差异决策时

## 适用情境

源端某条链路里只有个别步骤在目标平台确实做不到（如第三方不能运行时启停 skill、查询任意他包的安装与运行状态），规格或台账却把整条入口判为“无对等”、把按钮出口改成说明文案、把不同探测结果合并成一个分支，或把替代开关接到源开关不影响的路径；计划汇总行把只批给少数能力的降级泛化到其他能力；实现者再把差异决策扩展到决策未列明的行为（如整段富文本链接都不实现）。“已查证”的说法可能没有对应的查询记录，或依据只是本地参考文件检索无命中、凭记忆断言。也包括目标只是没有现成组件或同名 API、可用滚动回调或 Canvas/Path 等通用能力组合实现的效果，被写成“简化为固定形态”；源码自带版本门槛与“不支持时回退”分支的能力被整体删除；源端检测手段在目标没有同名对应，被判定的状态却可以观察；子代理回执标为“存疑”的推断，或上游 skip-list 里的一句“无 API”，被下游升级为定论或改写成“d.ts 无对应条款”的依据。也包括反向情形：SDK 声明里有同名隐式 Want action 常量就写成可映射。

## 例外与边界

- 决策记录明确批准了更大范围的收敛，并写明理由与用户可见影响
- 命中的接口是系统接口（声明标 @systemapi，文档写“此接口为系统接口”）而目标是普通应用（签名配置里应用类型为 hos_normal_app，新建工程默认如此）时，普通应用调用会以 202 失败，DevEco 自带的 public SDK 也不含这些接口：这一步按做不到登记并保留源端的失败回退，不作为“该接口 + 回退”交审批；已弃用或需权限的接口仍按第 2 步交审批

## 原因

“不能动态禁用”推不出“整条入口无对等”，“不能查询他包状态”推不出“不需要商店跳转”，“检测手段没有同名 API”推不出“行为删除”，“没有现成组件或同名 API”也推不出“只能简化”；差异范围一旦写大，下游会照单删掉源端仍可实现的出口、分支和回退，或把开关接到错误路径（关掉开关后前台功能也失效）。未执行的查证、子代理标为存疑的推断和汇总行里的泛化，经过转述都会被后续阶段当作已批准事实。来源中一个应用三处如此：清单声明的贴卡拉起入口被判为无对等、自启动开关改成了前台派发闸门；商店、设置深链与拉起他应用的出口被收敛为说明文本，“有 NFC 无 MFC”与“无 NFC”合并成同一分支；只涉及外跳出口的差异被扩大成正文链接都不实现。另一应用的计划汇总行把仅限认证、广告、微信的降级写成“地图执行已批准不可用”。

## 做法

1. 平台差异只收敛做不到的那一步（如他包状态恒为未知；已知应用是否已装仍可用 bundleManager.canOpenLink 探测它注册的专有 scheme（这个 scheme 要列在 entry 模块 module.json5 的 querySchemes 里，否则抛 17700056；返回的是有没有已装应用能打开这个链接），不算做不到），源端按钮出口与回退链原样保留为“尝试 + 失败回退”（如 market:// 失败转 https 网页、设置子页失败退设置首页、拉起失败静默）；源码自带版本门槛或“不支持时回退”分支的能力，映射为“能力探测 + 原回退”，相关设置项的可用状态绑定探测结果。
2. 写“无对等/HARD-DIV/已查证”前，实际查项目 SDK 的 d.ts（ets/api、hms/ets/api 与 kits 导出，按能力关键词检索）、平台 skills 与能力文档，以及工程内现有的 startAbility、viewData 用法；把检索词、命中模块及其 @since、@deprecated、@systemapi、@permission 标注写进映射行。隐式 Want 的 action 常量（wantConstant 里的动作名）在 d.ts 命中只证明名字存在，推不出有应用接收：判“可映射”以接收方 module.json5 的 skills 声明（bm dump -n 包名）或 aa start 实拉为准；拉不起时改用系统应用实际声明的 action 加 uri scheme（例：不带号码打开拨号盘用 ohos.want.action.viewData + uri 'tel:'，ohos.want.action.dial 在模拟器上没有应用接收），不因常量拉不起就写无对等；没有设备时映射行直接写 viewData 加对应 scheme 的写法并列为设备验证项。只检索了本地参考文档、映射表或凭记忆得出的“没有条目”，记为未查证，不升级为裁剪、HARD-DIV 或替代形态（例：固定桌面快捷方式、geo: 隐式拉起、整应用重启，在公开 SDK 中分别有 productViewManager.requestNewPinShortcut（HarmonyOS 专有接口，5.0.2(14) 起）、bundleManager.canOpenLink（API 12 起，链接的 scheme 要列在 querySchemes 里）、ApplicationContext.restartApp（API 12 起））。查不到就登记待定、交决策关口，不引用未执行的查证。只命中已弃用、仅系统可用或需权限的接口时，在决策中写出风险、失败回退与真机验证项，供审批在“降级”与“该接口 + 回退”之间选择，不写成无对等。实现前拿不到审批结论（如无人值守运行）、任务要求完整复刻、且该接口普通应用可调用时，按“该接口 + 源端回退”实现并登记风险待确认，待批期间不默认落成隐藏开关、写死禁用或静态形态。决策关口收口时核对依据真实存在，并与同类裁决保持一致。
3. 目标只是没有现成组件或同名 API 时，先核对能否用通用能力组合实现（滚动回调加高度动画、Canvas/Path 自绘与动画、锚点加纯计算）；能实现就写成实现项并附源端参数，不登记平台差异。源端判定手段没有同名对应时，先写出用户可观察的条件与效果，再找目标上能观察到同一状态的信号。
4. 子代理回执标为“存疑/待定夺”的平台结论，以及上游 skip-list 或台账里的一句“无 API”，在写入台账、升级为 HARD-DIV 或引作本文依据之前自己补查一次；依据只引用本次实际读到的 d.ts 段落、skill 原文或参考条目，不把转述改写成“d.ts 无对应条款”。
5. 为平台差异设计替代开关或替换探测机制时，先列出源开关、源判据实际影响的路径与各返回分支的副作用；替代只作用于同一路径，只换判据、不合并分支，并在差异条目与验收中写明哪些路径不受影响。
6. 计划或台账写“执行已批准不可用 UX”一类汇总前，逐项核对所引决策是否覆盖该能力；不在内的单列为接入任务或待批决策。
7. 实现者只按差异条目列明的出口收敛；条目没覆盖的行为照源端实现，确需降级时登记为显式偏离或占位，不写成已实现。收到与源端基类行为冲突的开关接口位（如源端无条件开启前台派发，接口却要求按开关注册）时，回报规格冲突。差异决策的前提可以就地核对时（手边 SDK 声明里查得到所称不存在的接口，或理由只有成本、复杂度），回报决策冲突，不照写恒定状态、无效设置行或最小降级。

来源支持：41 张卡 · 已知 10 次迁移（部分未记录） · 已知 10 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 android-36.1 的平台资源；android-36.1 的源码；AOSP android-16.0.0_r4（BroadcastController、core/res/AndroidManifest.xml）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1 步〕Settings.ACTION_NFC_SETTINGS 的说明写明：有些情况下可能没有匹配的 Activity，调用方要自行防范
- 〔做法第 1、2 步〕bundleManager.canOpenLink(link: string): boolean（import { bundleManager } from '@kit.AbilityKit'；API 12 起，同步返回）判断给定链接能否打开：按隐式 Want 的匹配规则看已装应用里有没有能打开它的，返回 true 或 false，不指明是哪个应用；链接的 scheme 要写在 entry 模块 module.json5 的 querySchemes 里（每项不超过 128 字节，API 20 及以前最多 50 个、API 21 起最多 200 个），不在里面时抛 17700056，链接格式有误时抛 17700055；它不支持判断以 App Linking 方式跳转的目标应用是否可访问
- 〔何时使用 / 做法第 1 步〕PiPWindow.isPiPEnabled() 返回当前系统是否启用了画中画
- 〔适用情境 / 做法第 5 步〕NfcAdapter.getDefaultAdapter(context) 在设备没有 NFC 适配器时返回 null（android-36.1 源码里即设备既没有 FEATURE_NFC、也没有任何主机卡模拟或 NFC 无线充电特性，或取不到 NFC 系统服务）；设备有 NFC、只是被用户关掉时，它不看开关状态，照样返回适配器对象，开没开由 isEnabled() 判断（返回 false 时 NFC 硬件不收发任何 NFC 通信）；context 为 null 或没有关联应用时抛 IllegalArgumentException
- 〔做法第 2 步〕ApplicationContext.restartApp(want) 重启应用并拉起指定的 UIAbility，重启时不触发 onDestroy；应用不在界面顶层时抛 16000053，目标不属于本应用或不是 UIAbility 时抛 16000063，两次重启间隔不足 3 秒时抛 16000064
- 〔做法第 2 步〕productViewManager.requestNewPinShortcut(context, tid) 在用户拒绝添加快捷方式时以 1006620007 失败；它是 HarmonyOS 专有接口，声明在 hms 下，标 @since 5.0.2(14)
- 〔何时使用 / 做法第 2 步〕wallpaper.getColors（Promise 和 AsyncCallback 两种重载）与 wallpaper.on('colorChange') 在公开 SDK 声明里仍然存在，都标 @deprecated since 9
- 〔做法第 2 步〕真机上调用已标弃用的 wallpaper.getColors 能取到壁纸主色，以它为种子生成的动态配色在界面上生效
- 〔做法第 2 步〕reminderAgentManager.publishReminder 的声明标 @permission ohos.permission.PUBLISH_AGENT_REMINDER，调用需要这个权限
- 〔做法第 3 步〕List 的 onScrollFrameBegin 在每帧滚动开始前回调，offset 是这一帧将要滚动的量（单位 vp），回调返回的 offsetRemain 是实际让列表滚动的量
- 〔做法第 3 步〕平台插值器 @android:interpolator/fast_out_slow_in 是 pathInterpolator，控制点为 (0.4, 0)、(0.2, 1)；objectAnimator 的 valueType=pathType 表示取值是路径字符串，用于 AnimatedVectorDrawable 的路径形变
- 〔做法第 3 步〕ArkUI 的 Curve.FastOutSlowIn 是 cubic-bezier(0.4, 0.0, 0.2, 1.0)
- 〔做法第 3 步〕三键导航时，TYPE_NAVIGATION_INDICATOR 避让区的 bottomRect.height 为 0，三键导航栏的高度落在 TYPE_SYSTEM 避让区的底部
- 〔做法第 3 步〕ApplicationInfo.appProvisionType 是应用签名证书文件的类型，取 'debug' 或 'release'；从 bundleManager 取自身 BundleInfo 时要带 GET_BUNDLE_INFO_WITH_APPLICATION，返回的 bundleInfo 才含 applicationInfo
- 〔做法第 5 步〕PackageManager.setComponentEnabledSetting(componentName, newState, flags) 设置的是包内单个组件（activity、receiver、service、provider）的启用状态，覆盖该组件在清单里声明的启用状态：newState 取 COMPONENT_ENABLED_STATE_ENABLED 或 COMPONENT_ENABLED_STATE_DISABLED 为显式启用或禁用，取 COMPONENT_ENABLED_STATE_DEFAULT 恢复清单里写的状态，COMPONENT_ENABLED_STATE_DISABLED_USER 不能用于这个方法；被禁用的组件不能被系统实例化（清单里应用整体 enabled 为 false 时覆盖各组件的值）。flags 不带 DONT_KILL_APP 时，系统处理这次包变更会杀掉含这个组件的应用（改的是本应用自己的组件时即本应用）的进程，带上则不杀（文档提醒带它时组件状态的变化可能让应用行为不可预期）；调用权限 CHANGE_COMPONENT_ENABLED_STATE 是有条件的，改与调用方同一 uid 的组件不需要它（文档写在批量接口 setComponentEnabledSettings 上）
- 〔适用情境 / 做法第 5 步〕鸿蒙读 NFC 标签分前台读写和后台读写两条路径：前台读写由应用在前台的刷卡页面用 tag.registerForegroundDispatch 或 tag.on 动态注册，不需要在 module.json5 静态声明，切到后台时要取消注册；后台读写在 module.json5 静态声明标签技术类型，设备触碰标签后分发给能处理的应用，匹配到多个时弹出应用选择器
- 〔适用情境 / 做法第 5 步〕后台读取 NFC 标签的 skills 声明里，actions 必须包含 "ohos.nfc.tag.action.TAG_FOUND"；uris 的 type 前缀必须是 "tag-tech/"，后接 NfcA、NfcB、NfcF、NfcV、IsoDep、Ndef、MifareClassic、MifareUL、NdefFormatable 之一，填写错误会造成解析失败
- 〔做法第 1 步〕MediaRecorder.setMaxFileSize(long) 的单位是字节，要在 setOutputFormat() 之后、prepare() 之前调；录到这个大小时以 OnInfoListener 的 MEDIA_RECORDER_INFO_MAX_FILESIZE_REACHED 通知并由录制器停止录制（停止是异步的，收到通知时不保证已经停了）；传 0 或负数表示不限。API 26 起，录到上限的 90% 时先发一次 MEDIA_RECORDER_INFO_MAX_FILESIZE_APPROACHING，这时用 setNextOutputFile 设了下一个输出文件的，到上限时不停止录制、也不发 MAX_FILESIZE_REACHED，而是切到新文件并发 MEDIA_RECORDER_INFO_NEXT_OUTPUT_FILE_STARTED
- 〔做法第 1 步〕AVRecorderConfig 里有 maxDuration，没有文件大小上限的字段
- 〔何时使用〕NotificationRequest.template 的 NotificationTemplate.name 目前只支持 downloadTemplate
- 〔何时使用〕skills 的 uris 里 maxFileSupported 表示对指定类型的文件一次能接收或打开的最大数量，要和 utd 配合使用，缺省值为 0
- 〔适用情境 / 做法第 1 步〕bundleManager.getBundleInfo(bundleName, bundleFlags, userId?)（公开声明 API 14 起）查询其他应用的 BundleInfo 时：三方应用要申请 ohos.permission.GET_BUNDLE_INFO_PRIVILEGED，normal 级的 ohos.permission.GET_BUNDLE_INFO 只在调用方是系统应用时才够；查询调用方自身的信息不需要权限；权限不够时报 201（Permission denied）。GET_BUNDLE_INFO_PRIVILEGED 是 system_basic 级、系统授权，权限清单把它列在「企业类应用可用权限」里（API 7–13 只向系统应用开放，API 14 起开放范围改为企业普通应用，企业类应用只在企业定制设备上运行），没有开放给普通应用。读取已安装应用列表的 ohos.permission.GET_INSTALLED_BUNDLE_LIST 是 system_basic 级的用户授权权限，只对 APL 为 system_basic 及以上的应用开放，可经访问控制列表（ACL）跨级申请
- 〔适用情境 / 做法第 1 步〕安卓 targetSdk 为 30（Android 11）及以上的应用运行在 Android 11 及以上的系统上时，PackageManager 的各个方法返回的是过滤过的应用列表：要查询其他应用（例如用 queryIntentActivities 按 ACTION_MAIN 加 CATEGORY_APP_BROWSER 列出浏览器），得在清单的 <queries> 里声明要用的包名或 intent（兼容开关 FILTER_APPLICATION_QUERY，@EnabledSince targetSdkVersion = R）；声明了 normal 级权限 android.permission.QUERY_ALL_PACKAGES（API 30 起）的应用不受清单声明限制，能查询设备上任何普通应用；targetSdk 低于 30 时这个开关不生效
- 〔适用情境 / 做法第 5 步〕安卓 Intent.createChooser(target, title) 生成 ACTION_CHOOSER 的 Intent：启动后总是列出全部能处理 target 的 Activity，即使其中一个已被用户设为首选也照样列出，用户也不能在其中把某一项设为首选；title 只在 target 的 action 不是 ACTION_SEND、ACTION_SEND_MULTIPLE 时显示。直接对 target 调 startActivity 时，只有一个 Activity 能处理就直接启动它；有多个时启动当前首选的应用，没有首选才弹出可选、并可把所选设为首选的对话框
- 〔适用情境 / 做法第 5 步〕鸿蒙用隐式 Want（不指定 abilityName）启动 UIAbility 时：没有匹配的组件则启动失败，只匹配到一个就直接启动它，匹配到多个才弹出选择框让用户选。UIAbilityContext.openLink(link: string, options?: OpenLinkOptions, callback?): Promise<void>（API 12 起）在 appLinkingOnly 为 false（默认）时：App Linking 链接的目标应用已装则直接打开它、未装则跳转默认浏览器打开网页；Deep Linking 链接只匹配到一个应用时先展示「想要打开」确认弹框、匹配到多个时展示应用选择框，目标应用未装则返回失败并展示「暂无可用打开方式」弹框。拉起文件处理类应用的场景可在 want.parameters 里把 ohos.ability.params.showDefaultPicker 设为 true，始终展示打开方式选择弹框；缺省为 false，由系统策略或默认应用设置决定直接拉起还是弹框
- 〔适用情境 / 做法第 5 步〕卡里这台鸿蒙设备上（装有华为浏览器；卡里没记装了几个浏览器、设没设默认浏览器），调用 UIAbilityContext.openLink(链接, { appLinkingOnly: false }) 打开 http 网页链接时直接进了浏览器，没有出现应用选择面板；安卓同一操作经 createChooser 时弹出系统选择器
- 〔做法第 3 步〕ArkUI 组件不设 hitTestBehavior 时为 HitTestMode.Default：自身及子节点响应触摸测试，但阻塞兄弟节点的触摸测试；Stack 里多个节点的触摸区域重叠、最上层节点的子组件被命中时，默认只对最上层节点做触摸测试，只有把最上层节点设为 HitTestMode.Transparent（自身和子节点响应，也不阻塞兄弟和祖先节点）时下层节点才参加触摸测试；触摸测试的结果决定点击、触摸、拖拽和手势等事件分发给谁
- 〔做法第 3 步〕卡里设备上，在正文（Web 或 Scroll）上方叠一条贴屏幕顶或底、固定高度、挂 PanGesture 的手势层时，从文章开头、手指落在这条层内起手的普通上滑触发了这一层上的拖动手势（切换文章），而不是先滚动正文；安卓源端同样的上滑只滚动正文
- 〔做法第 3 步〕ArkUI Scroller.currentOffset(): OffsetResult（首段 @since 7）返回滚动总偏移 { xOffset, yOffset }，单位 vp；Scroller 没绑定组件时实际返回 undefined 而声明没写，API 23 起另有声明为 OffsetResult | undefined 的 offset()；Grid、List、WaterFlow 的内容还没加载布局完时总偏移是估算值。Scroller.isAtEnd(): boolean（API 10 起）返回是否已滚到底部，适用 ArcList、Scroll、List、Grid、WaterFlow，Web 不在其列
- 〔适用情境 / 做法第 1 步〕卡里这台鸿蒙真机上，应用只申请 ohos.permission.GET_BUNDLE_INFO、对几个写死的浏览器包名逐个调 bundleManager.getBundleInfo 时，已装的华为浏览器（com.huawei.hmos.browser，bm dump 显示它注册了 hwbrowser 协议）也取不到（卡里没记错误码）；在 module.json5 的 querySchemes 里写上 hwbrowser 后，bundleManager.canOpenLink('hwbrowser://com.huawei.hmos.browser/parameter') 能判断出它已装
- 〔适用情境 / 做法第 2 步〕'ohos.want.action.dial' 是 @ohos.ability.wantConstant 里 wantConstant.Action.ACTION_DIAL 的值，这个模块 API 6 起、API 9 起废弃；替换它的 @ohos.app.ability.wantConstant 没有 Action 枚举
- 〔适用情境 / 做法第 2 步〕隐式 Want 带 action 时，只有目标应用组件 skills 的 actions 里包含这个 action 才算 action 匹配（skills 的 actions 为空也算失败）；没配 linkFeature 时要 action、entities、uri、type 四项都匹配通过，应用才会被选中
- 〔做法第 2 步〕命令行试拉隐式 Want 用 hdc shell "aa start -A <action> -U '<uri>'"（-A 是 action，-U 是 URI）；隐式启动找不到匹配应用时报错误码 10103101（Failed to find a matching application for implicit launch）；bm dump -n <包名> 查指定应用的详细信息
- 〔适用情境 / 做法第 2 步〕卡里鸿蒙模拟器上，只带 action 'ohos.want.action.dial' 的隐式启动没有任何应用接收（aa start 报 10103101，应用日志 No matching ability is found）；系统联系人应用 com.ohos.contacts 声明的是 ohos.want.action.viewData 加 scheme tel，用 viewData 加 uri 'tel:' 启动时打开系统拨号盘
- 〔做法第 2 步〕公开的拨号接口：import { call } from '@kit.TelephonyKit'，call.makeCall(phoneNumber: string): Promise<void>（API 7 起，另有 AsyncCallback 重载；API 12 起另有 makeCall(context, phoneNumber)）跳转到拨号界面并显示待拨出的号码，只支持在 UIAbility 中调用；phoneNumber 必填，文档示例注明 API 15 起支持 'tel:13xxxx' 写法，参数值无效报 8300001
- 〔适用情境 / 做法第 2 步〕公开的 @ohos.contact 模块（import { contact } from '@kit.ContactsKit'）提供联系人的增删改查、selectContacts 联系人选择器、addContactViaUI 和 saveToExistingContactViaUI，没有打开某个联系人详情页的接口
- 〔做法第 2 步〕卡里鸿蒙模拟器上，显式 Want 指向系统联系人应用（bundleName 'com.ohos.contacts'、它的 MainAbility），parameters 带 pageFlag: 'page_flag_contact_details' 和 contactId 时，打开了该联系人的详情页；这组参数没有公开声明，真机和其他系统版本未验证
- 〔做法第 2 步〕自 API 12 起，官方文档不再推荐三方应用用指定 Ability 的方式（显式 Want）拉起其他应用，推荐用应用链接
- 〔做法第 2、4 步〕系统日历有公开接口：import { calendarManager } from '@kit.CalendarKit'（API 10 起），calendarManager.getCalendarManager(context: Context): CalendarManager；读日历和日程要 ohos.permission.READ_CALENDAR 或 ohos.permission.READ_WHOLE_CALENDAR，添加、删除、修改要 ohos.permission.WRITE_CALENDAR 或 ohos.permission.WRITE_WHOLE_CALENDAR
- 〔做法第 2 步〕只有 READ_CALENDAR、WRITE_CALENDAR（normal 级，用户授权）时，读到的是系统默认日历账户和本应用创建的账户，日程只限本应用创建的；读所有账户、所有应用的日程要 READ_WHOLE_CALENDAR（改要 WRITE_WHOLE_CALENDAR），这两个是 system_basic 级用户授权权限，API 9–19 只向系统应用开放，API 20 起向普通应用开放但属受限开放权限，要经访问控制列表（ACL）跨级申请
- 〔做法第 4 步〕ArkUI 的 List 组件自 API 9 起支持在 ArkTS 卡片中使用
- 〔做法第 2 步〕公开声明 @ohos.multimedia.camera.d.ts 里按 zeroShutter、zero shutter 检索不到零快门延迟模式；拍照侧有画质优先策略 PhotoOutput.setPhotoQualityPrioritization(camera.PhotoQualityPrioritization.SPEED)（API 21 起，含义是速度优先于画质），设之前用 isPhotoQualityPrioritizationSupported 查是否支持。该策略只对单段式拍照有效，在分段式拍照中设置无效（是否分段式由设备和拍照模式决定，相机框架在配流期间判断并使能）；单段式拍照没有设置明确的策略时默认就是速度优先状态。文档另列 LOW_QUALITY（26.1.0 起，超出本机 SDK 的 API 23），优先获得最短的捕获时间
- 〔做法第 2 步〕abilityAccessCtrl 的 AtManager.requestPermissionOnSetting(context, permissionList)（API 12 起）在用户于首次弹窗拒绝授权后二次拉起权限设置弹窗；调用前要先调过 requestPermissionsFromUser，列表里只能放已声明、用户已撤销授权、同一权限组的 user_grant 权限
- 〔做法第 2 步〕后台定位权限 ohos.permission.LOCATION_IN_BACKGROUND（user_grant）要先申请前台定位权限（模糊，或模糊加精确）；指南写明：用户允许前台定位后，应用可引导用户到系统“设置”里授予后台定位；用户拒绝前台定位时，可引导到设置授权，或用 requestPermissionOnSetting 再次拉起权限设置弹窗
- 〔做法第 2 步〕卡里鸿蒙设备上：前台定位已授予、后台定位未授予时，对 ohos.permission.LOCATION_IN_BACKGROUND 调 requestPermissionOnSetting 拉起了系统的后台定位授权面板，面板上有允许和拒绝两项
- 〔做法第 2 步〕notificationManager.SlotType 没有闹钟类渠道（只有 UNKNOWN_TYPE、SOCIAL_COMMUNICATION、SERVICE_INFORMATION、CONTENT_INFORMATION、LIVE_VIEW、CUSTOMER_SERVICE、OTHER_TYPES）；要按闹钟音量出声可用 audio.StreamUsage.STREAM_USAGE_ALARM（API 10 起）播放，手机、平板上闹钟音量与媒体、铃声音量各自独立
- 〔做法第 2 步〕代理提醒 reminderAgentManager 支持闹钟类提醒（ReminderType.REMINDER_TYPE_ALARM、ReminderRequestAlarm，API 9 起），应用退到后台或进程终止后由系统代为定时提醒；要声明 ohos.permission.PUBLISH_AGENT_REMINDER 并取得通知授权，点提醒通知只能跳回申请提醒的本应用
- 〔做法第 2 步〕ArkTS 卡片内不支持左右滑动的控件（防与卡片使用方的手势冲突），卡片 UI 只能用标了“卡片能力”的接口；Scroll 组件的声明文件 scroll.d.ts 里没有任何 @form 标注，List 的声明 list.d.ts 里有
