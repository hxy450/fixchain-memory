# 源任务保留后要恢复返回栈时，按启动原因恢复完整页序与原路由参数

ID：`lesson-7064adcf303a41a9f2b3` · 版本：2

[本主题](index.md)

## 何时使用

源 rememberNavController 与 NavHost 交给宿主保存状态，或 Activity 从 savedInstanceState 显式还原页面与参数。目标规格只写冷启进首页，或 UIAbility 每次都 loadContent 或重置起始路由，恢复页还假定参数保留类实例。 源系统回收进程后为保留的 Activity 任务重建原栈，而目标无条件读 last_route，只重压末页或把原入栈参数一律改为续玩时也适用。

## 适用情境

用于 Stage Navigation/NavDestination 迁移中的进程回收恢复。规格写明可恢复的路径、参数与业务状态，宿主和页面消费同一份恢复条件。 同时覆盖已经确认需复刻保留任务且采用 App 自己保存快照的路径。

## 例外与边界

- 仅收到非空 savedInstanceState 的可能性或只把它传给 super 的签名不足以判定业务栈可恢复。源明确丢弃页面或源有重定向门槛时按源分支。
- API 14 以下、任务被正常关闭或移除、不具备任务保留能力、设备重启等场景分别按实际支持安排正常入口或获准的持久化替代。
- 退出原因是诊断信号，仍需同一个有效任务或经部署验证可替代的保留门控及有效快照。任务被强停、移除、升级或已确认为丢失时，清除已失效的候选并走源正常入口。

## 原因

源导航控制器可从宿主快照重建原栈。目标重复压首页会覆盖恢复的栈，可恢复的页面参数也只保留受支持的数据形状，类身份和运行期回调无法随之恢复。 Android 保存任务和销毁进程是两件事。只存末页会丢掉返回父页，改写入栈参数会把新局、续玩等不同入口合成同一动作。

## 做法

1. 发现保存机制与目标的固定首页路径冲突时，把首次启动和有恢复数据的重建单列。列出原返回栈顺序、各页参数、受源约定保存的临时状态及无数据时的正常入口。 源由系统保留 Activity 任务及其原 Intent 时，把任务仍在的回收重建与移除任务后的启动单列，按实际源栈和 putExtra 逐页写返回落点及原始参数。
2. Stage API 14 起，在 UIAbility.onCreate、首次进入前台前调用 this.context.setRestoreEnabled(true)，让具备任务保留条件的 Ability 参与备份。module.json5 的 removeMissionAfterTerminate 保持 false 或省略。根 Navigation 设稳定唯一 id 与 recoverable(true)，要求恢复的 NavDestination 可显式设 recoverable(true)，无需恢复的页面显式设 false。
3. 区分普通新启动和恢复启动，以 Want.parameters 的 ohos.ability.params.abilityRecoveryRestart 标记或 onSaveState 写回的专用字段判断。标记识别 true 和字符串 true。API 26.0.0 起可单凭 APP_RECOVERY 判断，之前仅作辅助信号。系统已经恢复窗口与页面时，等待其恢复完成再开放自动跳首页等操作。
4. 在已经确认只开启总开关和页面配置仍无法恢复窗口、且对应恢复入口可触发 WindowStage 恢复的交付环境，恢复分支在 onCreate 调用 this.context.restoreWindowStage(new LocalStorage())，接上 onWindowStageRestore 的窗口初始化。正常 onWindowStageCreate 继续创建页面，恢复分支沿原入口从快照接回页面。
5. 路由参数提交为仅含可序列化字段的普通对象，消费端按字段和值类型解码。类实例用稳定 ID 复查或按字段重建，回调重新接线。源会接续的临时业务状态由 onSaveState 写轻量快照并在 onCreate 读回。
6. 采用已验证的手动恢复时，在 API 10 起的 Entry UIAbility.onCreate 把 launchParam.lastExitReason 交给根路由。只有对应系统回收的 PERFORMANCE_CONTROL 或 RESOURCE_CONTROL 且任务保留门控和快照有效时，才重建该任务的完整栈；NORMAL、UPGRADE、已划掉任务、崩溃后任务已清除、快照无效走正常首启或复启分流。已经由系统恢复的栈由系统分支接回。
7. 手动快照在栈提交后以 getAllPathName() 的顺序和各 getParamByIndex(index) 的原值保存。恢复前验整个序列和参数，再在同一 Navigation 按根到顶一次提交，保留入栈时的新建/续用标志及其它有效字段，禁止只读末页或将该标志统一改写；恢复失败回正常分流。

## 可选检查

- 独立走一次正常启动与后台回收后从保留任务恢复，确认恢复原因、栈顺序和带参数页面。覆盖编辑参数的普通对象解码和缺字段回退。
- 从非根页验证正常结束、强停或升级后的入口，再用已确认的保留任务回收路径检查逐页返回及原参数。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-30dbf63ea8a03d315607](../../../store/cases/case-30dbf63ea8a03d315607/47860a315ee4f801c1ba4b52f117f532f232181c924af32a06de4349baa8fc78.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`47860a315ee4f801c1ba4b52f117f532f232181c924af32a06de4349baa8fc78`
- [case-a8413b6eae04f3be7d9d](../../../store/cases/case-a8413b6eae04f3be7d9d/e49afbd8b4932f80f352dd1810b83550d39997cd137f5bdbb32886ffc5496c67.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`e49afbd8b4932f80f352dd1810b83550d39997cd137f5bdbb32886ffc5496c67`
