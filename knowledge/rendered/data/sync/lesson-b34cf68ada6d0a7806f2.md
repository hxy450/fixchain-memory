# WorkScheduler 扩展在独立进程执行源端后台任务时，任务收尾的系统通知在扩展进程内发布，不靠进程内事件交给主进程

## 何时使用

后台任务实现与接线阶段，把源端 WorkManager/JobService 任务迁到 WorkSchedulerExtensionAbility，确定任务收尾（成功与异常之后）由谁发布结果通知时

## 适用情境

源端单次与周期后台任务共用一个任务体，在 finally 里调用通知发布（如逐条新内容通知加摘要），前台观察者只负责撤销失效通知、刷新摘要。目标的 onWorkStart 在系统为扩展单独创建的进程里分派任务，完成信号经 emitter、EventHub 一类进程内事件发给通知服务，通知服务的订阅只在主界面进程、UIAbility 进入前台时启动。

## 例外与边界

- 源端后台任务本身不发通知、通知只由前台界面在运行时发布的，按源端分工留在界面进程

## 原因

emitter 只在进程内投递（线程间或线程内），EventHub 也不跨进程：扩展进程发出的完成信号到不了主进程的订阅者，主界面没在运行时更没有订阅者。任务照常同步入库，收尾该发的通知一条都没有；只有前台运行期间的同步看起来正常。

## 做法

1. 沿每个后台任务的 workId 追到实际发布系统通知的调用，核对任务回调、事件发送方与订阅方各在哪个进程；源端在任务收尾发布的，在 onWorkStart 分派该任务之后的收尾处（成功与异常两条路径都经过），于扩展进程内直接调用通知服务的全量发布入口，沿用通知授权与订阅开关过滤，不经进程内事件转交主进程。这个入口和它导入的模块里不能引用 WorkSchedulerExtensionAbility 不支持的模块（@ohos.resourceschedule.backgroundTaskManager、@ohos.backgroundTaskManager、@ohos.multimedia.camera、@ohos.multimedia.audio、@ohos.multimedia.media）。同步和收尾发布要在单次回调的 2 分钟内做完，超时系统会终止扩展进程。
2. 前台观察者只保留源端前台观察者的职责（撤销失效通知、刷新摘要），不把后台收尾的全量发布挂在它上面。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕emitter（从 '@kit.BasicServicesKit' 导入）提供进程内线程间或线程内的事件发送与处理：命名空间级的 emitter.on、once、off、emit 基于进程内全局事件队列，同进程内任意线程都可订阅和发布；Emitter 类的实例之间相互隔离；事件不出本进程
- 〔原因〕EventHub 从 Context 取，不同 Context 对象有各自的 EventHub，彼此不能直接通信；不支持进程间、Worker 与 TaskPool 线程间、同一线程内不同 Context 的 EventHub 之间通信；Context 变更后其 EventHub 随之失效
- 〔适用情境 / 原因〕延迟任务满足调度条件时，系统回调应用 WorkSchedulerExtensionAbility（从 '@kit.BackgroundTasksKit' 导入）的 onWorkStart(work: workScheduler.WorkInfo): void，同时为应用单独创建一个 Extension 扩展进程承载它；同一应用里同一类型的 ExtensionAbility 通常运行在同一个独立进程，和 UIAbility 所在的主进程分开；WorkSchedulerExtensionAbility 没有独立的 Extension 沙箱，和主应用沙箱不隔离
- 〔做法第 1 步〕WorkSchedulerExtensionAbility 不支持引用这五个模块：@ohos.resourceschedule.backgroundTaskManager、@ohos.backgroundTaskManager、@ohos.multimedia.camera、@ohos.multimedia.audio、@ohos.multimedia.media；清单里没有通知相关模块
- 〔做法第 1 步〕WorkSchedulerExtensionAbility 单次回调最长运行 2 分钟，超时不取消时系统终止对应的 Extension 进程；2 分钟超时或应用调 stopWork 取消任务时系统回调 onWorkStop(work: workScheduler.WorkInfo): void
- 〔做法第 1 步〕notificationManager.publish(request: NotificationRequest): Promise<void>（API 9 起，另有 callback 重载；notificationManager 从 '@kit.NotificationKit' 导入）发布后通知显示在通知中心、状态栏等处，ID 和标签都与已发布通知相同时取代原通知；文档没有限定调用方的组件类型或进程；应用通知被关闭时返回 1600004，通知渠道被关闭时返回 1600005，发送频率到上限时返回 1600009
- 〔做法第 1 步〕查通知授权用 notificationManager.isNotificationEnabled(): Promise<boolean>（API 11 起）或 isNotificationEnabledSync(): boolean（API 12 起），不需要 Context；请求授权的 requestEnableNotification(context: UIAbilityContext): Promise<void>（API 10 起）要传 UIAbilityContext 来弹授权框
