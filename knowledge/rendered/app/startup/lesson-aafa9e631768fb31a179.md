# 源主页 onCreate 申请授权后紧接 finish() 跳首启引导：目标引导完成后再申请

## 何时使用

规格提取与启动链路设计阶段，把源主 Activity onCreate 里的权限申请与首启引导跳转落成目标启动顺序时

## 适用情境

源主 Activity 在 onCreate 里先发起运行时权限或通知授权申请，随后首启分支 startActivity(引导页) 并 finish()，引导完成后再新建主 Activity；目标只有一个 UIAbility，引导页与主页在同一窗口内切换。

## 原因

按代码行序是先申请、后跳引导，但首启引导期间用户看不到授权框，要到引导完成、新建的主 Activity 重跑 onCreate 时才看到；目标照行序写，授权框会在引导之前弹出，且页面切回主页不会重跑入口初始化。

## 做法

1. 启动契约分两条写：首启不申请、直接进引导页，引导完成进入主页时再申请（对应源端新建主 Activity 的 onCreate 重新执行）；非首启按源端顺序在主页内容加载后申请。不按代码行序写成“先申请、再压引导页”。
2. 页面 replace 回主页不会重跑 onCreate 和 onWindowStageCreate：源端随新建主 Activity 执行的初始化（权限申请等）做成可调用方法，由引导完成分支显式调用；引导可被返回键退出时记下待办，下次回前台补做。

## 可选检查

- 清数据首启：引导各页期间不出现授权框，点完成后按源端顺序出现；再次启动在主页直接申请。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 框架源码 AOSP android-16.0.0_r1（Activity、ActivityThread）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕Android 在 onCreate 里调 finish() 不中断 onCreate；onCreate 返回后直接走 onDestroy，不再走 onStart、onResume
- 〔原因〕Android 真机上：主 Activity 在 onCreate 里发起权限申请后紧接着 startActivity(引导页) 并 finish()，引导各页期间看不到授权框，引导完成新建主 Activity 后授权框才出现
- 〔做法第 1 步〕Android 同一个 Activity 实例同一时刻只能有一组未返回的权限申请：上一组结果没回来又调 requestPermissions 时，后一次只打日志并立刻以空数组回调（视为取消），不弹框
- 〔做法第 1 步〕HarmonyOS 在 onWindowStageCreate 里申请 user_grant 权限要等 loadContent() 执行结束或在其回调里调用，内容加载完成前 requestPermissionsFromUser 会调用失败；签名 abilityAccessCtrl.createAtManager().requestPermissionsFromUser(context: Context, permissionList: Array<Permissions>): Promise<PermissionRequestResult>（从 @kit.AbilityKit 导入，context 为 UIAbilityContext 或 UIExtensionContext）
- 〔做法第 1 步〕用户拒绝过某项权限后，requestPermissionsFromUser 不会再弹框，要引导用户到系统设置授予，或用 requestPermissionOnSetting(context, permissionList)（API 12 起）拉起权限设置弹窗
- 〔做法第 1 步〕notificationManager.requestEnableNotification(context: UIAbilityContext): Promise<void>（从 @kit.NotificationKit 导入）只能在 loadContent 成功之后调用；用户拒绝后该接口不能再拉起弹窗，拒绝时错误码 1600004，二次申请用通知设置类接口（如 openNotificationSettings，API 13 起）
- 〔做法第 2 步〕UIAbility 的 onCreate 只在首次创建实例时触发，从后台回前台走 onNewWant、onForeground；页面 replaceUrl 回主页不会重跑 onCreate 和 onWindowStageCreate
- 〔做法第 2 步〕返回操作：路由页 onBackPress() 返回 true 时页面自己处理、不做路由返回；UIAbility 侧滑返回触发 onBackPressed()，targetSdkVersion 12 及以上默认返回 true，实例移到后台不销毁，再回前台触发 onForeground() 和页面 onPageShow()
