# 打开系统设置的显式 Want 包名与子页名随设备和系统版本变化：写前在目标设备核对，启动失败要可观察，不照抄参考里标“已验证”的值

## 何时使用

系统能力实现阶段，为“打开系统设置/应用权限页”编写 startAbility 显式 Want（bundleName/abilityName）时；维护迁移 skill 参考中的系统应用包名时；只为重开被拒权限时改用 requestPermissionOnSetting；只为让用户打开本应用通知时改用 notificationManager.openNotificationSettings；为直达某个设置子页确定 uri 页名时；为后台定位一类“设置/去授权”按钮决定跳到哪里时

## 适用情境

源端经 Settings.ACTION_* 一类 Intent 跳转系统设置（全部文件访问、应用详情等）；目标为 HarmonyOS NEXT 应用，需要以显式 Want 指定系统设置应用，规格与源码都不给目标包名，可查到的参考文档给出硬编码的厂商设置包名并标注已验证。跳设置只是为了让用户重新打开已被拒绝的运行时权限时，目标可以用 abilityAccessCtrl 的 requestPermissionOnSetting（API 12 起）由系统弹出权限设置框，不需要设置应用的包名；代码已经这样写的照留，不改成显式 Want。 跳设置是为了让用户打开本应用的通知（源端 Settings.ACTION_APP_NOTIFICATION_SETTINGS 加 EXTRA_APP_PACKAGE，或通知授权框被拒后 requestEnableNotification 不再弹框）时，目标用 notificationManager.openNotificationSettings（API 13 起）拉起本应用的通知设置，同样不需要设置应用的包名。 也包括源端直达某个具体设置页（如 Settings.ACTION_DATE_SETTINGS），规格、源码和工程公共封装都给不出鸿蒙页名；以及源端在说明弹窗后 requestPermissions(ACCESS_BACKGROUND_LOCATION) 由系统打开本应用的后台定位授权界面。

## 原因

系统设置应用的包名是与设备、系统版本相关的常量，参考里的“已验证”只对其当时的设备成立；startAbility 被拒后若只在 catch 里记日志，按钮在用户看来就是点了没反应。来源中实现者照抄参考中的 com.huawei.settings，HarmonyOS NEXT 真机上的设置应用为 com.huawei.hmos.settings，两个权限页的“打开设置”都失效，直到视觉验证才发现。子页 uri 也是要实测的常量：未知页名时启动调用照样成功、打开的是只有返回键的空白页，失败提示分支不会触发。运行时弹框给不了的权限另有系统的权限设置面板，只跳应用详情页让用户自己找，比源端多好几步。

## 做法

1. 有设备时写前用 hdc shell bm dump -a 查找设置应用包名，再用 bm dump -n <包名> 取 Ability 名（来源 HarmonyOS NEXT 手机为 com.huawei.hmos.settings / com.huawei.hmos.settings.MainAbility）；生成期无法核对时，在交付报告或验证清单登记“打开设置需真机确认”。直达某个设置子页时，uri 页名同样只取设备实测过的值（用 aa start -b <设置包名> -a <Ability 名> -U <页名> 逐个打开，看到目标页标题才算，启动成功不算）；核不到时传空 uri 打开设置首页并登记是哪个子页待实测，不传猜的页名（本次模拟器实测日期和时间页为 date_and_time，date_time 打开空白页）。
2. startAbility 失败要让调用方可观察（返回结果或给用户提示），不只 hilog 后吞掉。
3. 维护参考文档时为系统应用包名注明验证时的系统版本与设备，HarmonyOS NEXT 与旧版 EMUI/HarmonyOS 分开写。
4. 源端直达本应用通知设置时，调用 notificationManager.openNotificationSettings(context) 打开本应用的通知设置；只有它失败（Promise 被拒；错误码 1600018 表示本应用的通知设置窗口已经在显示，不算失败、不退回）时才退回显式 Want 跳设置并给出提示，不照搬同页因没有按应用目标而跳设置首页的 Want。
5. 源端按钮是让用户授予运行时弹框给不了的本应用权限（如前台定位已授予后的后台定位 ohos.permission.LOCATION_IN_BACKGROUND）时，用 abilityAccessCtrl 的 requestPermissionOnSetting 拉起系统授权面板，仅当调用抛错时回退应用设置页；不直接跳应用详情页，也不凭“弹框申请不了”就登记为只能去设置页的平台差异。

来源支持：4 张卡 · 3 次迁移 · 3 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1；平台 android-36 的 data/api-versions.xml；不涉及依赖库。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔何时使用 / 适用情境 / 做法第 4 步〕notificationManager.openNotificationSettings(context: UIAbilityContext): Promise<void>（首段 @since 13，只能在 Stage 模型下用，系统能力 SystemCapability.Notification.NotificationSettings；notificationManager 从 @kit.NotificationKit 导入）拉起本应用的通知设置界面，以半模态形式呈现，用户在里面设置本应用的通知开关和通知提醒方式（振动、铃声等），不需要设置应用的包名；文档写明 requestEnableNotification 弹窗被用户拒绝后可用它引导用户手动开启。Promise 无返回值，不告诉调用方用户最后开没开通知；被拒时的错误码：801 设备不支持（API 18 起才有这个码）、1600001 内部错误、1600003 连不上服务、1600018 本应用的通知设置窗口已经在显示
- 〔适用情境 / 做法第 4 步〕Settings.ACTION_APP_NOTIFICATION_SETTINGS（"android.settings.APP_NOTIFICATION_SETTINGS"，API 26 起）打开单个应用的通知设置页，要显示哪个应用由 extra Settings.EXTRA_APP_PACKAGE（"android.provider.extra.APP_PACKAGE"，API 26 起）给出包名
- 〔适用情境〕notificationManager.requestEnableNotification(context: UIAbilityContext): Promise<void>（另有 callback 重载，这两个带 context 的重载首段 @since 10；不带 context 的两个重载 API 12 起废弃）在发布通知前拉起通知授权弹窗，只能在应用界面加载完成（loadContent 成功）后调用；用户在弹窗里拒绝授权后，再调用它也不会再拉起弹窗。弹窗已在显示时报 1600013，另有 1600004 Notification disabled（这两个码 API 11 起）
- 〔原因 / 做法第 1 步〕HarmonyOS NEXT 手机上系统设置应用的包名是 com.huawei.hmos.settings，入口 Ability 是 com.huawei.hmos.settings.MainAbility；显式 Want 写成 com.huawei.settings 时拉不起设置页
- 〔原因 / 做法第 2 步〕UIAbilityContext.startAbility 只能在调用方处于前台时拉起；显式 Want 指向的 Ability 不存在时 Promise 以 BusinessError 16000001（The specified ability does not exist）被拒，目标组件不可见时报 16000004；失败只体现在 Promise 拒绝上
- 〔做法第 4 步〕同族的 notificationManager.openNotificationSettingsWithResult(context: UIAbilityContext): Promise<NotificationSetting>（文档标起始版本 26.0.0，超出本机 SDK 的 API 23，本机声明里没有）同样以半模态拉起本应用的通知设置，半模态关闭时返回用户设置后的 NotificationSetting，可据此判断用户是否开启了通知；错误码与 openNotificationSettings 相同（801、1600001、1600003、1600018）
- 〔适用情境 / 做法第 5 步〕abilityAccessCtrl.createAtManager().requestPermissionOnSetting(context: Context, permissionList: Array<Permissions>): Promise<Array<abilityAccessCtrl.GrantStatus>>（import { abilityAccessCtrl } from '@kit.AbilityKit'；首段 @since 12）拉起权限设置弹窗，context 只支持 UIAbilityContext、UIExtensionContext；permissionList 只收已在 module.json5 声明、同一权限组的 user_grant 权限；授权结果在返回的数组里（PERMISSION_DENIED = -1、PERMISSION_GRANTED = 0）
- 〔做法第 5 步〕requestPermissionOnSetting 的 Promise 被拒时的错误码：12100001 参数无效（含权限没在 module.json5 声明、不属同一权限组、含 system_grant 权限）、12100009 内部错误、12100011 列表里的权限都已授予、12100012 含有未被用户撤销的权限、12100014 这类权限不能经弹窗向用户申请（API 21 起）。文档写调用它之前应用要先调过 requestPermissionsFromUser
- 〔做法第 5 步〕ohos.permission.LOCATION_IN_BACKGROUND 是 user_grant、normal 级权限：要和前台位置权限一起在 module.json5 声明（APPROXIMATELY_LOCATION，精确定位再加 LOCATION），先用 requestPermissionsFromUser 申请前台位置；权限文档写的流程是前台被允许后引导用户到系统“设置”里授予后台位置，前台被拒时引导到“设置”或调 requestPermissionOnSetting 再次拉起权限设置弹窗
- 〔做法第 5 步〕前台定位已授予、后台定位未授予时，requestPermissionOnSetting(context, ['ohos.permission.LOCATION_IN_BACKGROUND']) 拉起了系统的后台定位授权面板，面板上可选 Allow background access 或 Deny
- 〔做法第 5 步〕abilityAccessCtrl 的 openPermissionOnSetting（API 22 起）只支持授权方式为 manual_settings 的权限，传其他类型（如 user_grant 的位置权限）返回 12100014
- 〔原因 / 做法第 1 步〕显式 Want（同时给 bundleName 和 abilityName）里的 uri 不参与匹配目标组件，只原样传给它：页名是否被目标应用认识，不反映在 startAbility 的成败上
- 〔原因 / 做法第 1 步〕模拟器上向 com.huawei.hmos.settings 发显式 Want：uri 为 date_and_time 时打开日期和时间页；uri 为 date_time、date_time_settings、date_time_entry、system_time、time_settings 时打开只有返回键的空白页，启动调用本身仍成功
- 〔做法第 1 步〕aa start 用 -b 给 bundleName、-a 给 abilityName、-U 给 URI（只支持传字符串；-A 是 action），目标组件的 exported 不能为 false；bm dump -a 查系统已安装的所有应用，bm dump -n <包名> 查单个应用的详细信息
