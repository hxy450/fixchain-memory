# 源端通知走闹钟渠道、承诺静音仍出声时，静音或振动下由应用按 STREAM_USAGE_ALARM 播提示音

## 何时使用

实现通知发布层，把源端 USAGE_ALARM 渠道、isAlarm、“用闹钟”开关映射到鸿蒙时

## 适用情境

源端按偏好把到点通知切到闹钟渠道，界面开关说明承诺媒体和通知静音时仍出声；NotificationRequest 没有可指定闹钟音频流的字段，应用自己可用 AudioRenderer 出声。

## 例外与边界

- 源端该渠道本身不带声音

## 原因

系统通知提示音跟随铃声设置，静音或振动时完全无声；发布封装收下 isAlarm 却不读取时，调用方照常传参以为生效。

## 做法

1. 应用进程自己发布成功后，若铃声模式非正常或铃声音量为 0，用 AudioRenderer 按 StreamUsage.STREAM_USAGE_ALARM 播提示音；响铃模式不重复播，开关关闭时静音下保持无声。应用在后台或熄屏时这样播放，须持有 AUDIO_PLAYBACK 长时任务，没申请时系统会把后台播放静音；申请前要声明 ohos.permission.KEEP_BACKGROUND_RUNNING 权限并在 module.json5 的 UIAbility backgroundModes 里写 audioPlayback，闹钟类声音不必接 AVSession，这时从 API 20 起通知栏会出现一条长时任务通知（用户删掉它长时任务即停），API 19 及以前不显示。
2. 进程结束后只靠代理提醒弹出的部分单独核对并登记；封装收下却不起作用的选项要么实现，要么在代码处和接口说明里写明无效。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 AOSP frameworks/base android-16.0.0_r1（服务端源码）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 原因〕安卓 16（更早版本未核）的通知服务在勿扰等其他拦截都不生效时，对重要度不低于默认、带声音、发出时不在通话中（通话中改播通话内提示音）的通知，按渠道 AudioAttributes 对应音频流的音量是否为 0 决定播不播声音（独占音频焦点另会压掉提示音：开关 focusExclusiveWithRecording 关闭时任何独占焦点都不播，打开时只在持独占焦点的应用同时在录音时不播）；铃声模式静音、振动默认静掉的流是 RING、NOTIFICATION、SYSTEM、SYSTEM_ENFORCED，不含 ALARM，所以没有另设设备级「闹钟随铃声模式静音」时，USAGE_ALARM 渠道的通知在静音、振动下按闹钟音量出声，闹钟音量为 0 时无声；勿扰模式按它自己的策略处理。
- 〔适用情境〕鸿蒙 NotificationRequest 没有音频流或用途字段；sound?: string（API 12 起）只指定自定义铃声文件（resources/rawfile 里的文件名，或 uri:: 开头的沙箱文件），不指定时用系统铃声。
- 〔原因〕鸿蒙静音模式 RINGER_MODE_SILENT 铃声音量为零，振动模式铃声音量为零并开启振动；免打扰模式下铃音、通知类型的音频流会被静音播放，这一项与铃声模式是两个开关。
- 〔做法第 1 步〕鸿蒙通知有没有铃声、振动由渠道类型决定：SOCIAL_COMMUNICATION、SERVICE_INFORMATION、CUSTOMER_SERVICE 支持；CONTENT_INFORMATION、UNKNOWN_TYPE、OTHER_TYPES 不支持，发到这些渠道时响铃模式下也没有系统提示音。
- 〔做法第 1 步〕读铃声模式（import { audio } from '@kit.AudioKit'）：audio.getAudioManager().getVolumeManager().getVolumeGroupManagerSync(audio.DEFAULT_VOLUME_GROUP_ID).getRingerModeSync()（API 10 起），返回 audio.AudioRingMode：RINGER_MODE_SILENT=0、RINGER_MODE_VIBRATE=1、RINGER_MODE_NORMAL=2。
- 〔做法第 1 步〕读铃声音量：audio.getAudioManager().getVolumeManager().getVolumeByStream(audio.StreamUsage.STREAM_USAGE_NOTIFICATION): number（API 20 起）；NOTIFICATION 与 RINGTONE 同属铃声音量 AudioVolumeType.RINGTONE；API 20 以下用 AudioVolumeGroupManager.getVolumeSync(audio.AudioVolumeType.RINGTONE)（API 10 起有，API 20 起废弃）。
- 〔做法第 1 步〕audio.StreamUsage.STREAM_USAGE_ALARM（值 4，API 10 起）归闹钟音量 AudioVolumeType.ALARM，与铃声、媒体音量各自调节，闹钟音量调到 0 时听不到；默认从扬声器出声，先连着蓝牙耳机时扬声器和耳机同时响；PC/2in1 上闹钟并入播放音量。
- 〔做法第 1 步〕AudioRenderer 声明：audio.createAudioRenderer(options: audio.AudioRendererOptions): Promise<audio.AudioRenderer>，options 为 { streamInfo: { samplingRate: audio.AudioSamplingRate.SAMPLE_RATE_48000, channels: audio.AudioChannel.CHANNEL_1, sampleFormat: audio.AudioSampleFormat.SAMPLE_FORMAT_S16LE, encodingType: audio.AudioEncodingType.ENCODING_TYPE_RAW }, rendererInfo: { usage: audio.StreamUsage.STREAM_USAGE_ALARM, rendererFlags: 0 } }；用 on('writeData', (buffer: ArrayBuffer) => audio.AudioDataCallbackResult.VALID) 喂 PCM 数据（回调返回值枚举 API 12 起），start()、stop()、release() 返回 Promise<void>。
- 〔做法第 1 步〕播放 STREAM_USAGE_ALARM 流会影响其他声音：正在播的视频收到暂停、闹铃结束后收到恢复；用 AudioSession 统一持有焦点的办法对 ALARM 流无效。
- 〔做法第 1 步〕应用退到后台后不申请长时任务就播放，会被系统静音并挂起，回前台才恢复。申请 AUDIO_PLAYBACK 长时任务（不要求接 AVSession）需要：Stage 模型的 UIAbility、ohos.permission.KEEP_BACKGROUND_RUNNING、module.json5 里该 ability 的 backgroundModes 含 audioPlayback，调用 backgroundTaskManager.startBackgroundRunning(context, backgroundTaskManager.BackgroundMode.AUDIO_PLAYBACK, wantAgent): Promise<void>（@kit.BackgroundTasksKit，API 9 起）；API 20 起不接 AVSession 时通知栏会出现长时任务通知。
- 〔做法第 1 步〕音频长时任务的运行限制：后台申请播音类型不受限（后台申请其他新类型会校验失败）；申请了却没有在播放时退后台会被挂起；停长时任务时须同时暂停或停止音频流，否则应用被系统强制终止。
- 〔做法第 1 步〕查免打扰是否开启：intelligentScene.isDoNotDisturbEnabled(): Promise<boolean>（import { intelligentScene } from '@kit.BasicServicesKit'，API 23 起，需 normal 级权限 ohos.permission.GET_DONOTDISTURB_STATE）。
- 〔做法第 2 步〕应用退至后台一段时间后进程会被挂起，挂起后定时器、公共事件等软件资源不可用；代理提醒是应用退后台或进程终止后由系统代为提醒，类型有倒计时、日历、闹钟三种。
- 〔做法第 2 步〕代理提醒的 ringChannel（API 20 起）只管自定义提示音：ringDuration 大于 0 且设了 customRingUri（resources/rawfile 里的音频，API 11 起）时按该通道响铃，默认 RING_CHANNEL_ALARM=0，另有 RING_CHANNEL_MEDIA=1、RING_CHANNEL_NOTIFICATION=2（API 23 起）；大于 0 而没设 customRingUri 时用代理提醒自带提示音；ringDuration=0 时跟随系统通知铃声；不设时为 1 秒，上限 1800 秒。文档没写静音模式下各通道是否出声。
- 〔做法第 2 步〕发代理提醒需要 ohos.permission.PUBLISH_AGENT_REMINDER（system_grant）并已取得通知授权；单个普通应用的提醒个数上限在 API 25 及以下为 30，API 26 起为 64（超出本机 SDK 的 API 23）。
