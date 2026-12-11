# 源退出进程后实际重建入口时，按前台重启契约恢复界面和入口门控

ID：`lesson-cfb37bf04350bc5f558a` · 版本：1

[本主题](index.md)

## 何时使用

System.exit、Runtime.exit 或 killProcess 被包成 restartApp，调用点承诺设置生效后返回、导入通知进入主页或界面恢复，目标写成 terminateSelf 并等待用户手动打开。

## 适用情境

用于源主动触发的进程重启。规格关联真正调用点和预期终态，目标接重启、场景快照与有门的冷启消费。

## 例外与边界

- 调用点确实结束任务且无重开合约时沿所属 Ability 的退出路径。系统回收或恢复已有任务另按任务恢复条件处理。
- 没有已获批的退出兜底时，真实重启不可达应保留失败提示与可重试入口。

## 原因

退出进程、任务保留和系统重建是三个独立动作。只有退出会让用户留在桌面，离开重启前保存的界面和冷启门控也可能丢失。

## 做法

1. 先将进程退出 API 的注释、调用方、原任务或新 Intent 及保存态连起来，写明实际重启到哪一页、是否重新验密和哪些状态接续。各功能规格与服务契约都指向该终态，冲突时从源实走调用路径纠正规格。
2. Stage API 12 起，在主线程且实际窗口获焦时，用当前 ApplicationContext.restartApp(want) 重启并拉起本应用目标 UIAbility。通知冷启触发但还未获焦时暂存一次重启请求，在相应 WindowStage 的 ACTIVE 回调执行，去重并解除监听。
3. 重启前把源需要保留的轻量状态及启动原因写进 Want.parameters，复杂持久数据先完成保存。新 Ability 从已校验参数恢复状态，按源入口门控消费已识别的重启请求，重建完成后清一次性请求，避免再次触发重启。
4. 启动被拒绝时按批准差异处理，有源或裁决允许仅退出的兜底才执行 context.terminateSelf。源需要保持当前界面时保留错误返回，等待实际获焦或允许再次请求后重试。

来源支持：2 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-29db923e9cadbe8ce53c](../../../store/cases/case-29db923e9cadbe8ce53c/aa92466b00c3c3bc5eadb4e83e006fcff79e7f08502b0bb49fa74f7777666761.json) · 结论：diagnosis, recommendation:3
  卡片版本：`aa92466b00c3c3bc5eadb4e83e006fcff79e7f08502b0bb49fa74f7777666761`
- [case-f85c825bb16d5a79901c](../../../store/cases/case-f85c825bb16d5a79901c/3b1b9007616b4e373f4e7b0c5200cd412af7e5a4336c4ddc52d6a4b465a5b552.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`3b1b9007616b4e373f4e7b0c5200cd412af7e5a4336c4ddc52d6a4b465a5b552`
