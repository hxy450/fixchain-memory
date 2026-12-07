# 用户在前台触发、界面要等结果的安卓一次性同步（下拉刷新、导入后、首启获取）映射成进程内可等待执行，不交 workScheduler 延迟任务

## 何时使用

规格提取与服务实现阶段，为安卓 WorkManager 一次性同步（enqueueUniqueWork 的 OneTimeWorkRequest）选择鸿蒙执行机制，并决定调用方何时重新查询时

## 适用情境

源端下拉刷新、导入订阅后、首启建默认账户后等用户动作调用一次性同步方法，入队不带约束的 OneTimeWorkRequest，界面靠 Room Flow 或 WorkInfo 状态在同步写完后自动刷新；目标候选是 workScheduler.startWork 的延迟任务，或进程内可等待、串行化的同步函数。规格映射表可能写着“WorkManager 一次性任务 → workScheduler 一次性任务”。

## 例外与边界

- 用户不等结果（周期刷新、可推迟的后台补偿）时，仍映射到 workScheduler，WorkInfo 按源端约束设触发条件（源端没有约束的至少设 networkType: NETWORK_TYPE_ANY 一个条件）；用户在前台触发、要等结果的任务带真实约束（如只在 Wi‑Fi 或充电时执行）时，发起时先在进程内检查同一约束，满足就照做法第 1 步进程内执行，不满足才交 workScheduler 并按该约束设触发条件（安卓在应用主进程存活时，带约束的一次性任务也是约束一满足就在进程内开始执行；要求设备空闲（work-runtime 2.7.1 起）和内容 URI 触发这两类约束除外，只由系统后台调度器调度）

## 原因

workScheduler 是延迟任务：WorkInfo 至少要设一个触发条件，否则 startWork 抛 401；被接受也只是进入执行队列，条件满足后系统还要按内存、功耗、设备温度和用户使用习惯统一调度，并按应用活跃分组限制执行频率，回调在系统单独创建的扩展进程里运行。把用户等待结果的前台同步交给它，下拉、导入和首启都取不到新数据；入队后立即重查只会读到旧数据。

## 做法

1. 按触发者区分源端一次性任务：用户在前台触发、界面要展示结果的（下拉刷新、导入后同步、首启获取）映射成进程内可等待的同步函数，与其他同步串行执行；周期任务和可推迟的后台任务才交给 workScheduler。
2. 规格验收写成“同步完成后列表含服务端新条目”，不写成“以当前账户入队”。
3. 调用方等同步完成再重查：下拉在 await 返回后重载列表，导入完成后重查；源端靠数据库流或作业状态自动刷新的页面，订阅同步完成信号（如完成时间戳）后重查，不在发起后立即读取。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 依赖库 androidx.work:work-runtime 2.0.1、2.7.1、2.12.0（Google Maven 源码包）；平台资源和框架源码不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕androidx.work（work-runtime 2.0.1、2.7.1、2.12.0 源码一致）：入队后可调度的任务同时交给系统后台调度器（系统 API 23 及以上为 JobScheduler，2.0.1、2.7.1 在更低 API 上换成 GCM 或 AlarmManager 调度器）和应用进程内的 GreedyScheduler；状态为 ENQUEUED、没有约束、没有初始延迟、也不在退避中的 OneTimeWorkRequest，GreedyScheduler 立即在应用进程内开始执行，不等系统后台调度器；有初始延迟或处在退避中、还没到计划时间的任务，2.7.1、2.12.0 的 GreedyScheduler 在进程内用 DelayedWorkTracker 定时、到点再按上面的规则处理，2.0.1 不接这类任务（也不接周期任务），只交给系统后台调度器。2.7.1、2.12.0 的 GreedyScheduler 只在应用主进程（进程名等于 applicationInfo.processName，Configuration 另设了 defaultProcessName 时以它为准）里这样做，其他进程忽略（2.0.1 没有这项判断）；2.12.0 的 Configuration 另有 setGreedySchedulerEnabled，应用没有另设为 false 时 GreedyScheduler 启用。
- 〔例外与边界〕同一版本范围里，带约束的 OneTimeWorkRequest 在应用主进程存活时也由 GreedyScheduler 在进程内跟踪约束：约束全部满足时立即在进程内开始执行（入队时已满足就是立即执行），执行中约束变为不满足时停止该任务；内容 URI 触发约束不在进程内跟踪，2.7.1、2.12.0 里要求设备空闲的约束也不在进程内跟踪，这两类只由系统后台调度器调度。
- 〔适用情境〕WorkManager.enqueueUniqueWork(name, ExistingWorkPolicy.REPLACE, request)：这个名字下已有任务记录时，先取消其中未完成的（ENQUEUED、RUNNING、BLOCKED；正在执行的 Worker 被停止），再删除这个名字下的全部记录（含已结束的），然后插入新任务并触发调度；ExistingWorkPolicy.KEEP 在同名任务里有 ENQUEUED 或 RUNNING 的时什么都不做，同名任务都已结束（SUCCEEDED、FAILED、CANCELLED）或只剩 BLOCKED 时按 REPLACE 同样处理、新任务照常入队（work-runtime 2.0.1、2.7.1、2.12.0）。
- 〔原因〕workScheduler.startWork(work: WorkInfo): void（import { workScheduler } from '@kit.BackgroundTasksKit'，API 9 起，仅 Stage 模型）申请延迟任务，成功后任务进入执行队列、满足触发条件后由系统调度执行；WorkInfo 的 workId、bundleName（须为本应用包名）、abilityName 必填，且至少设一个触发条件：networkType（workScheduler.NetworkType 的 NETWORK_TYPE_ANY、NETWORK_TYPE_MOBILE、NETWORK_TYPE_WIFI、NETWORK_TYPE_BLUETOOTH、NETWORK_TYPE_WIFI_P2P、NETWORK_TYPE_ETHERNET）、isCharging、chargerType、batteryLevel、batteryStatus、storageRequest、isDeepIdle 等；可选条件缺省表示触发不依赖它；循环任务间隔至少 2 小时；earliestStartTime（API 22 起）设首次执行距申请的间隔，默认 0。
- 〔原因〕WorkInfo 只有 workId、bundleName、abilityName 这类必填项、没有任何触发条件时，workScheduler.startWork 抛 BusinessError 401（信息为 Parameter error.The workinfo condition cannot be empty.），任务没有被申请；WorkInfo 设了 networkType: NETWORK_TYPE_ANY 时申请被接受，但一次性任务在卡里的测试观察期内没有被执行。
- 〔原因〕延迟任务的调度：系统按任务条件和内存、功耗、设备温度、用户使用习惯统一决定调度时机，内存不足或温度达到一定档位时延后；按应用活跃分组限制延迟任务的执行频率（活跃分组最小间隔 2 小时、经常使用分组 4 小时、常用分组 24 小时、极少使用分组 48 小时，受限使用和从未使用分组禁止）；到时系统回调 WorkSchedulerExtensionAbility 的 onWorkStart(work)，并为应用单独创建一个扩展进程承载它，单次回调最长运行 2 分钟、超时不取消则终止该进程；一个应用同一时刻最多 10 个延迟任务。
- 〔做法第 3 步〕@Monitor（API 12 起，状态管理 V2）：在 @ComponentV2 组件里只能监听 @Local、@Param、@Provider、@Consumer、@Computed 装饰的变量；被监听的是类对象时只感知整体替换，要监听它的某个属性（如 'svc.lastSyncAt' 这样的路径），该类须用 @ObservedV2 装饰、该属性用 @Trace 装饰；回调在新旧值严格不等（!==）时触发，一次事件中多次修改按初值与终值比较，给属性重复赋同一个值不触发。V1 的 @Watch 同样按严格相等判断，在属性变更后同步执行回调。
- 〔例外与边界〕进程内判断当前网络：connection.getDefaultNetSync(): NetHandle（import { connection } from '@kit.NetworkKit'，API 9 起，需权限 ohos.permission.GET_NETWORK_INFO）返回系统默认网络的句柄，无网络可用时返回 0；connection.getNetCapabilitiesSync(netHandle: NetHandle): NetCapabilities（API 10 起，同一权限）返回能力集：bearerTypes（Array<NetBearType>，只含一种，如 NetBearType.BEARER_WIFI、BEARER_CELLULAR）是网络类型，networkCap 里有 NetCap.NET_CAPABILITY_NOT_METERED 表示流量不计费，有 NET_CAPABILITY_VALIDATED 表示网络管理已验证连通。
- 〔例外与边界〕进程内判断是否在充电：batteryInfo.pluggedType（import { batteryInfo } from '@kit.BasicServicesKit'，API 6 起）是当前连接的充电器类型 BatteryPluggedType：NONE(0) 未连接、AC(1)、USB(2)、WIRELESS(3)；batteryInfo.chargingStatus（BatteryChargeState：NONE、ENABLE、DISABLE、FULL）是电池充电状态；读取失败时返回枚举以外的值。
