# WorkScheduler 扩展在独立进程改数据时，UIAbility 回前台让已打开的相关列表重新查询

ID：`lesson-1907e0cebdb71f29d854` · 版本：1

[本主题](index.md)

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

## 来源（按需复核）

- [case-0f6a415a98c875e01440](../../../store/cases/case-0f6a415a98c875e01440/8aa1cd7c8698eae3a44805f047c5c331bc35c4e910ed583dd82877129d9f8a2f.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`8aa1cd7c8698eae3a44805f047c5c331bc35c4e910ed583dd82877129d9f8a2f`
