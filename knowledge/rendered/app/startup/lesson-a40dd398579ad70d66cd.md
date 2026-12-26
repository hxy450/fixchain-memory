# 源入口首启打开全屏引导页并 finish 自己时，目标按首启标记选根页，权限推迟到引导后，不在首页上 pushUrl 叠引导

## 何时使用

规格提取与实现阶段，决定首启引导页怎样呈现、首启时系统权限何时申请时

## 适用情境

源入口 Activity 在 onCreate 里按首启标记 startActivity 打开全屏引导页并 finish 自己，同一 onCreate 还申请通知、联系人等运行时权限；目标是单 UIAbility，用 loadContent 装根页、router 切页。

## 例外与边界

- 源端引导页压在仍存活的主界面之上（没有 finish）时，按源端的栈关系叠放

## 原因

源端主界面已 finish，首启用户看到的是引导页。目标先装首页、在装载回调里 pushUrl，不能认定引导页会在上层（模拟器实测：引导页已创建，首启看到的仍是首页）；权限请求留在启动链上又在首屏直接弹框。

## 做法

1. 装载前读首启标记选根页：首启 loadContent 引导页，引导完成后换成首页；不写成先 loadContent 首页、再在回调里 pushUrl 引导页。
2. 首启路径不在根页装载回调里申请会弹系统框的权限：挂到引导完成处；中途按返回离开引导的路径另接申请点（如下次回到前台）。
3. 源端把权限请求写在打开引导页之前时，不按语句顺序定目标时点：规格写清首启先看到哪一屏、授权框何时出现。

## 可选检查

- 清数据冷启动：第一屏是引导首页且没有授权框

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 安卓官方参考文档。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕Activity.requestPermissions（API 23 起）的结果异步经 onRequestPermissionsResult 回来；应用还没有所请求的危险权限时系统向用户出授权界面，这可能是另起的一个 Activity，发起方会经历 pause 和 resume
- 〔做法第 1 步〕WindowStage.loadContent 的文档建议在 UIAbility 启动过程中调用，重复调用会先销毁旧页面内容再加载新内容；其回调里当前 UI 执行上下文可能不明确，不建议在回调里做 UI 相关操作
- 〔做法第 1 步〕页面路由要在页面渲染完成之后调用，onInit、onReady 阶段页面还在渲染，禁止调用路由方法
- 〔做法第 1 步〕UIContext.getRouter() 得到的 Router.replaceUrl(options: router.RouterOptions): Promise<void> 用目标页替换当前页，当前页弹出并销毁；pushUrl 是在页面栈顶再压一页
- 〔做法第 1 步〕HarmonyOS 6.1.0 模拟器：在根页 loadContent 回调里 router.pushUrl 第二个页面时，日志显示该页已建出，屏幕上看到的仍是根页
- 〔做法第 2 步〕在 onWindowStageCreate 里申请权限，要等 loadContent/setUIContent 执行完（或在它的回调里）再调 requestPermissionsFromUser，内容加载完成前调用会失败；也可以在页面 UI 里按业务时机申请
- 〔做法第 2 步〕abilityAccessCtrl.createAtManager().requestPermissionsFromUser(context: Context, permissionList: Array<Permissions>): Promise<PermissionRequestResult>（从 @kit.AbilityKit 导入；context 须是 UIAbilityContext 或 UIExtensionContext；页面里用 this.getUIContext().getHostContext() 取）；用户拒绝后该接口不能再次弹窗
- 〔做法第 2 步〕通知授权不走 requestPermissionsFromUser：用 notificationManager.requestEnableNotification(context: UIAbilityContext): Promise<void>（从 @kit.NotificationKit 导入，带 context 的重载起始 API 10），首次调用弹窗；用户拒绝过授权后该接口不能再次弹窗，拒绝时错误码 1600004
- 〔做法第 2 步〕ohos.permission.READ_CONTACTS、WRITE_CONTACTS 是受限开放权限（system_basic、user_grant）：normal 等级应用要经 ACL 跨级申请
- 〔做法第 2 步〕UIAbility.onBackPressed(): boolean 在 UIAbility 侧滑返回时触发：返回 true 移到后台不销毁，false 销毁；应用没有覆写时默认值随 targetSdkVersion，12 及以上为 true（移到后台），低于 12 为 false（销毁）
