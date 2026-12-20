# 代理提醒在登记时就因通知未使能被拒（1700001）：替换已登记的提醒先发布新提醒、成功后再撤旧提醒，授权成功的分支立即补排

## 何时使用

规格提取与提醒服务、设置页实现阶段，把 AlarmManager 登记的到点提醒迁到 reminderAgentManager，并确定重排时新旧提醒的替换顺序与通知授权成功后的动作时

## 适用情境

源端用同一 PendingIntent 调 AlarmManager 登记或替换闹钟，通知权限只在到点由接收器调 notify 时起作用，登记本身不受影响；目标用 reminderAgentManager.publishReminder 登记，通知未使能时登记即被拒（1700001），实现准备先 cancelReminder 已跟踪的旧提醒再发布新提醒；设置页用 requestEnableNotification 请求授权，授权结果只接到界面显示，排程触发只列改设置、改记录等变更。

## 例外与边界

- 旧提醒是已经到点的单次提醒、撤销只为腾出提醒条数上限时，先撤后发不会丢掉待触发的提醒，可以先 cancelReminder 再发布下一次；到点后用户没点提醒上的关闭按钮的单次提醒仍算有效，点了关闭才过期，过期的提醒 cancelReminder 报 1700003；周期提醒不论是否点关闭都一直有效、之后还会触发，不适用本条；设了延时提醒（snoozeTimes 大于 0，默认 0）、提醒上放了延时按钮的单次提醒，到点后用户点了延时按钮还会按 timeInterval 再提醒，也不适用本条
- 源端排程条件失效（关闭提醒、预测不再有效）时直接撤销旧提醒，不必等新提醒发布

## 原因

两端拒绝的时点不同：安卓登记闹钟不看通知权限，缺授权只让到点那条通知发不出来；代理提醒在登记时就拒绝。照搬“先撤旧、再登记”的替换顺序时，发布一被拒，已登记的旧提醒也没了；源端用户之后在设置里开权限，下一次到点仍会提醒，目标若只在设置变更时排程，授权成功后本周期仍没有提醒。经系统通知设置开启权限后返回应用的路径，没有核实过补排。

## 做法

1. 替换已登记的提醒时保留已跟踪的旧提醒 ID，先 await publishReminder 新提醒，成功后再 cancelReminder 旧提醒并记录新 ID（旧提醒已过期或已被删除时 cancelReminder 报 1700003，照样记录新 ID）；发布被拒（1700001 等）时旧提醒与它的 ID 原样保留。
2. 规格把登记时与到点时的权限条件分开写；目标在登记时会拒绝的，写明授权成功后按当前设置与预测立即补排：requestEnableNotification 成功的分支调用已有排程服务，拒绝或请求失败的分支才引导到通知设置，已授权时仍由原有的设置变更触发排程。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1；AOSP frameworks/base android-16.0.0_r4（AlarmManagerService、NotificationManagerService、PermissionHelper、core/res/AndroidManifest.xml），另比对 android-17.0.0_r2、android-14.0.0_r1、android-13.0.0_r84（AlarmManager、AlarmManagerService）、android-12.1.0_r27（core/res/AndroidManifest.xml）；安卓官方参考文档 Manifest.permission。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 原因〕AlarmManager.set 一类登记方法：已有同一 PendingIntent（同一应用、同一种 PendingIntent、同一 requestCode，Intent 按 Intent.filterEquals 相等，只差 extra 的算同一个）登记的闹钟时，这次调用先取消旧闹钟再登记新的，替换在系统服务的同一次加锁调用里完成；登记前的检查（精确闹钟权限、每个 uid 的闹钟个数上限）不通过时这次调用抛异常、旧闹钟原样保留；触发时间已过去的闹钟，javadoc 写登记后立即触发，系统服务实际把触发时间排到登记后至少 MIN_FUTURITY（系统的配置项，应用改不了；系统没有另设时为 5 秒，系统核心 uid 为 0）
- 〔适用情境 / 原因〕AlarmManagerService 处理闹钟登记（IAlarmManager.set，set、setExact、setAlarmClock 等都走这里）时不检查通知权限 POST_NOTIFICATIONS，也不看应用的通知开关；登记时检查的是调用包与 uid 是否一致、带 WorkSource 时的 UPDATE_DEVICE_STATS、setPrioritized 的 SCHEDULE_PRIORITIZED_ALARM、精确闹钟权限，以及这个 uid 同时登记的闹钟个数（上限是系统的配置项，应用改不了，系统没有另设时为 500、设得比 500 小的不生效；超出抛 IllegalStateException，system uid 除外）；应用的启动模式被禁用时这次登记直接丢弃、只记日志
- 〔适用情境 / 原因〕targetSdk 31 及以上的应用用 PendingIntent 登记精确闹钟（setExact、setExactAndAllowWhileIdle、setAlarmClock 等窗口为 0 的）时，须有下面一项，否则登记时抛 SecurityException：持有 SCHEDULE_EXACT_ALARM（要在清单里声明；用户没在设置里另设时，Android 14 起的系统上 targetSdk 33 及以上的应用没有这项权限，其余情形声明后即有；用户可在设置里允许或撤销）、持有 USE_EXACT_ALARM（只对 targetSdk 33 及以上的应用算数）、在省电豁免名单里；targetSdk 30 及以下的应用登记精确闹钟不需要这项权限；不论 targetSdk，用 OnAlarmListener 登记的精确闹钟也不需要；setPrioritized 登记的改查 SCHEDULE_PRIORITIZED_ALARM
- 〔适用情境 / 原因〕通知权限 android.permission.POST_NOTIFICATIONS 自 API 33（Android 13）起才有，保护级别 dangerous（运行时授权）；API 32 及以下的系统上没有这项权限；API 33 起的系统上通知服务按应用的 uid 查这项授权，不区分应用的 targetSdk
- 〔适用情境 / 原因〕NotificationManager.notify 在应用进程里不查通知权限，没有权限也不抛异常、不回调；NotificationManagerService 在入队和真正发布时按 uid 查 POST_NOTIFICATIONS，没有授权（或通知渠道、渠道组被用户屏蔽）时丢弃这条通知，只在调试开关打开时记日志；例外只有两种：用 MediaStyle（或 DecoratedMediaCustomViewStyle）且带了媒体会话令牌（EXTRA_MEDIA_SESSION）的媒体通知，以及 TelecomManager 报告正处于托管通话（isInManagedCall）或这个应用的自管通话（isInSelfManagedCall）时的 CallStyle 通知
- 〔适用情境 / 做法第 1 步〕reminderAgentManager.publishReminder(reminderReq: ReminderRequest): Promise<number>（另有 callback 重载），从 @kit.BackgroundTasksKit 导入 reminderAgentManager，起始 API 9；要声明权限 ohos.permission.PUBLISH_AGENT_REMINDER（normal 级，系统授权，不弹窗）；成功时 Promise 返回新提醒的 id；失败时的错误码有 401（参数错误）、1700001（通知未使能）、1700002（提醒数量超限），文档另列 201（权限校验失败），声明的 @throws 里没有 201
- 〔适用情境 / 原因 / 做法第 1 步〕publishReminder 的 1700001（Notification is not enabled）表示发布提醒时应用不被允许发送通知，可能原因是没有申请通知授权或应用的通知开关处于关闭；文档要求先用 notificationManager.requestEnableNotification 申请通知授权再调用 publishReminder
- 〔例外与边界 / 做法第 1 步〕reminderAgentManager.cancelReminder(reminderId: number): Promise<void>（另有 callback 重载），起始 API 9，不需要权限，reminderId 是 publishReminder 返回的 id；要取消的提醒不存在时 reject 1700003（可能原因：提醒已过期、已被删除）；另有 401（参数错误）、1700004（包名不存在）
- 〔例外与边界〕代理提醒到点时通知中心弹出提醒：用户没点提醒上的关闭（CLOSE）按钮之前，这个提醒仍算有效（未过期），点了关闭才过期；周期性提醒（如每天提醒）不论是否点关闭都一直有效；getValidReminders() 返回当前应用全部有效（未过期）的提醒
- 〔例外与边界〕代理提醒个数上限：普通应用在 API 10 到 25 最多 30 个，API 版本 26.0.0 及以上最多 64 个（超出本机 SDK 的 API 23）；API 9 及以下单个应用最多 30 个；系统应用最多 10000 个；全系统从 API 10 起最多 12000 个有效提醒（API 9 及之前 2000 个）；超出时 publishReminder 报 1700002
- 〔做法第 1 步〕reminderAgentManager.updateReminder(reminderId: number, reminderReq: ReminderRequest): Promise<void> 起始 API 20，需要 ohos.permission.PUBLISH_AGENT_REMINDER，只能更新有效（未过期）且还没显示在通知中心的提醒；文档和声明列出的错误码是 201、1700003、1700007，没有 1700001，通知未使能时调用它的结果文档没写
- 〔做法第 2 步〕notificationManager.requestEnableNotification(context: UIAbilityContext): Promise<void>（另有 callback 重载），从 @kit.NotificationKit 导入 notificationManager，带 context 的重载起始 API 10，只能在 Stage 模型、应用界面 loadContent 成功之后调用；它拉起通知授权弹窗：用户允许时 Promise 无值 resolve；用户拒绝时 reject 1600004（Notification disabled，11+）；弹窗已在显示时 reject 1600013（11+）；其他失败为 401（参数错误）、1600001（内部错误）、1600002（序列化失败）、1600003（连接服务失败）；不带 context 的两个重载 API 9 起、API 12 起废弃
- 〔做法第 2 步〕用户在 requestEnableNotification 的弹窗里拒绝后，再调用它不会再拉起弹窗；再次申请要用 notificationManager.openNotificationSettings(context: UIAbilityContext): Promise<void>（起始 API 13，Stage 模型）拉起应用通知设置的半模态页，由用户手动打开通知开关，它的 Promise 不带用户的设置结果，错误码 801（18+）、1600001、1600003、1600018（设置页已在显示）；半模态页关闭时返回 NotificationSetting（含 notificationEnabled）的 openNotificationSettingsWithResult 起始版本为 26.0.0（超出本机 SDK 的 API 23，本机声明里没有）
- 〔做法第 2 步〕notificationManager.isNotificationEnabled(): Promise<boolean>（起始 API 11）和 isNotificationEnabledSync(): boolean（起始 API 12）查询当前应用的通知是否已授权，true 为已授权；文档的授权示例先查它，为 false 时才调用 requestEnableNotification
