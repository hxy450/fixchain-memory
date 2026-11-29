# 源端退后台不停播时，AVPlayer 接入 AVSession 与音频长时任务，并声明后台模式与权限

ID：`lesson-598d3bd04a676dfa11ae` · 版本：4

[本主题](index.md)

## 何时使用

规格提取阶段为 MediaPlayer/ExoPlayer 写 AVPlayer 映射行与生命周期验收时；服务实现阶段接入 AVPlayer，并向配置写者交接 module.json5 声明时

## 适用情境

源端在页面或宿主里内联播放音频（录音附件等），宿主 onPause/onStop 不调用 pause/stop/release，只有显式停止、播完或退出才停，退后台后继续播到结束；目标 AVPlayer 未接 AVSession、未申请长时任务，module.json5 也没有 backgroundModes 与 KEEP_BACKGROUND_RUNNING。

## 例外与边界

- AVPlayer 没有另设 audioRendererInfo 时，纯音频源的 usage 默认是 STREAM_USAGE_MUSIC（含视频的源默认 STREAM_USAGE_MOVIE），都属于媒体类，第 2 步的 AVSession 不能省；只有工程已把 usage 设成媒体类、游戏类以外的类型时，才只需音频播放类长时任务、不必接 AVSession。不要为省掉 AVSession 去改原有的 usage。

## 原因

HarmonyOS 在后台播放媒体类（流类型 STREAM_USAGE_MUSIC、STREAM_USAGE_MOVIE、STREAM_USAGE_AUDIOBOOK）和游戏类音频时，要同时具备 AVSession 与音频播放类长时任务（含 module.json5 的 backgroundModes 与 KEEP_BACKGROUND_RUNNING 权限），缺一项退后台就被系统静音挂起，切回前台才恢复；其他用户可感知的播放只需音频播放类长时任务。映射行不看宿主生命周期就写成“行为等价”，源端跨后台的播放在目标成了缺失功能。

## 做法

1. 写映射行前查宿主 onPause/onStop/onDestroy 与 stop/release 的全部调用方：生命周期里不停播，就在验收中写明“切后台继续播放至结束”，接入方式按后台播放设计。
2. 进入播放时 avSession.createAVSession(context, tag, 'audio') 并 setAVPlaybackState、activate，同时 backgroundTaskManager.startBackgroundRunning(context, BackgroundMode.AUDIO_PLAYBACK, wantAgent)；停止、播完、出错与宿主销毁时 stopBackgroundRunning 并销毁会话。用 ContinuousTaskRequest（API 21 起）申请时，播放写 backgroundTaskModes [MODE_AUDIO_PLAYBACK]、录音写 [MODE_AUDIO_RECORDING]，子模式 SUBMODE_NORMAL_NOTIFICATION，与 backgroundModes 的 audioPlayback、audioRecording 对应；API 22 起的合并模式 MODE_AV_PLAYBACK_AND_RECORD 与 avPlaybackAndRecord 在 API 23 模拟器上实测 startBackgroundRunning 返回 9800005，未在目标设备核实前不换用。这样分开申请的播放、录音长时任务按各自返回的 continuousTaskId 用 stopBackgroundRunning(context, continuousTaskId)（API 21 起）单独停止；不带 ID 的 stopBackgroundRunning(context) 会停掉该 UIAbility 下的全部长时任务。
3. 在承载的 UIAbility 写 backgroundModes: ['audioPlayback']，requestPermissions 加 ohos.permission.KEEP_BACKGROUND_RUNNING；本任务不能改 module.json5 时，把这两项连同运行时权限按所用 skill 的配置清单逐项写进移交，由配置写者按同一清单落地。
4. 接入后系统播控中心出现会话卡片是后台播放的平台形态，不作为不接入的理由；确要不同取舍时先在真机比对源端与目标退后台的表现，再作为差异决策登记。

来源支持：2 张卡 · 已知 1 次迁移（部分未记录） · 已知 1 个应用（部分未记录）

## 来源（按需复核）

- [case-1dee716aadc97af875f2](../../../store/cases/case-1dee716aadc97af875f2/4cbf9374789dfcc6a399b52446f467b4097a36c7cb3b873e72d9dafb28a6769a.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`4cbf9374789dfcc6a399b52446f467b4097a36c7cb3b873e72d9dafb28a6769a`
- [case-3797fbfe982c361dc53a](../../../store/cases/case-3797fbfe982c361dc53a/e9164bc7291ccc7b7c5e85421239185c454d17be9bb6fea17aaadd8e0cdaf93a.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`e9164bc7291ccc7b7c5e85421239185c454d17be9bb6fea17aaadd8e0cdaf93a`
