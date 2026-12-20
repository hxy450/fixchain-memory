# WorkScheduler 扩展在独立进程执行源端后台任务时，任务收尾的系统通知在扩展进程内发布，不靠进程内事件交给主进程

ID：`lesson-b34cf68ada6d0a7806f2` · 版本：2

[本主题](index.md)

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

## 来源（按需复核）

- [case-1323a2205f7a13e3fe2e](../../../store/cases/case-1323a2205f7a13e3fe2e/b5efeeaf62ef509d775afa82dffc3e1c3c559e519efb5748469d0999ddf6b8d1.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`b5efeeaf62ef509d775afa82dffc3e1c3c559e519efb5748469d0999ddf6b8d1`
