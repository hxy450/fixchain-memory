# 源端到点才读数据决定发什么通知时，不用内容定死的重复代理提醒顶替

## 何时使用

规格提取、迁移规划与后台通知实现阶段，为源端定时任务到点发通知选定鸿蒙承载方式时

## 适用情境

源端用 WorkManager 自重排的延迟任务或闹钟接收器到点查库、按当天与提前量筛选分组后拼正文发通知（可能按组发多条，当天无匹配则不发）；目标拟交 reminderAgentManager（标题正文在 publishReminder 时给定、到点不回调应用）承载。

## 例外与边界

- 通知内容与是否发送在登记时就已确定（固定文案的单次或周期提醒）时，直接用代理提醒登记

## 原因

代理提醒把标题正文在登记时定死、到点不回调应用：一条重复提醒停在最后一次排程时算出的内容，同一天的多组通知只报一组，无事的日子也照弹。

## 做法

1. 通知契约把源端任务拆成“何时触发”和“到点做什么”（读哪些数据、怎么筛选分组、发几条、什么情况不发）分别写；到点内容取决于当时数据的，不定为一条固定标题正文的重复提醒。
2. 代理提醒可用时，按未来每个应发日期分别算出当日各组内容、逐组登记单次日历提醒，无事的日期不登记；数据、偏好变化和应用启动时撤销重排，总数不超过单应用有效提醒上限（普通应用在 API 25 及以下为 30 个，API 26.0.0 及以上为 64 个；弹出后用户没点关闭按钮的提醒仍算有效、占名额）。
3. 代理提醒不可用（如 1700002）时用 workScheduler.startWork 登记延时任务（延后时间用 earliestStartTime，是从申请时刻起算的毫秒数，另设一个可满足的触发条件；earliestStartTime 自 API 22 起才有，要支持更早版本时改用 repeatCycleTime 循环任务（间隔至少 2 小时，须同时设 isRepeat 或 repeatCount）并在回调里比对时间），到点在扩展进程现读现发并排下一次；应用在前台时另加到点定时器，发布前先落盘下次检查时间，启动时补发错过的那次。延时任务的触发时刻由系统决定：系统按应用活跃分组限制执行频率（活跃分组最小间隔 2 小时，往下依次 4、24、48 小时），受限使用和从未使用分组禁止调度，所以可能迟到，也可能一直不触发。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 框架源码不涉及；androidx.work:work-runtime 2.10.1 源码包。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕androidx WorkManager 的任务是持久化任务：保证在约束满足之后的某个时间执行（不保证准点）；API 23+ 经 JobScheduler 调度，API 22 及以下经 AlarmManager 加 BroadcastReceiver；到时在应用的 Worker 里运行代码，后台执行单次最长 10 分钟，超时被要求停止；需要长时运行的 Worker 要调 setForeground/setForegroundAsync 转成带通知的前台服务执行
- 〔原因〕reminderAgentManager.publishReminder(reminderReq: ReminderRequest): Promise<number>（import { reminderAgentManager } from '@kit.BackgroundTasksKit'，API 9 起，返回提醒 id）需声明 ohos.permission.PUBLISH_AGENT_REMINDER 并先取得通知授权：缺权限报 201，通知未开启报 1700001，超数量上限报 1700002
- 〔原因〕代理提醒的 title、content 随 ReminderRequest 在发布时给定，到点由系统经 Notification Kit 发布通知，点击才拉起 wantAgent 指向的本应用 ability；ReminderState 回调（API 23 起）只报告用户点了哪个提醒按钮，应用没运行时收不到
- 〔原因〕reminderAgentManager.updateReminder(reminderId: number, reminderReq: ReminderRequest): Promise<void>（API 20 起）只能更新有效且未显示在通知中心的代理提醒，由应用自己的代码调用时生效
- 〔原因〕卡片 form_config 的 enableReminderAgentRefresh（缺省 false）使能代理提醒触发卡片刷新，从 API 26.1.0 开始支持（超出本机 SDK 的 API 23）
- 〔做法第 2 步〕单次日历提醒用 ReminderRequestCalendar：reminderType: reminderAgentManager.ReminderType.REMINDER_TYPE_CALENDAR，dateTime: { year, month（1–12）, day, hour, minute, second? }，再给 title、content、notificationId、wantAgent: { pkgName, abilityName }；repeatMonths/repeatDays 与 daysOfWeek 默认为空（不重复）
- 〔做法第 2 步〕代理提醒的个数上限：普通应用在 API 25 及以下最多 30 个、API 26.0.0 及以上最多 64 个（超出本机 SDK 的 API 23），系统应用 10000 个，整个系统 12000 个；超限发布报 1700002
- 〔做法第 2 步〕提醒到点弹出后，用户没点通知上的关闭按钮时它仍算有效提醒，周期性提醒点不点都有效；getValidReminders() 列出当前应用的有效提醒，cancelReminder(reminderId) 取消一个，cancelAllReminders() 取消本应用全部
- 〔做法第 2 步〕ReminderRequest.notificationId 不传时默认 0；notificationId 相同的提醒通知互相覆盖
- 〔做法第 3 步〕模拟器上普通应用第一次 publishReminder 即报 1700002，系统给该应用的代理提醒额度为 0
- 〔做法第 3 步〕延时任务接口：import { workScheduler, WorkSchedulerExtensionAbility } from '@kit.BackgroundTasksKit'；workScheduler.startWork(work: workScheduler.WorkInfo): void，WorkInfo 必填 workId、bundleName（本应用包名）、abilityName；扩展类实现 onWorkStart(work)、onWorkStop(work)，在 module.json5 里以 type "workScheduler" 注册，不需要权限
- 〔做法第 3 步〕WorkInfo 至少要设置一个满足的触发条件（网络类型、充电类型、存储状态、电池状态等），缺省的可选条件不参与判断；batteryLevel 取值 [0, 100]，设备电量高于或等于该值时触发
- 〔做法第 3 步〕WorkInfo.earliestStartTime（API 22 起）是首次执行时间距申请时间的间隔，单位 ms、默认 0，不是时间戳；WorkInfo.isPersisted 默认 false，为 true 时系统重启后任务恢复
- 〔做法第 3 步〕延时任务执行频率按应用活跃分组管控：活跃分组最小间隔 2 小时、经常使用 4 小时、常用 24 小时、极少使用 48 小时，受限使用分组和从未使用分组禁止；内存不足或温度过高等情况下系统还会推迟调度
- 〔做法第 3 步〕新安装、归在“从未使用”分组的应用，workScheduler 延时任务到点没有触发
- 〔做法第 3 步〕一个应用同一时刻最多 10 个延时任务；同一任务已存在时 startWork 报 9700005，取消用 workScheduler.stopWork(work, needCancel?)
- 〔做法第 3 步〕WorkSchedulerExtensionAbility 在单独的扩展进程运行，单次回调最长 2 分钟，超时系统终止该进程；它不支持引用的模块是 backgroundTaskManager（含 resourceschedule 版）、camera、audio、media，名单里没有通知模块
- 〔做法第 3 步〕notificationManager.publish(request: NotificationRequest) 在应用通知开关关闭时报 1600004；授权弹窗 notificationManager.requestEnableNotification(context) 需要传 UIAbilityContext
- 〔做法第 3 步〕应用退到后台且没有使用规范内的后台任务时，应用进程会被挂起或终止
