# 源端在保存带提醒的新任务后请求通知权限时，目标在同一保存后时点请求授权；拒绝码 1600004、1700001 归为未授权而非系统故障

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕notificationManager.requestEnableNotification(context: UIAbilityContext): Promise<void>（从 @kit.NotificationKit 导入 notificationManager；带 context 的 Promise、callback 两个重载 API 10 起，不带 context 的两个重载 API 9 起、API 12 起废弃）拉起通知授权弹窗让用户选择：用户允许时 Promise 兑现；用户拒绝时以 1600004（Notification disabled，API 11 起）拒绝；授权弹窗已在显示时以 1600013（A notification dialog box is already displayed，API 11 起）拒绝；另有 401 参数错误、1600001 内部错误、1600002 序列化错误、1600003 连接服务失败
- 〔做法第 1 步〕requestEnableNotification 只能在应用界面加载完成（windowStage.loadContent 成功）以后调用；文档写第一次调用会弹窗让用户选择，用户拒绝授权以后，这个接口无法再次拉起弹窗；再次申请要拉起通知设置半模态界面：本机 SDK 有 openNotificationSettings(context: UIAbilityContext): Promise<void>（API 13 起），文档 master 另有关闭时返回设置结果的 openNotificationSettingsWithResult（起始版本 26.0.0，超出本机 SDK 的 API 23）
- 〔做法第 1 步〕页面里取 UIAbilityContext 的写法：this.getUIContext().getHostContext() as common.UIAbilityContext（UIContext.getHostContext(): Context | undefined，API 12 起；common 从 @kit.AbilityKit 导入）
- 〔做法第 1 步〕notificationManager.isNotificationEnabled(): Promise<boolean>（API 11 起）查询本应用的通知是否已授权，true 表示已开启；文档示例在它返回 false 时才调 requestEnableNotification
- 〔做法第 2 步〕通知错误码 1600004（Notification disabled）：应用的通知开关为关闭状态时返回，处理是在通知设置里开启应用通知开关；requestEnableNotification 在用户拒绝授权时返回的就是它
- 〔原因 / 做法第 2 步〕reminderAgentManager.publishReminder(reminderReq: ReminderRequest): Promise<number>（从 @kit.BackgroundTasksKit 导入，API 9 起，另有 callback 重载）返回提醒 id；需要 ohos.permission.PUBLISH_AGENT_REMINDER，文档要求先经 requestEnableNotification 取得通知授权再调用；错误码 201 权限校验失败（文档列出，声明的 @throws 没列）、401 参数错误、1700001 通知使能未开启（可能原因：未申请通知使能、应用通知开关关闭）、1700002 提醒数量超出限制
- 〔做法第 2 步〕ohos.permission.PUBLISH_AGENT_REMINDER 是 normal 级、system_grant 权限：在配置文件里声明后，用户安装应用时系统自动授予，不弹用户授权框；通用错误码 201 的可能原因是配置文件未声明对应权限、敏感权限未经用户授予、应用身份不满足接口的权限调用约束
- 〔做法第 3 步〕requestEnableNotification 的结果随用户在授权弹窗里的选择返回（授权成功时 err 为 undefined，否则为错误对象，拒绝即 1600004）；文档没有给这个等待规定超时
