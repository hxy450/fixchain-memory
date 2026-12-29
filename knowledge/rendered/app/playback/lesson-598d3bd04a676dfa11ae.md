# 源端退后台不停播时，AVPlayer 接入 AVSession 与音频长时任务，并声明后台模式与权限

## 何时使用

规格提取阶段为 MediaPlayer/ExoPlayer 写 AVPlayer 映射行与生命周期验收时；服务实现阶段接入 AVPlayer，并向配置写者交接 module.json5 声明时

## 适用情境

源端在页面或宿主里内联播放音频（录音附件等），宿主 onPause/onStop 不调用 pause/stop/release，只有显式停止、播完或退出才停，退后台后继续播到结束；目标 AVPlayer 未接 AVSession、未申请长时任务，module.json5 也没有 backgroundModes 与 KEEP_BACKGROUND_RUNNING。 也包括源端靠前台服务通知展示后台播放、自己没有媒体会话，目标为后台播放新建 AVSession 的情形（出声用 AVPlayer 或 AudioRenderer）。

## 例外与边界

- AVPlayer 没有另设 audioRendererInfo 时，纯音频源的 usage 默认是 STREAM_USAGE_MUSIC（含视频的源默认 STREAM_USAGE_MOVIE），都属于媒体类，第 2 步的 AVSession 不能省；只有工程已把 usage 设成媒体类、游戏类以外的类型时，才只需音频播放类长时任务、不必接 AVSession。不要为省掉 AVSession 去改原有的 usage。

## 原因

HarmonyOS 在后台播放媒体类（流类型 STREAM_USAGE_MUSIC、STREAM_USAGE_MOVIE、STREAM_USAGE_AUDIOBOOK）和游戏类音频时，要同时具备 AVSession 与音频播放类长时任务（含 module.json5 的 backgroundModes 与 KEEP_BACKGROUND_RUNNING 权限），缺一项退后台就被系统静音挂起，切回前台才恢复；其他用户可感知的播放只需音频播放类长时任务。映射行不看宿主生命周期就写成“行为等价”，源端跨后台的播放在目标成了缺失功能。

## 做法

1. 写映射行前查宿主 onPause/onStop/onDestroy 与 stop/release 的全部调用方：生命周期里不停播，就在验收中写明“切后台继续播放至结束”，接入方式按后台播放设计。
2. 进入播放时 avSession.createAVSession(context, tag, 'audio') 并 setAVPlaybackState、setAVMetadata、activate（元数据里的 title 是系统播控卡片上用户可见的文字，取源端前台通知或页面上对该音频的名称，取不到回退应用显示名资源；artist 取应用显示名资源；不把 bundleName、会话 tag 或其他内部标识填进可见字段，源端没有媒体卡片也一样），同时 backgroundTaskManager.startBackgroundRunning(context, BackgroundMode.AUDIO_PLAYBACK, wantAgent)；停止、播完、出错与宿主销毁时 stopBackgroundRunning 并销毁会话。用 ContinuousTaskRequest（API 21 起）申请时，播放写 backgroundTaskModes [MODE_AUDIO_PLAYBACK]、录音写 [MODE_AUDIO_RECORDING]，子模式 SUBMODE_NORMAL_NOTIFICATION，与 backgroundModes 的 audioPlayback、audioRecording 对应；API 22 起的合并模式 MODE_AV_PLAYBACK_AND_RECORD 与 avPlaybackAndRecord 在 API 23 模拟器上实测 startBackgroundRunning 返回 9800005，未在目标设备核实前不换用。这样分开申请的播放、录音长时任务按各自返回的 continuousTaskId 用 stopBackgroundRunning(context, continuousTaskId)（API 21 起）单独停止；不带 ID 的 stopBackgroundRunning(context) 会停掉该 UIAbility 下的全部长时任务。
3. 在承载的 UIAbility 写 backgroundModes: ['audioPlayback']，requestPermissions 加 ohos.permission.KEEP_BACKGROUND_RUNNING；本任务不能改 module.json5 时，把这两项连同运行时权限按所用 skill 的配置清单逐项写进移交，由配置写者按同一清单落地。
4. 接入后系统播控中心出现会话卡片是后台播放的平台形态，不作为不接入的理由；确要不同取舍时先在真机比对源端与目标退后台的表现，再作为差异决策登记。

来源支持：3 张卡 · 已知 2 次迁移（部分未记录） · 已知 2 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 2 步〕应用在后台播放媒体类（流类型 STREAM_USAGE_MUSIC、STREAM_USAGE_MOVIE、STREAM_USAGE_AUDIOBOOK）和游戏类（STREAM_USAGE_GAME）音频时，必须接入 AVSession 并申请 AUDIO_PLAYBACK 类型长时任务；其他用户可感知的播放任务要在后台长时间运行时，只需申请 AUDIO_PLAYBACK 类型长时任务，无需接入 AVSession
- 〔原因〕不满足上述接入规范时，应用退至后台播放会被系统静音并挂起，直到切回前台才解除静音并恢复播放
- 〔做法第 2 步〕申请了 AUDIO_PLAYBACK 类型长时任务的应用退至后台时，如果设备上没有有效的音频播放，应用可能被系统挂起
- 〔做法第 2 步〕backgroundTaskManager.startBackgroundRunning 需要 ohos.permission.KEEP_BACKGROUND_RUNNING 权限
- 〔做法第 2 步〕AVSession 的 activate() 激活会话，激活后可设置元数据、播放状态、接收控制命令；文档的接入示例在注册元数据、控制命令之后调用 activate
- 〔做法第 2 步〕session.setAVMetadata(data: avSession.AVMetadata): Promise<void>（API 10 起，另有回调重载）：AVMetadata 的 assetId: string 必填（设为空值时调用失败，错误码 6600101），title?: string、artist?: string 是纯字符串、不接受 Resource，应用资源里的名称要经 context.resourceManager.getStringSync($r('app.string.xxx').id) 取成字符串（接收 Resource 对象的重载 getStringSync(resource) 自 API 20 起废弃）；assetId 不变且没给其他元数据字段时不更新元数据
- 〔做法第 2 步〕文档要求创建 AVSession 后先注册应用支持的控制命令（session.on('play')、on('pause') 等）再 activate；按流程接入、设置了元数据和播放状态并注册了控制指令的应用进入播放状态时，系统通知和锁屏界面展示播放的应用信息；audio 类会话一个事件都没注册时，播控中心的上一首、下一首按钮置灰、点不了
- 〔做法第 2 步〕通知中心的系统媒体卡片把 AVSession 元数据的 title 原样当标题、artist 当副标题显示：title 填的是 bundleName 时，卡片标题就是包名，暂停键照常可用
- 〔适用情境 / 做法第 2 步〕用 AudioRenderer 出声时，创建参数 AudioRendererOptions.rendererInfo.usage: audio.StreamUsage 是必填项，声明里没有缺省值；应用在这里写的 usage 决定这路音频算不算媒体类、游戏类
- 〔做法第 3 步〕使用长时任务的 UIAbility 要在 module.json5 abilities 的 backgroundModes 里声明长时任务类型（字符串数组，可缺省，缺省为空），AUDIO_PLAYBACK 对应的配置项是 audioPlayback；同时要申请 ohos.permission.KEEP_BACKGROUND_RUNNING
- 〔做法第 3 步〕ohos.permission.KEEP_BACKGROUND_RUNNING 的权限级别是 normal，授权方式是系统授权（system_grant）
- 〔做法第 4 步〕从 API 20 开始，申请 AUDIO_PLAYBACK 长时任务但不接入 AVSession 时，后台任务模块在通知栏显示通知；接入 AVSession 后后台任务模块不发通知栏通知，由 AVSession 发送通知；API 19 及之前后台任务模块不在通知栏显示通知
- 〔原因〕只接前台 AVPlayer、未接 AVSession 和长时任务时，设备上应用退后台后播放被系统（AudioBackgroundManager）静音暂停，同一场景下安卓参照机继续播放
- 〔做法第 2 步〕startBackgroundRunning(context: Context, request: ContinuousTaskRequest): Promise<ContinuousTaskNotification>（API 21 起，需要 ohos.permission.KEEP_BACKGROUND_RUNNING）：ContinuousTaskRequest 是 backgroundTaskManager 导出的类，new 出来后赋值；backgroundTaskModes: BackgroundTaskMode[]、backgroundTaskSubmodes: BackgroundTaskSubmode[]、wantAgent: WantAgent 必填，combinedTaskNotification?: boolean 默认不合并通知，continuousTaskId?: number 默认 -1；一个 UIAbility 用这个重载同一时刻最多申请 10 个长时任务；返回的 ContinuousTaskNotification 带 notificationId 和可选的 continuousTaskId；错误码列 201、9800001、9800004、9800005、9800006、9800007
- 〔做法第 2 步〕BackgroundTaskMode（API 21 起）：MODE_AUDIO_PLAYBACK = 2、MODE_AUDIO_RECORDING = 3，合并类型 MODE_AV_PLAYBACK_AND_RECORD = 12 从 API 22 起；BackgroundTaskSubmode：SUBMODE_NORMAL_NOTIFICATION = 2（API 21 起，普通文本通知），合并类型用的 SUBMODE_AUDIO_PLAYBACK_NORMAL_NOTIFICATION = 4、SUBMODE_AVSESSION_AUDIO_PLAYBACK = 5（已接入 AVSession 的播放，不发通知）、SUBMODE_AUDIO_RECORD_NORMAL_NOTIFICATION = 6 从 API 22 起
- 〔做法第 2 步〕主类型和子类型按对照表配对、个数一致：MODE_AUDIO_PLAYBACK、MODE_AUDIO_RECORDING 只配 SUBMODE_NORMAL_NOTIFICATION；MODE_AV_PLAYBACK_AND_RECORD 配 SUBMODE_AUDIO_PLAYBACK_NORMAL_NOTIFICATION、SUBMODE_AVSESSION_AUDIO_PLAYBACK、SUBMODE_AUDIO_RECORD_NORMAL_NOTIFICATION、SUBMODE_SCREEN_RECORD_NORMAL_NOTIFICATION、SUBMODE_VOICE_CHAT_NORMAL_NOTIFICATION；主子类型个数不一致或不匹配时报 9800005
- 〔做法第 2、3 步〕module.json5 abilities 的 backgroundModes 配置项与长时任务类型对应：AUDIO_PLAYBACK 为 audioPlayback，AUDIO_RECORDING 为 audioRecording，MODE_AV_PLAYBACK_AND_RECORD（API 22 起）为 avPlaybackAndRecord；文档写明音视频播放、录制、音视频通话场景下选合并类型或对应的按场景类型都可以（如播放选 AUDIO_PLAYBACK 或 MODE_AV_PLAYBACK_AND_RECORD 任一）
- 〔做法第 2 步〕9800005（Continuous task verification failed，长时任务校验失败）的可能原因（文档）：重复申请或重复取消长时任务；module.json5 的 backgroundModes 没配所申请的类型，或没配在申请所属的 UIAbility 上；主类型或子类型没配、个数不一致、不匹配或未定义；在后台申请播音以外的新长时任务类型；另有合并通知、TASK_KEEPING 与特殊场景类型的 ACL 等条件不满足的情形
- 〔做法第 2 步〕API 23 模拟器上，录音时以合并主类型 MODE_AV_PLAYBACK_AND_RECORD 加子类型 SUBMODE_AUDIO_RECORD_NORMAL_NOTIFICATION（module.json5 的 backgroundModes 配 avPlaybackAndRecord）调用 startBackgroundRunning，被以 9800005 拒绝，hilog 信息为 Continuous Task verification failed. The bgMode is invalid
- 〔做法第 2 步〕backgroundTaskManager.stopBackgroundRunning(context: Context): Promise<void>（起始版本 API 9，另有回调重载）取消当前 UIAbility 下的全部长时任务；stopBackgroundRunning(context: Context, continuousTaskId: number): Promise<void>（API 21 起）只取消指定 ID 的长时任务；取消失败时以 9800001、9800004 至 9800007 等错误码拒绝（不带 ID 的重载另列 401、9800002、9800003，201 只适用于 API 9 至 18），重复取消属于 9800005
- 〔做法第 2 步〕startBackgroundRunning(context: Context, bgMode: BackgroundMode, wantAgent: WantAgent): Promise<void>（起始版本 API 9）一个 UIAbility 同一时刻只能用它申请一个长时任务，BackgroundMode.AUDIO_PLAYBACK = 2、AUDIO_RECORDING = 3；avSession.createAVSession(context: Context, tag: string, type: AVSessionType): Promise<AVSession>（import { avSession } from '@kit.AVSessionKit'，起始版本 API 10），AVSessionType 取 'audio' | 'video' | 'voice_call' | 'video_call' | 'photo'（'photo' 为 API 22 起）
