# 源端宿主以 rememberSaveable 初值决定首个活动请求时，规格把“新建 UI 初值”与“重建恢复”分写成两条验收：基线帧不可见不等于初值为关闭

## 何时使用

规格提取阶段，把源端权限请求、引导或更新弹层宿主的初始状态、首次触发和覆盖层初值写进功能规格与验收项时；实现以源端宿主命名的组件时

## 适用情境

源端根宿主用 rememberSaveable(初值表达式) 保存当前活动请求，初值依赖运行时条件（如通知未授权则为通知请求），注释同时说明重建时恢复旧选择；目标把宿主拆成状态服务加常驻覆盖层组件，页面规格只依据基线帧看到覆盖层不可见。

## 原因

rememberSaveable 的初值在新建组合时求值、在重建时被保存值取代；只记“重建恢复”就丢了新 UI 冷启即触发的那一支。基线帧只反映采集时的授权状态，写成“默认不可见”会让实现者把初值设为空，冷启时不再发起请求，也没有别的入口补上。

## 做法

1. 规格按“新建 UI”和“重建恢复”两条分支写宿主契约：初值表达式与触发条件写成独立验收（如“通知未授权时冷启即进入通知权限解释层”），恢复分支另写。
2. 写“默认不可见/初始关闭”前先查宿主源码的初值与条件，按条件写覆盖层初值，不以基线帧代替。
3. 实现以源端文件命名的宿主组件、派工规格又没锚定该文件时，写前读该源码或核对规格是否覆盖它的首帧副作用（aboutToAppear 里发起的请求）；缺口登记，不只实现外部请求入口。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 平台资源 android-36.1（核对时另看 android-36、android-37.0）；源码 android-36.1；依赖库未用（本机没有 Compose，rememberSaveable 未核）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕安卓 Activity 没在清单 android:configChanges 里声明的那类配置变化发生时，系统重启（销毁并重建）这个 Activity；声明了的那类变化不重启，Activity 继续运行并收到 onConfigurationChanged 回调。例外有三处：mcc、mnc 两类自 Android O 起即使没声明也不重建 Activity，写进 recreateOnConfigChanges 的才重建；touchscreen、keyboard、keyboardHidden、navigation、colorMode 五类按 android-37.0 平台资源的注释自 Android 17 起同样默认不重建、写进 recreateOnConfigChanges 的才重建（android-36.1 的 recreateOnConfigChanges 只收 mcc、mnc，这五类没声明时照常重建）；targetSdk 低于 13（HONEYCOMB_MR2）的应用，screenSize、smallestScreenSize 两类变化按已声明处理、不重启
- 〔做法第 3 步〕ArkUI 自定义组件的 aboutToAppear 在创建组件的新实例之后、执行它的 build() 之前调用，每创建一个新实例调用一次；在 aboutToAppear 里改的状态变量在随后执行的 build() 里生效
- 〔适用情境 / 做法第 1 步〕鸿蒙查询本应用的通知是否已授权：notificationManager.isNotificationEnabledSync(): boolean（首段 @since 12）或 notificationManager.isNotificationEnabled(): Promise<boolean>（首段 @since 11），从 '@kit.NotificationKit' 导入 notificationManager；结果 true 为已授权、false 为未授权，出错时抛 1600001（内部错误）、1600002（序列化错误）、1600003（连不上服务）等错误码
- 〔做法第 1 步〕鸿蒙请求通知授权用 notificationManager.requestEnableNotification(context: UIAbilityContext): Promise<void>（首段 @since 10，仅 Stage 模型）：只能在应用界面加载完成（loadContent 成功）之后调用；第一次调用弹出授权弹窗让用户选择，用户拒绝之后无法通过这个接口重新拉起弹窗，弹窗已在显示时抛 1600013；二次申请可用 openNotificationSettings(context: UIAbilityContext)（首段 @since 13）拉起半模态的通知设置页，能返回设置结果的 openNotificationSettingsWithResult 起始版本为 26.0.0，超出本机 SDK 的 API 23
- 〔做法第 1、3 步〕覆盖层用 bindSheet 承载时，半模态严格绑定宿主节点：宿主节点还没挂载上树就把 isShow 置为 true，半模态不生效；要页面一出现就弹出，须在宿主节点挂载之后（如它的 onAppear 回调里）把 isShow 置为 true，SheetMode.EMBEDDED 时还要对应的页面节点已挂载
