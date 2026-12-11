# 入口拟注册全局异常观察器时，以明确接管要求和源退出验收决定注册、线程范围及终态

ID：`lesson-70f91a1de2e7d8f3590d` · 版本：3

[本主题](index.md)

## 何时使用

Stage 入口准备注册或已注册 errorManager.on，需求涉及 JS 未捕获异常的自定义记录、退出策略或线程范围；源崩溃退出须复刻但模板、规格或派工顺手加了观察器时适用。ErrorObserver 被写入 implements 或以无明确类型的回调对象注册时也适用。

## 适用情境

用于实现一份明确的应用级异常处理契约。先区分仅主线程的 JS_CRASH 与整个进程所有线程的异常。

## 例外与边界

- 只需采集系统崩溃日志时沿用系统默认处理，API 11 起可用 HiAppEvent 订阅 APP_CRASH。已有满足线程范围和退出策略的观测器时复用注册点。
- 只要求复刻源异常的系统崩溃退出，或入口说明仅转述模板经验时，保留系统处理。用户原始要求或验收同时明确要求接管和退出时，先明确是否接受应用主动退出及对应崩溃记录差异。

## 原因

没有接入自定义观测器时，约定的应用级处理不会执行。观测器捕获 JS_CRASH 后应用不会自动退出，缺退出策略会让故障后的界面继续运行。把 class 写进 implements 会卡在 ArkTS 编译，应用无法构建。

## 做法

1. 先从用户要求或验收原文确定是否明确接管及是否必须保留系统崩溃退出；只有系统崩溃退出契约、或者接管和退出冲突尚未定时，移除这条路径额外的注册、注销及专用状态。明确接管时，主线程用 @kit.AbilityKit 的 errorManager 在负责观测的 UIAbility.onCreate 注册一次 on('error', observer)（API 9 起）并保存 id；跨线程走第 4 步。
2. 实现主线程观察器时，用 const observer: errorManager.ErrorObserver = { onUnhandledException: (errMsg: string): void => {...} } 承载回调。API 10 起若契约还处理上报到 JS 层的 Error 对象，加入 onException: (errObject: Error): void => {...}，将重叠回调归入同一报告及退出策略。
3. UIAbility 正常销毁时在 onDestroy 为成功注册的 id 调用 errorManager.off('error', id)，等候或处理注销的 Promise。保留正常清理与故障回调中退出两条路径。
4. API 18 起若明确覆盖 Worker 或 TaskPool 等进程内其他线程，用 errorManager.on('globalErrorOccurred', listener) 并保持函数有效，回收时在注册线程用 errorManager.off('globalErrorOccurred', listener) 传同一函数。API 18 以下的主线程方案只能满足主线程范围。
5. 故障回调先完成契约规定的同步记录或上报。已明确接受接管后由应用主动退出时，在回调末尾调用 @kit.ArkTS 的 process.ProcessManager.exit(code)，用项目规定的退出码；系统崩溃记录属验收内容时走默认处理路径。
6. 向同一模块传观察者时按声明种类选择对象形式。implements 只用于 interface，声明为 class 且 SDK 接受具名回调字面量时按第 2 步构造，形参是函数类型时直接传同签名函数。

## 可选检查

- 只核该入口是否按契约接通线程范围、成功注册对应的注销，以及记录后是否走到指定的退出路径。
- 构建覆盖实际注册文件，核对观察者字段声明与 on 的形参类型。由主线程统一构建时，把构建检查和具体类型约束随修复交接。
- 触发约定的未捕获异常，核进程是否结束及系统崩溃日志；仅被回调捕获时也核界面是否卡在故障帧。

来源支持：3 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-0c59c27ee4ceac59cb60](../../../store/cases/case-0c59c27ee4ceac59cb60/96f661b25fde8482b2c2cf050a4149e3ea3db8069fff8fd69aa46298213fc885.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`96f661b25fde8482b2c2cf050a4149e3ea3db8069fff8fd69aa46298213fc885`
- [case-28990049b25bf1086836](../../../store/cases/case-28990049b25bf1086836/4c3037100e303a3b9a9c78b8d172f92cb23342e0be0d2c8c467948a720e3723f.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`4c3037100e303a3b9a9c78b8d172f92cb23342e0be0d2c8c467948a720e3723f`
- [case-caee5090ea39aacf78ee](../../../store/cases/case-caee5090ea39aacf78ee/e27909fb85eb966a757338915fa1574b5e9763bb3bc509c246ce03a958d9dc6d.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`e27909fb85eb966a757338915fa1574b5e9763bb3bc509c246ce03a958d9dc6d`
