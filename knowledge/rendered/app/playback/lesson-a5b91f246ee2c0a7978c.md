# 源端 onPlayerError 释放播放器或弹错误提示时，目标把服务错误态投影到播放页：显示错误与控制栏，清掉上一条媒体的画面与派生状态

## 何时使用

播放功能实现与跨文件接线阶段，把播放服务的错误回调接到页面状态、控制层和错误提示时

## 适用情境

源端在 onPlayerError 中按错误类型释放播放器（回到无媒体、可重新打开），或弹出带详情的错误提示（控制栏不可见时暂存，可见后补展示）；目标用 AVPlayer 加 XComponent，错误经服务事件发布到 ViewModel，再由页面同步函数把快照字段投影到控制层与提示服务。

## 原因

错误只写进 ViewModel、页面同步函数不镜像它时，界面没有任何反应；XComponent 上还留着上一条媒体的最后一帧，时长、播放态等派生状态也停在旧值，用户看到旧视频卡住且无提示。控制层的错误展示参数和 showError 一类被动入口没有调用方时，编译与结构检查都会放行。

## 做法

1. 页面同步函数与播放快照一起镜像错误态：出错时显示控制栏与错误文字（源端有详情的保留详情入口），并遮住或清掉视频层。
2. 换源和出错时重置上一条媒体的派生状态（播放态、时长、进度、媒体会话）；源端在错误时释放播放器的，目标至少让界面回到无媒体、可重新打开的状态。
3. 给控制层绑定错误展示属性或被动错误入口（showError、暂存与补展示）后，检索它们在真实路径上的调用方；没有调用方就把 ViewModel 的错误事件接上。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 androidx.media3 media3-common、media3-exoplayer、media3-datasource 1.0.0 与 1.11.1（源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕androidx.media3（1.0.0 与 1.11.1 相同）Player.Listener.onPlayerError(PlaybackException error)：注释写回调之后播放状态立即转为 STATE_IDLE，播放器实例仍可继续使用，不再需要时也必须调用 release()。ExoPlayer 的实现里错误和 STATE_IDLE 在同一次状态更新里生效：回调 onPlayerError 时 getPlaybackState() 已是 STATE_IDLE、getPlayerError() 已返回这个错误，同一轮回调里先是 onPlayerErrorChanged、onPlayerError，状态有变化时接着是 onPlaybackStateChanged(STATE_IDLE)；标为可恢复（isRecoverable）的渲染器错误先在内部重试一次，重试仍出错才回调。ExoPlayer 交给这个回调的是 ExoPlaybackException（ExoPlayer.getPlayerError() 也保证返回这个类型）。
- 〔适用情境〕androidx.media3（1.0.0 与 1.11.1 相同）ExoPlaybackException.type 取 TYPE_SOURCE（0，从 MediaSource 加载数据时出错）、TYPE_RENDERER（1，渲染器出错）、TYPE_UNEXPECTED（2，意外的 RuntimeException）、TYPE_REMOTE（3，远端组件出错）；注释写明以后可能新增类型，要能处理未知值。ExoPlayer 内部把数据源读取和容器解析抛出的 IOException（含 HTTP 响应码错误等 DataSourceException、容器解析失败的 ParserException、DRM 会话错误）按 TYPE_SOURCE 报，未捕获的 RuntimeException 按 TYPE_UNEXPECTED 报，渲染器（如解码器）抛出的按 TYPE_RENDERER 报；1.11.1 里字幕、元数据渲染器的流读取错误例外，只禁用该轨、继续播放、不回调错误（1.0.0 没有这一例外，中间版本未核）。
- 〔原因 / 做法第 1 步〕AVPlayer.on(type: 'error', callback: ErrorCallback): void（首段 @since 9）回调给的是 BusinessError，带错误码 code 和 message；回调里没有像 ExoPlaybackException.type 那样区分加载源与渲染器的类型字段，只能按错误码区分。
- 〔原因 / 做法第 1 步〕AVPlayer 错误码（枚举 media.AVErrorCode）：网络、服务器等数据流异常在 API 9–13 报 5400103（AVERR_IO）；API 14 起细化为 5411001–5411011，如 5411007（AVERR_IO_RESOURCE_NOT_FOUND，资源不存在）；API 23 起另有 5411012（不允许明文 HTTP）。不支持的格式报 5400106（AVERR_UNSUPPORT_FORMAT）。
- 〔做法第 2 步〕AVPlayer 的 on('error') 只用于提示。播放引擎发生不可逆错误时，AVPlayer 同时切到 'error' 状态，这时不可播控，要调 reset() 重置或 release() 销毁重建；reset() 之后仍是 error 状态的，文档建议直接 release()。收到 on('error') 而状态没有变成 'error' 的（调用不符合状态机被拦截，或码流短暂异常但不影响连续播放），文档写不需要容错处理。
- 〔做法第 2 步〕AVPlayer.reset() 可在 initialized、prepared、playing、paused、completed、stopped、error 状态调用，把播放器恢复到 idle：url、fdSrc、dataSrc 和 loop 被重置，其他由应用设过的属性保留，之后可重新设源。release() 之后进入 released 状态，不能再做任何状态转换，要再播放只能重新 media.createAVPlayer()。
- 〔原因 / 做法第 2 步〕AVPlayer.duration、AVPlayer.currentTime（毫秒）只在 prepared、playing、paused、completed 状态有效，其他状态返回 -1，直播场景默认返回 -1。durationUpdate 默认只在进入 prepared 时上报一次（个别码流会多次刷新，直播不报）；新源没进入 prepared 就出错时，不会有 durationUpdate 为它上报。timeUpdate 默认每 100ms 上报一次，seek 引起的变化立即上报，直播不报。
- 〔原因〕在同一个 XComponent 上换播新源、新源打开失败时（AVPlayer 报 5411007 资源不存在，或 5400106 不支持的格式），设备上 XComponent 仍显示上一条媒体的最后一帧，平台不会自动清掉这一帧。
- 〔做法第 1 步〕hitTestBehavior(value: HitTestMode)（CommonMethod，首段 @since 9）：组件不设时为 HitTestMode.Default，自身及子节点响应触摸测试、阻塞兄弟节点的触摸测试；HitTestMode.None 自身不响应触摸测试，不阻塞子节点、兄弟节点和祖先节点；HitTestMode.Transparent 自身和子节点都响应，不阻塞兄弟节点和祖先节点。
- 〔做法第 1 步〕Stack 中多个节点的触摸区域重叠、且最上层节点的子组件被命中时，默认只对最上层节点做触摸测试；最上层节点设 hitTestBehavior(HitTestMode.Transparent) 时，下层节点才参与触摸测试。
- 〔做法第 2 步〕媒体会话播放态：AVSession.setAVPlaybackState(state: AVPlaybackState): Promise<void>（首段 @since 10），AVPlaybackState.state 取 avSession.PlaybackState（import { avSession } from '@kit.AVSessionKit'）：PLAYBACK_STATE_INITIAL = 0、PLAYBACK_STATE_PLAY = 2、PLAYBACK_STATE_PAUSE = 3、PLAYBACK_STATE_STOP = 6（服务端清除播放位置等信息）、PLAYBACK_STATE_ERROR = 9（首段 @since 10）、PLAYBACK_STATE_IDLE = 10（首段 @since 11）。
