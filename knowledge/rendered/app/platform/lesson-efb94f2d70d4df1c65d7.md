# 决策已批准等价实现的平台能力要真实现，只在运行期按实际结果降级；判定“平台没有”前先查本地 SDK 声明，确需替代就显式登记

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 android-36.1 的源码。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 2 步〕notificationManager.requestEnableNotification 拉起通知授权弹窗让用户选择是否允许发通知，要在应用界面加载完成后调用；用户拒绝后不能再用它拉起弹窗，要改用 openNotificationSettingsWithResult 二次申请
- 〔做法第 2 步〕backgroundTaskManager.startBackgroundRunning 需要 ohos.permission.KEEP_BACKGROUND_RUNNING；申请成功后通知栏显示与长时任务关联的消息，用户点它时拉起传入的 wantAgent 指向的 ability，用户删除这条消息时系统自动停止长时任务
- 〔原因 / 做法第 2 步〕安卓 NotificationManager.IMPORTANCE_HIGH（值 4，用作通知渠道的重要度）：文档写到处显示、发声并浮动提示（peek），可用全屏 intent。这是应用创建渠道时设的级别，渠道建好后应用再调用 createNotificationChannel 只能把重要度调低，且只在用户没改过这个渠道任何设置时生效；发声用的是渠道的声音，应用没有用 setSound 另设时是系统默认通知音；全屏 intent 要求渠道重要度不低于 IMPORTANCE_HIGH，targetSdk 29 起还要申请 USE_FULL_SCREEN_INTENT 权限，Android 14 起这项权限不一定被授予（可用 NotificationManager#canUseFullScreenIntent 查，没有时在锁屏上显示为展开的浮动通知），Android 13 起用户正在使用设备时系统只显示浮动通知、不拉起全屏 intent
- 〔原因 / 做法第 2 步〕notificationManager.SlotType.SERVICE_INFORMATION 对应 SlotLevel.LEVEL_HIGH：通知开启，状态栏显示图标，有提示音和横幅
- 〔原因 / 做法第 2 步〕NotificationRequest.notificationSlotType 不写时为 OTHER_TYPES，通知不会落到具名的高重要度槽
- 〔做法第 3 步〕Map Kit 的 map.convertCoordinate 目前只支持从 WGS84 转到 GCJ02
- 〔适用情境 / 原因〕@ohos.wallpaper 从 API 9 起把壁纸管理接口调整为系统 API，壁纸切换只能由系统应用完成；getColors、on('colorChange') 自 API 7 提供、自 API 9 废弃，公开接口里没有替代
- 〔适用情境 / 做法第 4 步〕AVPlayer 的轨道接口（import { media } from '@kit.MediaKit'）：getTrackDescription(): Promise<Array<MediaDescription>>（另有 callback 重载，首段 @since 9）取全部轨道信息，要在 prepared、playing、paused 状态、数据加载回调之后调用；getSelectedTracks(): Promise<Array<number>>（@since 12）返回已选轨道的索引；selectTrack(index: number, mode?: SwitchMode): Promise<void> 和 deselectTrack(index: number): Promise<void>（@since 12）按 MediaDescription 里 MD_KEY_TRACK_INDEX 的值选中、取消轨道，selectTrack 可在 prepared、playing、paused 状态调用；on('trackChange', callback: OnTrackChangeHandler) 和 on('trackInfoUpdate', callback: Callback<Array<MediaDescription>>)（@since 12）分别在播放的轨道变更、轨道信息更新时回调，重复订阅时只保留最后一次的回调
- 〔适用情境 / 做法第 4 步〕selectTrack 的用途两处说法不同：本机 SDK（API 23）的声明注释写「播放多音视频轨资源时选择轨道」，文档 master 写使用场景包括切换多语言音轨、切换不同清晰度的视频轨和选择字幕轨道；它的 mode（SwitchMode，默认 SMOOTH）只在 DASH 网络流的视频轨切换时生效，文档写从 API 26.0.0 起也对 HLS 生效（超出本机 SDK 的 API 23）
- 〔适用情境 / 做法第 4 步〕MediaDescription 的 MD_KEY_TRACK_TYPE（'track_type'）取值是 media.MediaType：MEDIA_TYPE_AUD = 0（音频）、MEDIA_TYPE_VID = 1（视频）、MEDIA_TYPE_SUBTITLE = 2（字幕，@since 12），另有 API 20 起的 MEDIA_TYPE_ATTACHMENT = 3、MEDIA_TYPE_DATA = 4；MD_KEY_LANGUAGE（'language'，@since 12）是轨道语言
- 〔适用情境 / 做法第 4 步〕Media Kit 文档的字幕格式表里，本地点播（fd）只列了 srt、vtt 两种外挂字幕，内置字幕只列了 DASH 网络点播的 webvtt，没有列本地 MKV、MP4 的内嵌字幕
- 〔适用情境 / 做法第 4 步〕addSubtitleFromFd(fd: number, offset?: number, length?: number): Promise<void> 和 addSubtitleFromUrl(url: string): Promise<void>（@since 12）给视频添加外挂字幕，只能在设置 fdSrc 之后添加，外挂字幕指南写只支持在视频播放前设置；on('subtitleUpdate', callback: Callback<SubtitleInfo>)（@since 12）在文档和声明里都写成外挂字幕更新事件，回调给出 SubtitleInfo 的 text、startTime、duration（毫秒），外挂字幕指南由应用在回调里把文字显示到自己的组件上
- 〔适用情境 / 做法第 4 步〕播放本地带内嵌字幕轨的视频时，AVPlayer 报告内嵌字幕轨已选中，视频画面上仍没有字幕：播放器自身不在画面上绘制内嵌字幕
- 〔做法第 4 步〕Native 解封装（AVCodec Kit）读字幕 sample：OH_AVSource_CreateWithFD(fd, offset, size) 建源，OH_AVDemuxer_CreateWithSource 建解封装器，OH_AVDemuxer_SelectTrackByID 选中轨道后用 OH_AVDemuxer_ReadSampleBuffer 逐个读 sample（读之前必须先选中该轨）；CMake 要链接 libnative_media_codecbase.so、libnative_media_avdemuxer.so、libnative_media_avsource.so、libnative_media_core.so；字幕轨的 OH_MD_KEY_TRACK_TYPE 为 MEDIA_TYPE_SUBTITLE（2，API 12 起），OH_MD_KEY_CODEC_MIME 有 OH_AVCODEC_MIMETYPE_SUBTITLE_SRT、OH_AVCODEC_MIMETYPE_SUBTITLE_WEBVTT（API 12 起）
- 〔做法第 4 步〕文档的解封装支持格式表里，mp4 的字幕轨只列 WEBVTT，mkv 没有列字幕轨，另列外挂的 srt、webvtt 字幕文件
- 〔做法第 4 步〕以 API 23 SDK 构建的应用在补验设备上：本地 MKV 里 application/x-subrip（SRT）字幕轨能被 native AVSource/AVDemuxer 解封装出字幕 sample；本地 MP4 里的 tx3g 字幕轨被 SDK 探测为 invalid，取不到字幕 sample
- 〔做法第 4 步〕文档要求资源句柄（fd）交给 AVPlayer 之后，不要用这个 fd 做其他读写，包括把同一个 fd 交给另一个 AVPlayer、AVMetadataExtractor、AVImageGenerator 或 AVTranscoder；同一时间通过同一个 fd 读写会互相竞争，导致播放器取数异常
