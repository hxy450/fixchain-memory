# WorkScheduler 扩展在独立进程改数据时，UIAbility 回前台让已打开的相关列表重新查询

## 何时使用

组合根接线与规格阶段，接入在独立进程运行的后台任务（WorkSchedulerExtensionAbility 等），确定前台已打开的列表何时重新查询时

## 适用情境

源端 WorkManager 任务在应用默认进程运行，Room Flow 让已打开的列表自动更新；目标 WorkSchedulerExtensionAbility 在独立进程直接改数据库，界面列表只靠进程内事件（如数据变更总线）或进入页面时查询来刷新。

## 原因

独立进程里的写入不会触发界面进程的事件总线，已打开的列表停在旧数据（如后台按期清理回收站后仍显示已删除的卡片），直到重新进入页面。

## 做法

1. 在组合根列出各后台任务会改的数据，以及哪些界面模型只靠进程内事件刷新；在 UIAbility 的 onForeground 中让这些已打开的列表重新查询。
2. 规格把“后台改库、已打开列表自动更新”映射到鸿蒙时，写明后台扩展运行在独立进程、进程内事件不可达，并写出界面进程的重读时机。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 平台资源 android-36；work-runtime 2.8.1、2.9.1、2.10.3、2.10.5、2.11.0、2.11.2、2.12.0；room-runtime 2.0.0、2.1.0、2.5.0、room-runtime-android 2.8.4（另看 Room 官方参考文档）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕androidx.work:work-runtime（看了 2.8.1、2.9.1、2.10.3、2.10.5、2.11.0、2.11.2、2.12.0）的清单里，SystemJobService、SystemForegroundService 和各个 receiver 都没写 android:process（2.10.5 及以前另有 SystemAlarmService，同样没写；2.11.0 起清单里没有它），合并进应用清单后它们和应用其他组件一样跑在应用的默认进程里；安卓的规则是应用组件通常都跑在为整个应用建的一个进程里，应用清单给 application 或这些组件另设 android:process 时才跑到设的进程（以冒号开头的是应用私有的新进程）
- 〔适用情境〕Room 的 RoomDatabase.Builder.enableMultiInstanceInvalidation()（2.1.0 起）默认不开：应用没有另设（建库时没调它、也没调 setMultiInstanceInvalidationServiceIntent）时，一个 RoomDatabase 实例上的表失效通知不广播、不同步给同一个库的其他实例，包括别的进程里的实例；要开就得两端都开，对内存库、指向不同库文件的实例不起作用（room-runtime 2.5.0、room-runtime-android 2.8.4 的 Builder 只在调这两个方法时才设置跨实例失效服务的 Intent）
- 〔适用情境 / 原因〕延迟任务满足调度条件或调度结束时，系统回调应用 WorkSchedulerExtensionAbility 的 onWorkStart()、onWorkStop()，同时为应用单独创建一个 Extension 扩展进程来承载它；调度时机由系统按任务条件（网络、充电、存储等）和系统状态（内存、功耗、温度、用户使用习惯）统一决策；单次回调最长运行 2 分钟，超时不取消时系统终止这个 Extension 进程
- 〔原因〕默认情况下，应用（同一 Bundle 名称）里所有 UIAbility 跑在同一个主进程，所有同一类型的 ExtensionAbility 跑在另一个独立进程；进程名没有固定规则，和进程类型没有直接关联，文档写明不能用于业务逻辑判断
- 〔原因〕卡里鸿蒙设备上，WorkSchedulerExtensionAbility 跑在名为 <bundleName>:workScheduler 的进程里；它改库以后，单独查询数据库得到的已是改后的数据，界面进程里只靠进程内事件刷新的已打开列表仍显示改库前的条目，直到这个列表重新查询
- 〔原因〕@ohos.events.emitter（从 '@kit.BasicServicesKit' 导入 emitter）只提供进程内的事件收发：命名空间级的 emitter.on、emitter.emit 基于进程内的全局事件队列，同一进程的任意线程都能订阅和发布；Emitter 实例之间相互隔离；不提供跨进程的事件收发
- 〔原因〕RdbStore.on(event: string, interProcess: boolean, observer: Callback<void>): void 与 RdbStore.emit(event: string): void（API 10 起）：interProcess 为 true 时注册进程间的自定义事件监听，为 false 时只监听本进程；调 emit(event) 时通知经 on 注册的进程间或进程内监听；事件名不能和 dataChange、autoSyncProgress、statistics 重名；设备不支持时报 801；取消用 off(event, interProcess, observer?)
- 〔做法第 1 步〕UIAbility.onForeground(): void（API 9 起）：应用首次启动到前台和从后台转入前台时都会触发；是同步接口，不支持异步回调（API 20 起另有 onWillForeground、onDidForeground）
