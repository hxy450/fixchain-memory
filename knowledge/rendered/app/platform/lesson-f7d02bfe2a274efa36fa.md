# 源端前台服务靠常驻通知表示运行中、目标改为应用自发通知时，进程结束路径也要撤通知

## 何时使用

系统能力实现阶段，把安卓前台服务映射为长时任务或进程内定时器加应用自己发布的通知、确定撤销路径时

## 适用情境

源服务 startForeground 发常驻通知（可带停止按钮），服务停止或 onDestroy 时移除；目标用 notificationManager 发布，应用进程可能被用户从最近任务划掉，通知按钮靠进程内订阅接收。本条只管应用进程结束这条路径，页面离开与开关周期里的撤销条件按源端另定。

## 例外与边界

- 由系统代理提醒发出的到点通知不在撤销之列

## 原因

安卓划掉任务后前台服务继续运行、通知仍属实；目标进程结束后服务停了，应用自发的通知却不随之消失（停长时任务也带不走它），残留通知仍声称在运行，按钮点了没反应。

## 做法

1. 除 stop() 外把进程结束列为独立的撤通知路径：基类登记本进程运行中服务的通知 id，UIAbility.onDestroy 返回 Promise 并 await 全部取消；服务层作者不能改应用壳时，把这一项写成带负责方的移交。
2. 撤通知不改用户的开关偏好，下次启动仍按偏好恢复服务。
3. 系统直接回收进程、不回调 onDestroy 的情形单独登记为差异并保留启动时清理；只靠下次启动清理不够。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 平台资源 android-36.1；框架源码 android-36.1。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕Android 上 startForeground 带的通知随服务完全停止而自动取消；stopForeground(STOP_FOREGROUND_REMOVE) 立即取消它，stopForeground(STOP_FOREGROUND_DETACH) 让通知脱离服务，服务停止销毁后通知仍保留。int 参数版 stopForeground 和这两个常量自 API 24 起，更早用 stopForeground(boolean)。
- 〔原因〕Android 清单的 service 没写 android:stopWithTask（默认 false）时，用户从最近任务移除任务不会因此停掉服务，用 startService / startForegroundService 启动过、仍在运行的服务收到 onTaskRemoved；写成 true 时这类服务随任务移除被停掉、收不到该回调。进程另算：有前台服务时保留；没有前台服务、其他最近任务里也没有本应用的界面时，系统可能随移除任务把进程杀掉。
- 〔原因 / 做法第 1 步〕应用经 notificationManager.publish 发布的通知，在应用从最近任务被划掉、进程结束后仍留在通知中心；长时任务随进程停止也不会带走它。
- 〔做法第 1 步〕用户在多任务管理界面上滑清理单个卡片时对应的 UIAbility 实例执行 onDestroy，点「一键清理」时各任务的实例都执行 onDestroy，应用调用 terminateSelf() 时也触发；在 PC/2in1 或平板上经 Dock 栏退出时不保证回调 onDestroy。
- 〔例外与边界〕侧滑返回触发 UIAbility.onBackPressed（API 10 起）：targetSdkVersion 12 及以上没覆写时返回 true，UIAbility 只移到后台、不销毁，不触发 onDestroy；返回 false（targetSdkVersion 低于 12 时没覆写的返回值）则销毁。
- 〔做法第 1 步〕UIAbility.onDestroy(): void | Promise<void>（声明自 API 10 起返回类型含 Promise）：返回 Promise 时，后续生命周期等其中的异步函数完成后才继续；只做同步返回时，应用可能在回调里发起的异步操作完成之前就退出。
- 〔做法第 1 步〕一个应用进程里可以有多个 UIAbility 实例和多个 AbilityStage：销毁某个 UIAbility 时进程里还有别的组件，进程就不退出；进程内全部组件销毁后进程才退出。
- 〔做法第 3 步〕UIAbility 异常退出时不触发 onDestroy：进程崩溃、被系统强制终止，以及系统因内存紧张、电量优化、权限变更等自动清理 UIAbility，都属于这一类。
- 〔做法第 1 步〕import { notificationManager } from '@kit.NotificationKit'；cancel(id: number, label?: string): Promise<void>（API 9 起）按 ID 和标签取消已发布的通知，要取消的通知不存在时以错误码 1600007 拒绝；发布时带了非空 label 的通知要带同一个 label 取消。
- 〔做法第 1 步 / 例外与边界〕notificationManager.cancelAll(): Promise<void>（API 9 起）取消本应用发布的全部通知，不只是某一段代码或某个服务发的那几条。
- 〔适用情境〕NotificationRequest.tapDismissed 没设时为 true：带 wantAgent 或 actionButtons 的通知，用户点通知或按钮后通知自动清除；设为 false 时点击后保留。
- 〔适用情境 / 原因〕公共事件的动态订阅是应用在运行状态时做的订阅，只在运行期间收得到事件；靠这种订阅接收通知按钮的事件时，进程结束后没有订阅方处理它。
- 〔适用情境〕鸿蒙长时任务申请成功后，通知栏会显示与该任务关联的消息（AUDIO_PLAYBACK 类型接入 AVSession 时改由 AVSession 发通知），用户删除长时任务的通知栏消息时系统自动停止该长时任务；它和应用自己用 notificationManager 发布的通知是两回事。
- 〔例外与边界〕代理提醒（reminderAgentManager，支持倒计时、日历、闹钟三类）在应用退到后台或进程终止后由系统代为定时，到点用 Notification Kit 发通知；使用它要申请 ohos.permission.PUBLISH_AGENT_REMINDER 并取得通知授权，撤销用 cancelReminder 或 cancelAllReminders。
