# 源端退后台不停播时，AVPlayer 接入 AVSession 与音频长时任务，并声明后台模式与权限

ID：`lesson-598d3bd04a676dfa11ae` · 版本：5

[本主题](index.md)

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

## 来源（按需复核）

- [case-1dee716aadc97af875f2](../../../store/cases/case-1dee716aadc97af875f2/84e3cc6e7bc949be89afaa00b62e52d7e808108ecb8dca2977c6e584652ce56d.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`84e3cc6e7bc949be89afaa00b62e52d7e808108ecb8dca2977c6e584652ce56d`
- [case-3797fbfe982c361dc53a](../../../store/cases/case-3797fbfe982c361dc53a/a90953402b47973e7aac16fcb0718970a67ea852c66caffbd649b4c18e7cbbe7.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`a90953402b47973e7aac16fcb0718970a67ea852c66caffbd649b4c18e7cbbe7`
- [case-f92987362f52d423541b](../../../store/cases/case-f92987362f52d423541b/72570d84f427c4ca5a149ec03647626386b567d9db140228cba4d96d97b56ef9.json) · 结论：diagnosis, recommendation:1
  卡片版本：`72570d84f427c4ca5a149ec03647626386b567d9db140228cba4d96d97b56ef9`
