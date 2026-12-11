# Stage 音频需跨后台或熄屏时，按播放或录音配对长时任务和 Ability 清单

ID：`lesson-8ff2c4bde0f2ba950454` · 版本：2

[本主题](index.md)

## 何时使用

源音频播放或录音需要跨退后台、熄屏或宿主离开继续，目标规格只接 AVPlayer 等媒体引擎、缺真实会话或任务声明，或把已按场景申请的模式仅凭 API 22 枚举替换成合并模式。

## 适用情境

用于普通 Stage 播放或录音业务。先区分源允许的后台延续、暂停保留、明确停止和资源拥有期结束，再为实际活动配任务。

## 例外与边界

- 源退后台明确暂停或停止时，按该生命周期分支处理。系统播控及焦点中断按有效播放状态和源退出范围处理。
- 已有合并模式在目标设备的对应业务和清单配置中实测可申请、可解除，且通知和播控与源契约等效时，可以沿用。

## 原因

媒体引擎、系统会话和后台运行资格各自结算。前台能播的引擎缺后台资格时会在退后台中断。枚举与清单被接受也不能保证系统认可该设备上的具体请求，失败会使所需后台延续不可用。

## 做法

1. 沿源 onPause/onStop 和实际 stop/release 找到能后台继续的活动及结束点。缺任务、清单或只用了未在目标设备验证的合并模式时，独立播放选 audioPlayback，独立录音选 audioRecording。按源把持续到停止或自然结束列入验收，由真实拥有者持有播放会话和任务。
2. 在实际发起任务的 Stage UIAbility 对应 abilities 写入所需 backgroundModes，模块 requestPermissions 写 ohos.permission.KEEP_BACKGROUND_RUNNING。清单由其他写者负责时交接 Ability、权限和实际模式，供控制器使用同一 UIAbility context。
3. 播放需要系统播控或后台延续时，从 API 10 起用 avSession.createAVSession(context, tag, 'audio')，用 setAVMetadata、setAVPlaybackState 和 activate() 接通元数据、状态与真实指令。当前台录音只需后台延续时按其任务接入。会话随实际播控需要创建。
4. 媒体活动开始后，用有效 WantAgent 调用 startBackgroundRunning。Stage API 21 起用 ContinuousTaskRequest，播放选 MODE_AUDIO_PLAYBACK，录音选 MODE_AUDIO_RECORDING，子模式配 SUBMODE_NORMAL_NOTIFICATION。API 12–20 可用匹配清单的单元素字符串数组，更早使用 BackgroundMode.AUDIO_PLAYBACK 或 AUDIO_RECORDING 的单模式重载。申请结果按平台实际能力记录。
5. 播控指令、音频焦点或业务暂停时发布真实的暂停状态并取消任务，恢复再申请。结束、停止、实质错误或拥有者销毁时用同一 context 调用 stopBackgroundRunning，API 21 起独立任务按实际 continuousTaskId 停止。会话跟随媒体拥有期更新和 destroy()，播放器由其拥有者释放。
6. 源由应用级播放器继续时，页面销毁只卸本页订阅。申请异步完成时按对应活动代次确认归属，已结束才返回的任务或会话从相应通道释放。

## 可选检查

- 覆盖播放后转后台、显式停播、自然播完及失败，分别核仍在播和任务已释放的分支，也核前台操作及系统播控可见。

来源支持：2 张卡 · 已知 1 次迁移（部分未记录） · 已知 1 个应用（部分未记录）

## 来源（按需复核）

- [case-1dee716aadc97af875f2](../../store/cases/case-1dee716aadc97af875f2/4cbf9374789dfcc6a399b52446f467b4097a36c7cb3b873e72d9dafb28a6769a.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`4cbf9374789dfcc6a399b52446f467b4097a36c7cb3b873e72d9dafb28a6769a`
- [case-3797fbfe982c361dc53a](../../store/cases/case-3797fbfe982c361dc53a/e9164bc7291ccc7b7c5e85421239185c454d17be9bb6fea17aaadd8e0cdaf93a.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`e9164bc7291ccc7b7c5e85421239185c454d17be9bb6fea17aaadd8e0cdaf93a`
