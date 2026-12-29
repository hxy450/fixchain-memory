# 打开系统设置的显式 Want 包名与子页名随设备和系统版本变化：写前在目标设备核对，启动失败要可观察，不照抄参考里标“已验证”的值

ID：`lesson-4bea916d1ff67e51d455` · 版本：6

[本主题](index.md)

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

## 来源（按需复核）

- [case-3179b80acdad77d3b039](../../../store/cases/case-3179b80acdad77d3b039/9094b1bd0a95ffcede65a52cee03a7077db32bae0f8a4e3d961412822a7b5a70.json) · 结论：diagnosis, recommendation:3
  卡片版本：`9094b1bd0a95ffcede65a52cee03a7077db32bae0f8a4e3d961412822a7b5a70`
- [case-5aa1e2ae875c4bef3df1](../../../store/cases/case-5aa1e2ae875c4bef3df1/3a6a533e25925242656aa04c67a18920a81e463faf24a8c358608b047f24c230.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`3a6a533e25925242656aa04c67a18920a81e463faf24a8c358608b047f24c230`
- [case-fce6d843082e38a26802](../../../store/cases/case-fce6d843082e38a26802/4660d5e6e284d42da3d4405cd3c3bb56edc98450408f8bc4d68b433b70de9a99.json) · 结论：diagnosis, recommendation:1
  卡片版本：`4660d5e6e284d42da3d4405cd3c3bb56edc98450408f8bc4d68b433b70de9a99`
- [case-fdd8979afdce44f7dcec](../../../store/cases/case-fdd8979afdce44f7dcec/e2546b66345101e8c83622fbb5a42699784f15cb09793218e7aa658548c692ad.json) · 结论：diagnosis, recommendation:1
  卡片版本：`e2546b66345101e8c83622fbb5a42699784f15cb09793218e7aa658548c692ad`
