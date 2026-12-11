# WorkInfo 只含任务身份与延迟时，给 Stage 延迟任务保留实际触发条件

ID：`lesson-eeda0aa6e8232d2c5f9c` · 版本：1

[本主题](index.md)

## 何时使用

源 JobScheduler 或 WorkManager 的后台刷新无业务约束，或源注释表明网络条件仅为占位。目标 startWork 的 WorkInfo 只含身份、首次延时、持久化与 isRepeat=false。源有真实约束但映射时遗漏也适用。

## 适用情境

用于规格写 WorkInfo 契约和实现 Stage 单次或重复延迟任务。任务加入队列后由系统在满足条件时调度。

## 例外与边界

- 目标已通过保留的真实条件或合规周期字段满足相同约束时沿用。需要精准到点或不许附加任何条件的业务，按已批准的可用通道处理并记录 WorkScheduler 的约束。

## 原因

WorkScheduler 会校验触发条件。任务身份、持久化、单次标记和首次等待仍可构成空条件，注册会被 401 拒绝，后台刷新从未登记。

## 做法

1. 给每条 WorkInfo 写 workId、本应用 bundleName、实际 WorkSchedulerExtensionAbility 的 abilityName，以及至少一个触发条件。源有真实网络、供电、电量或存储约束时映射其生效条件，例如指定 chargerType 时同时设 isCharging: true。按周期运行的用 repeatCycleTime 至少 7200000ms 并且给出 isRepeat 或正数 repeatCount。
2. 源确认仅需尽力而为的单次刷新、没有真实网络约束且允许电池条件时，用已验证可登记的 batteryStatus: workScheduler.BatteryStatus.BATTERY_STATUS_LOW_OR_OKAY，保留独立的持久化与延时约定。该条件覆盖低电告警和恢复正常两类状态，规格不承诺具体执行时刻。
3. API 22 起可用 earliestStartTime 表达距申请的首次等待毫秒数，它不替代触发条件。更低版本沿已选的可用调度路径，若不能保持首发时序，将差异写进验收。startWork 同步返回后用 getWorkStatus(workId) 核注册，另以 onWorkStart 的实际回调确认调度执行。

## 可选检查

- 用单次延时且无触发条件的输入核注册失败，再核约定的非空条件和身份确实进入任务队列。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-0b9ff6168a4b3a953f20](../../store/cases/case-0b9ff6168a4b3a953f20/90eb140ecd4fb71b5eda350e2ab543ffca8c1cfdb4a1d5da39b15b5f09d15afd.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`90eb140ecd4fb71b5eda350e2ab543ffca8c1cfdb4a1d5da39b15b5f09d15afd`
