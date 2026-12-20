# 打开系统设置的显式 Want 包名随设备与系统版本变化：写前在目标设备核对，启动失败要可观察，不照抄参考里标“已验证”的值

## 何时使用

系统能力实现阶段，为“打开系统设置/应用权限页”编写 startAbility 显式 Want（bundleName/abilityName）时；维护迁移 skill 参考中的系统应用包名时；只为重开被拒权限时改用 requestPermissionOnSetting；只为让用户打开本应用通知时改用 notificationManager.openNotificationSettings

## 适用情境

源端经 Settings.ACTION_* 一类 Intent 跳转系统设置（全部文件访问、应用详情等）；目标为 HarmonyOS NEXT 应用，需要以显式 Want 指定系统设置应用，规格与源码都不给目标包名，可查到的参考文档给出硬编码的厂商设置包名并标注已验证。跳设置只是为了让用户重新打开已被拒绝的运行时权限时，目标可以用 abilityAccessCtrl 的 requestPermissionOnSetting（API 12 起）由系统弹出权限设置框，不需要设置应用的包名；代码已经这样写的照留，不改成显式 Want。 跳设置是为了让用户打开本应用的通知（源端 Settings.ACTION_APP_NOTIFICATION_SETTINGS 加 EXTRA_APP_PACKAGE，或通知授权框被拒后 requestEnableNotification 不再弹框）时，目标用 notificationManager.openNotificationSettings（API 13 起）拉起本应用的通知设置，同样不需要设置应用的包名。

## 原因

系统设置应用的包名是与设备、系统版本相关的常量，参考里的“已验证”只对其当时的设备成立；startAbility 被拒后若只在 catch 里记日志，按钮在用户看来就是点了没反应。来源中实现者照抄参考中的 com.huawei.settings，HarmonyOS NEXT 真机上的设置应用为 com.huawei.hmos.settings，两个权限页的“打开设置”都失效，直到视觉验证才发现。

## 做法

1. 有设备时写前用 hdc shell bm dump -a 查找设置应用包名，再用 bm dump -n <包名> 取 Ability 名（来源 HarmonyOS NEXT 手机为 com.huawei.hmos.settings / com.huawei.hmos.settings.MainAbility）；生成期无法核对时，在交付报告或验证清单登记“打开设置需真机确认”。
2. startAbility 失败要让调用方可观察（返回结果或给用户提示），不只 hilog 后吞掉。
3. 维护参考文档时为系统应用包名注明验证时的系统版本与设备，HarmonyOS NEXT 与旧版 EMUI/HarmonyOS 分开写。
4. 源端直达本应用通知设置时，调用 notificationManager.openNotificationSettings(context) 打开本应用的通知设置；只有它失败（Promise 被拒；错误码 1600018 表示本应用的通知设置窗口已经在显示，不算失败、不退回）时才退回显式 Want 跳设置并给出提示，不照搬同页因没有按应用目标而跳设置首页的 Want。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1；平台 android-36 的 data/api-versions.xml；不涉及依赖库。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔何时使用 / 适用情境 / 做法第 4 步〕notificationManager.openNotificationSettings(context: UIAbilityContext): Promise<void>（首段 @since 13，只能在 Stage 模型下用，系统能力 SystemCapability.Notification.NotificationSettings；notificationManager 从 @kit.NotificationKit 导入）拉起本应用的通知设置界面，以半模态形式呈现，用户在里面设置本应用的通知开关和通知提醒方式（振动、铃声等），不需要设置应用的包名；文档写明 requestEnableNotification 弹窗被用户拒绝后可用它引导用户手动开启。Promise 无返回值，不告诉调用方用户最后开没开通知；被拒时的错误码：801 设备不支持（API 18 起才有这个码）、1600001 内部错误、1600003 连不上服务、1600018 本应用的通知设置窗口已经在显示
- 〔适用情境 / 做法第 4 步〕Settings.ACTION_APP_NOTIFICATION_SETTINGS（"android.settings.APP_NOTIFICATION_SETTINGS"，API 26 起）打开单个应用的通知设置页，要显示哪个应用由 extra Settings.EXTRA_APP_PACKAGE（"android.provider.extra.APP_PACKAGE"，API 26 起）给出包名
- 〔适用情境〕notificationManager.requestEnableNotification(context: UIAbilityContext): Promise<void>（另有 callback 重载，这两个带 context 的重载首段 @since 10；不带 context 的两个重载 API 12 起废弃）在发布通知前拉起通知授权弹窗，只能在应用界面加载完成（loadContent 成功）后调用；用户在弹窗里拒绝授权后，再调用它也不会再拉起弹窗。弹窗已在显示时报 1600013，另有 1600004 Notification disabled（这两个码 API 11 起）
- 〔原因 / 做法第 1 步〕HarmonyOS NEXT 手机上系统设置应用的包名是 com.huawei.hmos.settings，入口 Ability 是 com.huawei.hmos.settings.MainAbility；显式 Want 写成 com.huawei.settings 时拉不起设置页
- 〔原因 / 做法第 2 步〕UIAbilityContext.startAbility 只能在调用方处于前台时拉起；显式 Want 指向的 Ability 不存在时 Promise 以 BusinessError 16000001（The specified ability does not exist）被拒，目标组件不可见时报 16000004；失败只体现在 Promise 拒绝上
- 〔做法第 4 步〕同族的 notificationManager.openNotificationSettingsWithResult(context: UIAbilityContext): Promise<NotificationSetting>（文档标起始版本 26.0.0，超出本机 SDK 的 API 23，本机声明里没有）同样以半模态拉起本应用的通知设置，半模态关闭时返回用户设置后的 NotificationSetting，可据此判断用户是否开启了通知；错误码与 openNotificationSettings 相同（801、1600001、1600003、1600018）
