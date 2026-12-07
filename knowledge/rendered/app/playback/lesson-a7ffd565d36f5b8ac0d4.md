# AVPlayer 进入 completed 时由播放门面调用单集完成处理（标记已播、出队、按完成前是否在播决定续播），不只映射成界面状态

## 何时使用

播放功能实现阶段，把平台播放器的状态回调接到播放门面的完成、出队与续播处理时

## 适用情境

源端由播放器结束事件（如 ExoPlayer STATE_ENDED 经本地播放器回调到播放管理器的 onCompletion）驱动标记已播、移出队列并自动播放下一项；目标的 AVPlayer 封装把 'completed' 并入状态快照回调，门面另有完成处理方法。

## 原因

完成处理只有快进越界等手动入口调用时，自然播完只让界面显示停止：单集不标记已播、不出队，下一集不自动播放。完成后再读播放态已不是播放中，用它判断续播也会出错。

## 做法

1. 把源端播放管理器对播放器事件的每个分支对到目标引擎回调：状态快照进入 completed 且属于当前加载的单集时，调用门面的完成处理，不只更新界面状态；AVPlayer 的 loop 为 true 时播到结尾跳回开头重播、触发 endOfStream，不进入 completed，要靠 completed 触发完成处理时 loop 保持默认 false。
2. 完成处理先记下完成前是否在播，再标记已播、出队，由该值决定下一项是否自动播放；切换回调不用完成后的状态重新判断。

## 可选检查

- 规格里“源:X → 标:Y”的完成类条目，检索 Y 的调用方，确认有自然结束这条生产路径触发。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 androidx.media3:media3-common 1.0.0 与 1.11.1、media3-exoplayer 1.0.0 与 1.11.1（Google Maven 源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 原因〕media3 Player（media3-common 1.0.0 与 1.11.1）：STATE_ENDED = 4 表示播放器已播完媒体；isPlaying() 在播放状态不是 STATE_READY、没有 playWhenReady 或播放被抑制时为 false，所以处在 STATE_ENDED 时为 false。ExoPlayer（media3-exoplayer 1.0.0 与 1.11.1）在渲染结束、且正在播的 period 是时间线最后一个（窗口不是动态的，按当前 repeatMode 没有下一个 period）时转为 STATE_ENDED；REPEAT_MODE_ONE 的下一个窗口是当前窗口、REPEAT_MODE_ALL 在最后一个窗口后回到第一个，这两种模式下自然播放不会转为 STATE_ENDED；原先不是 STATE_IDLE 时，seek 解析不到有效位置、播放列表或时间线变化后找不到能接着播的位置（包括播放列表被清空）也会转为 STATE_ENDED；播放列表为空时调用 prepare() 直接进入 STATE_ENDED。
- 〔做法第 1 步〕AVPlayer.on(type: 'stateChange', callback: OnAVPlayerStateChangeHandle): void（import { media } from '@kit.MediaKit'；首段 @since 9）；type OnAVPlayerStateChangeHandle = (state: AVPlayerState, reason: StateChangeReason) => void（@since 12）；type AVPlayerState = 'idle' | 'initialized' | 'prepared' | 'playing' | 'paused' | 'completed' | 'stopped' | 'released' | 'error'；StateChangeReason.USER = 1（用户或客户端调用接口引起）、StateChangeReason.BACKGROUND = 2（后台系统行为引起，如没有播控中心权限的应用退到后台被系统强制暂停或停止）。用户操作和系统都会触发这个事件；同一实例多次注册时最后一次注册生效；文档要求在 idle 状态、调用设置资源接口之前注册，之后才注册可能收不到设置资源过程中上报的 stateChange；state 属性在任何状态都可以查询。
- 〔原因 / 做法第 1 步〕AVPlayer 的 'completed'（播放至结尾状态）：媒体资源播放至结尾、且 loop 不是 true（没设或为 false）时进入，并经 stateChange 上报；进入后 state 属性读到 'completed'，不是 'playing'；此时调用 play() 进入 playing 并从头重播当前资源，调用 stop() 进入 stopped；completed 状态下还可以 seek，也可以 reset() 回到 idle（清除已设的媒体资源，url、fdSrc、dataSrc 和 loop 被重置，其他用户设置的属性保留）。
- 〔做法第 1 步〕AVPlayer.loop: boolean 默认 false，是动态属性；loop 为 true 时播放至结尾跳回开头重播并触发 endOfStream 事件，不上报 completed；没设或为 false 时播放至结尾由 stateChange 上报 completed；直播不支持设置。可设置的状态两处说法不同：文档 master 写只允许在 prepared、playing、paused 状态设置，鸿蒙 SDK（API 23）声明注释写 prepared、playing、paused、completed。on(type: 'endOfStream', callback: Callback<void>): void（首段 @since 9）的声明与文档都写播放至结尾时上报；文档 loop 属性说明把 endOfStream 写在 loop 为 true 这一支，loop 为 false 时是否也上报 endOfStream 没有写明。
- 〔原因 / 做法第 2 步〕AVPlayer.play(): Promise<void>（另有 callback 重载；import { media } from '@kit.MediaKit'；首段 @since 9）只能在 prepared、paused、completed 状态调用，在别的状态调用返回错误码 5400102（当前状态不支持此操作）；pause(): Promise<void> 只能在 playing 状态调用；seek(timeMs: number, mode?: SeekMode): void 只能在 prepared、playing、paused、completed 状态调用。idle 状态设置 url 或 fdSrc 后进入 initialized，再调 prepare() 进入 prepared 才能 play()；stopped 状态可以 prepare() 重新准备；release() 之后进入 released，不能再转换状态，要重新 createAVPlayer()。
