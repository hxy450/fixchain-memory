# 决策已批准等价实现的平台能力要真实现，只在运行期按实际结果降级；判定“平台没有”前先查本地 SDK 声明，确需替代就显式登记

ID：`lesson-efb94f2d70d4df1c65d7` · 版本：7

[本主题](index.md)

## 何时使用

实现平台服务（后台任务、进度通知、通知授权、画中画回退、动态取色、地图承载等）或解决指向平台切片的前向占位时

## 适用情境

源端依赖系统后台 Worker、带动作的进度通知、通知权限、画中画、Material You 动态取色，或用第三方地图 SDK 的 MapView 显示当前位置与轨迹；决策账本已为这些能力批准“等价平台抽象”“可验证的平台承载”或“应用内回退”方案，而不是延期。也包括规格把地图、POI 与导航列为核心功能并要求经能力适配层隔离，台账只批准了认证、广告、微信等少数能力的不可用降级，厂商 SDK 的 Key 尚未提供，计划汇总行却写“地图执行已批准不可用 UX”。 也包括播放内核与字幕服务：规格已把音轨、内嵌字幕轨映射到 AVPlayer 的轨道接口，实现者凭文档措辞或派工条件句写成“平台不支持”。

## 例外与边界

- 决策账本对该能力明确批准的是延期或仅前台实现
- 第 2 步的长时任务只在后台业务属于平台列出的类型（数据传输、音视频播放、录制、定位导航、蓝牙、音视频通话等）并且确实在执行时成立；源端后台工作不属于这些类型（如单纯的后台计时）时，startBackgroundRunning 不是等价实现，申请了也会因业务不符被挂起或终止。这时前台照源端真实现、挂起后交代理提醒等系统通道接续，不算桩，也不要硬套长时任务。类型表里另有两类要 ACL 权限：计算任务（PC/2in1 不用申请；手机、平板从 API 21 起要申请 ohos.permission.KEEP_BACKGROUND_RUNNING_SYSTEM，更早不开放）和 API 22 起的特殊场景类型（仅 Phone、Tablet、PC/2in1，场景是后台导出媒体文件、用三方投播组件后台投播、后台室内运动；API 23 及之前要 ohos.permission.KEEP_BACKGROUND_RUNNING_SYSTEM，API 24 起要 ohos.permission.KEEP_BACKGROUND_RUNNING_SPECIAL_SCENARIO）；源端后台业务属于这两类、且应用能拿到对应 ACL 时才按第 2 步申请。交给代理提醒时要声明 ohos.permission.PUBLISH_AGENT_REMINDER，并先取得用户的通知授权；代理提醒只支持倒计时、日历、闹钟三类，到点由系统代应用发通知，应用退后台或进程终止后照常提醒，点提醒通知只能跳回本应用

## 原因

把“禁止伪造进度”读成可以不实现，会写出恒 false、两支相同的桩，报告仍标已接线；把“一时没找到 API”当成结论，会私自降级。来源中接手的编排者把后台计时服务写成恒定“仅前台”、持久化恒 false、授权强制 false，违背已批准的等价实现决策；修复轮一个 worker 认定没有壁纸取色接口，把动态主题降成颜色模式切换，下一轮在本地 SDK 查到 @ohos.wallpaper 的 getColors 与 on('colorChange')；另一个 worker 用通用通知槽替代具名高重要度渠道，没有声明这项替代。另一应用里决策要求地图用“平台能力的可验证承载”，实现者读过源端地图视图、定位 marker 与缩放逻辑，仍把定位成功态写成白底加定位标记图片，并把巡检项标为已解决；规格未点名地图组件、计划没有地图接入任务，占位一直保留到用户发现页面空白。

## 做法

1. 实现前读决策账本该条目选定的方案；“禁止伪造”只约束失败时如实上报，不等于可以不实现。
2. 服务层写出能力检测、权限请求（如 notificationManager.requestEnableNotification）、长时任务（backgroundTaskManager.startBackgroundRunning，并在 module.json5 声明 ohos.permission.KEEP_BACKGROUND_RUNNING 与对应 backgroundModes）、通知动作（WantAgent），失败时返回可观察的原因。
3. 源端地图视图落成真实地图组件（平台 Map Kit 或已决策的三方地图 SDK）并绑定定位坐标；key、client_id 等配置缺失而无法接入时显示“地图服务未配置”一类真实状态并登记缺口，不以静态图片冒充地图态或把巡检项标为已解决。规格或计划阶段把这类替代写成具体任务：目标组件与依赖、配置注入方式、坐标系换算和未配置态验收。
4. 判定平台无对等能力前，在本地 SDK 的 ets/api/*.d.ts 里查（含标记 deprecated 的接口）；确需替代时把“源端能力 → 目标实现”写成显式映射，并登记到迁移报告或决策账本，不在实现里默默降级。 派工给出“若平台只支持某种形态就降级”这类条件时，先按 d.ts 与真实样本核实条件成立再降级；文档只写了某一接口（如外挂字幕），不等于其他形态不可得。
5. 自检：对本次实现的函数 grep 恒定返回和“? X : X”，再与账本里 approved 的实现类决策逐条对照。
6. Key 等配置缺失只让运行期返回不可用：注册真实适配器并在缺 Key 时回退，不把不可用适配器作为默认且唯一的实现；规格与汇总行矛盾时把缺口写入决策缺口或登记三方 SDK 占位，回执写明“未接入”，不报告该功能完成。

来源支持：10 张卡 · 5 次迁移 · 5 个应用

## 来源（按需复核）

- [case-435c6a7ea6814b1173c2](../../../store/cases/case-435c6a7ea6814b1173c2/b3a911bdba5c9e23b3458b69edc2836566c37e59a73ce247ba8605ff74ae5dde.json) · 结论：diagnosis, recommendation:3
  卡片版本：`b3a911bdba5c9e23b3458b69edc2836566c37e59a73ce247ba8605ff74ae5dde`
- [case-470d704a6ec794b4c3c9](../../../store/cases/case-470d704a6ec794b4c3c9/66d11a562303ebb5d4cd826556c4fe2ef18bcfa8cc99de307b4050d2258f4efb.json) · 结论：recommendation:3
  卡片版本：`66d11a562303ebb5d4cd826556c4fe2ef18bcfa8cc99de307b4050d2258f4efb`
- [case-70509f62bb75e5994871](../../../store/cases/case-70509f62bb75e5994871/4c34cb80a543a3035c7341426207e885000cb0c8333f5e824ba2e36e690bec8c.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`4c34cb80a543a3035c7341426207e885000cb0c8333f5e824ba2e36e690bec8c`
- [case-a06a11412ee1f9360680](../../../store/cases/case-a06a11412ee1f9360680/253412a3a6439dd14931b1e345297ea9eb984a070eb925279ccade70e8e1dc7a.json) · 结论：diagnosis, recommendation:1
  卡片版本：`253412a3a6439dd14931b1e345297ea9eb984a070eb925279ccade70e8e1dc7a`
- [case-ac823e7436e1b08612ba](../../../store/cases/case-ac823e7436e1b08612ba/74b99eccad0128fe68e01d0a8e7f20747fc7e5150a71c3c3d6d8529e643ae608.json) · 结论：diagnosis, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`74b99eccad0128fe68e01d0a8e7f20747fc7e5150a71c3c3d6d8529e643ae608`
- [case-d24a32433de0efe7a6a0](../../../store/cases/case-d24a32433de0efe7a6a0/7e3f00901ce271ab6aa97931aba49adb0050e2244d314c0e337c42a05c097f44.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`7e3f00901ce271ab6aa97931aba49adb0050e2244d314c0e337c42a05c097f44`
- [case-e92bb15630afd5b03216](../../../store/cases/case-e92bb15630afd5b03216/0e74284eeed39077b8aa3100f94cc1e6b0de0a5117702697647d218a7a4c33ca.json) · 结论：recommendation:1
  卡片版本：`0e74284eeed39077b8aa3100f94cc1e6b0de0a5117702697647d218a7a4c33ca`
- [case-f93a2f80bafd58105489](../../../store/cases/case-f93a2f80bafd58105489/93162d0c835a165feb5dee8f0e2b813df2281c8eef2b074281059942d41f5ce1.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`93162d0c835a165feb5dee8f0e2b813df2281c8eef2b074281059942d41f5ce1`
- [case-fa0174cd489361d7586d](../../../store/cases/case-fa0174cd489361d7586d/7c269c4a4e79a656beaf83060a6b4f1b7384212c68a6980bba334dce468e173d.json) · 结论：recommendation:1
  卡片版本：`7c269c4a4e79a656beaf83060a6b4f1b7384212c68a6980bba334dce468e173d`
- [case-fce6d843082e38a26802](../../../store/cases/case-fce6d843082e38a26802/4660d5e6e284d42da3d4405cd3c3bb56edc98450408f8bc4d68b433b70de9a99.json) · 结论：diagnosis, recommendation:2
  卡片版本：`4660d5e6e284d42da3d4405cd3c3bb56edc98450408f8bc4d68b433b70de9a99`
