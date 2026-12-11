# 源系统能力被写成无对等、仅替代或待核已批准时，先按 SDK 和运行前置裁决

ID：`lesson-c5c3f305df0e76d4e7b4` · 版本：4

[本主题](index.md)

## 何时使用

规格、回执或计划打算因目标无对等而写死小窗状态、保留无效开关、改静态通知、强制拉起界面或用墙钟替代开机时钟，手边只有推断、能力汇总或声明的截断签名。 源用桌面固定或系统入口注册，目标规格只搜本地参考就判缺失，决策台账又把候选替代自动批准时也适用。

## 适用情境

用于决定系统能力是否可交付以及最小降级范围，按目标最低 API、设备系统能力和授权拆到具体用户动作。

## 例外与边界

- 已有项目 SDK 条款和可用条件、且现有实现保留相同效果时沿用。确有缺口或接口仅在部分设备可执行时，按获批范围交付对应分支。

## 原因

API 声明是否存在、设备运行时能否进入、接口能保留哪些效果是三项判定。笼统地降级会在具备能力的设备上仍关闭画中画、丢掉可用通知动作或用可校正的时钟计算倒计时。

## 做法

1. 把禁用小窗、禁用后台刷新、启动 Ability 作为按钮唯一动作、墙钟锚点等候选结果，各自对应源调用和用户可见效果。出现无对等结论时在目标 ets 声明、Kit 导出及官方行为条款落实具体模块、首段 @since、设备能力和权限，把检索动作及实际返回的依据登记到决策。 能力没查到时写明待查的具体动作、已查范围和拟验证的前置，把声明不存在、设备条件不满足、当前写法不合法分别记录。
2. 源有画中画设置、自动进入和模式回调时，API 11 起有 PiPWindow，SystemCapability.Window.SessionManager 支持且 isPiPEnabled() 可用时才开放设置的运行效果。按源条件配置 PiPController.setAutoStartEnabled 或 startPiP，以 stateChange 的 STARTED、STOPPED 等实际状态驱动画面。使用自定义小窗内容时自 API 12 起可给 XComponent 方案配 customUIController，模板按业务类型选择，适用视频播放模板时用 VIDEO_PLAY。
3. 源后台动作只需在进程仍可执行时静默处理时，核 wantAgent.OperationType.SEND_COMMON_EVENT 与 commonEventManager 应用订阅的条件。后台可用窗口分别按短时任务和真正符合资格的长时任务裁决，进程不能继续派发时再按授权及场景选系统代理提醒或获准的降级。标准通知进度模板仅在 isSupportTemplate('downloadTemplate') 返回支持且样式适用时使用，另有实况窗进度的项目沿其承载。
4. 源用 elapsedRealtime 跨休眠计时且最低 API 至少 10 时，用 systemDateTime.getUptime(TimeType.STARTUP) 取毫秒锚点。仅统计非深睡活跃时间时用 ACTIVE。后台执行的缺口仍可用持久记录和时间差在回前台恢复可计算的进度。
5. 回执里存疑或缺少实际查询的约束保留为待查。批准前逐项对上对应依据与触发条件，无人值守也让需确认的条目保持 proposed。实现遇无依据的恒值或无效设置时把具体 SDK 证据和受影响行为交回裁决，依据可用分支安排真实接线。 未批准替代之前，已知可行分支继续按源交付，当前未能确认的入口标待核并保留在验收，具体替代继续待批。

来源支持：11 张卡 · 已知 2 次迁移（部分未记录） · 已知 2 个应用（部分未记录）

## 来源（按需复核）

- [case-29db923e9cadbe8ce53c](../../../store/cases/case-29db923e9cadbe8ce53c/aa92466b00c3c3bc5eadb4e83e006fcff79e7f08502b0bb49fa74f7777666761.json) · 结论：diagnosis, recommendation:3
  卡片版本：`aa92466b00c3c3bc5eadb4e83e006fcff79e7f08502b0bb49fa74f7777666761`
- [case-6984b2614fabe391f2e7](../../../store/cases/case-6984b2614fabe391f2e7/4e13e5e45b38251a019a68c084e9d1f1d2301fcf064ee28b4c8386bbcbbeb2b3.json) · 结论：diagnosis, recommendation:1
  卡片版本：`4e13e5e45b38251a019a68c084e9d1f1d2301fcf064ee28b4c8386bbcbbeb2b3`
- [case-76fcde297f6a5406e58f](../../../store/cases/case-76fcde297f6a5406e58f/4fe7565a766323ef4f1d2f178dcd030e8db4d702b78336c519b17cf80d48da0d.json) · 结论：diagnosis, recommendation:5
  卡片版本：`4fe7565a766323ef4f1d2f178dcd030e8db4d702b78336c519b17cf80d48da0d`
- [case-775c2298a494ebceb71c](../../../store/cases/case-775c2298a494ebceb71c/d711688bb4178570fd5e418ae31c04b00870fc4ee4045447542f4db47b2c685f.json) · 结论：diagnosis, recommendation:1
  卡片版本：`d711688bb4178570fd5e418ae31c04b00870fc4ee4045447542f4db47b2c685f`
- [case-7f8dcb2d9341693d1225](../../../store/cases/case-7f8dcb2d9341693d1225/9bc002a9ae47b1515ae4f83a7641866747bdf2d6e5d4dae238785c21ea360875.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`9bc002a9ae47b1515ae4f83a7641866747bdf2d6e5d4dae238785c21ea360875`
- [case-8b307e33adf3d2817a04](../../../store/cases/case-8b307e33adf3d2817a04/2585469b6f2560d0a8b4e6ced070f91257eea43766cb634ab5779774aabdcc80.json) · 结论：diagnosis, recommendation:2, recommendation:5
  卡片版本：`2585469b6f2560d0a8b4e6ced070f91257eea43766cb634ab5779774aabdcc80`
- [case-a78ca40d4f9b42be76bb](../../../store/cases/case-a78ca40d4f9b42be76bb/7d12da37377f7c970931508bbb172dfde97532993727638bbbfba2a8f413f627.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`7d12da37377f7c970931508bbb172dfde97532993727638bbbfba2a8f413f627`
- [case-cbf23fa7a4ed42d37671](../../../store/cases/case-cbf23fa7a4ed42d37671/013c03becf2fdb81fe5d3bb32c60d6635f41ed3de130131a61605958b50d27f5.json) · 结论：diagnosis, recommendation:1
  卡片版本：`013c03becf2fdb81fe5d3bb32c60d6635f41ed3de130131a61605958b50d27f5`
- [case-cfa31a0f8f73caf9c2ab](../../../store/cases/case-cfa31a0f8f73caf9c2ab/55a32e80e90566ff6308fdfe101d216ac8b4845166cf0494f41c7926649575d5.json) · 结论：diagnosis, recommendation:1
  卡片版本：`55a32e80e90566ff6308fdfe101d216ac8b4845166cf0494f41c7926649575d5`
- [case-ea77ad96a8fa0f09fbc8](../../../store/cases/case-ea77ad96a8fa0f09fbc8/6cd1f556630841a2ecd89461200b4ea6d26d01cbaca3eb1b97acaec296947081.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:5
  卡片版本：`6cd1f556630841a2ecd89461200b4ea6d26d01cbaca3eb1b97acaec296947081`
- [case-f4fef12b5d994df457b2](../../../store/cases/case-f4fef12b5d994df457b2/1df73908a2600045d97b85fa5e386b5b50972e141d1cd5505d5df882f5ebbad2.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`1df73908a2600045d97b85fa5e386b5b50972e141d1cd5505d5df882f5ebbad2`
