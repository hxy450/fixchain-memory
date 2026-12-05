# 源端在保存带提醒的新任务后请求通知权限时，目标在同一保存后时点请求授权；拒绝码 1600004、1700001 归为未授权而非系统故障

ID：`lesson-1f90c20cca7c21b2bd22` · 版本：2

[本主题](index.md)

## 何时使用

提醒与通知授权的规格提取和实现阶段，决定何时调用 requestEnableNotification、以及如何分类授权与提醒发布的拒绝结果时

## 适用情境

Android 在新建任务保存成功并刷新列表后，仅当任务有提醒时间才调用通知或精确闹钟权限检查（checkForPermissions 一类），拒绝后任务保留；目标把权限业务划给提醒模块，任务模块只经保存后端口接线；HarmonyOS 用 notificationManager.requestEnableNotification 请求授权、reminderAgentManager.publishReminder 发布提醒。

## 例外与边界

- 源端在别的用户动作（如打开提醒设置、首次启动）请求权限时，按源端时点，不挪到保存后

## 原因

把请求挪到另设的面板按钮后，用户按源端路径保存提醒任务时从不出现授权框，提醒无法投递。用户在授权框点拒绝时 requestEnableNotification 以 1600004 reject，通知未开启时 publishReminder 以 1700001 reject；把它们当成系统失败，界面显示可重试的通用错误而不是授权说明。把等待用户操作的授权调用套进发布类操作的固定超时，用户稍慢就被判为状态未知。

## 做法

1. 在源端调用权限检查的同一用户事件对应的端口请求授权：保存成功并刷新后、仅新建且有提醒时间时，以 UIAbilityContext 调 requestEnableNotification；拒绝不回滚已保存的任务，不另造面板入口代替原时点。
2. 授权与发布结果按错误码分类：1600004、1700001 归为未授权，显示具体授权说明、不走通用失败重试；publishReminder 的 201 不归此类：它要的 ohos.permission.PUBLISH_AGENT_REMINDER 是 system_grant 权限，在 module.json5 声明后安装时即授予，201 说明没声明或应用身份不满足接口约束，用户在授权框里改不了，按权限配置或应用身份问题报出；其余码才按系统故障处理。
3. 等待用户在系统授权框操作的调用，不套用发布、取消类系统操作的固定超时。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-b695e8473095d2e754b0](../../../store/cases/case-b695e8473095d2e754b0/498ec6d4f6d04d2a2accd1723af1f8820446db7391de9929e14ac9c1380260ba.json) · 结论：diagnosis, recommendation:1, recommendation:4, recommendation:5
  卡片版本：`498ec6d4f6d04d2a2accd1723af1f8820446db7391de9929e14ac9c1380260ba`
