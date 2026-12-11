# 源预加载 SoundPool 或复用 MediaPlayer 播短提示音时，按样本触发和实例语义选择播放器

ID：`lesson-dead76049327daadb59c` · 版本：2

[本主题](index.md)

## 何时使用

源用 SoundPool 构造器或 Builder，先 load 再在点击或音效事件中 play，目标映射写成每次 createAVPlayer、prepare 或临时播放器池。源复用 MediaPlayer.create(context, rawId) 后 start，未请求焦点或回零，而目标改为默认会话或播放中 seek(0) 时也适用。

## 适用情境

用于短提示音选型和端口实现。区分预解码样本的发声与已有播放器的连续状态，保留音频用途、混播、重复触发和实际流数。

## 例外与边界

- 源显式申请焦点、压低别的音频、混用不同音流或每次从头播放时，按真实音频契约走对应支路。混播会话由共享所有者管理时沿用它的生命周期。
- 目标低于 API 10、设备缺 SoundPool 能力、源需要超过 32 条并发流或需要完整播放超过解码后 1MB 的素材时，按有效能力选可在事件前准备的承载并明确差异。源使用不同的左右音量或超出目标枚举的倍速时，按有效能力明确差异。

## 原因

SoundPool 把短样本加载移到事件之前，事件中重新创建和准备 AVPlayer 会让反馈落后。MediaPlayer 在 Started 下重复 start 保持当前位置，回零会让原本连续的声音重头响。

## 做法

1. 先按源调用判定。SoundPool 先 load 再按事件 play 时，从 API 10 起选 @kit.MediaKit 的 media.createSoundPool，保持源池的独立拥有期和落在 1–32 内的 maxStreams；源是复用 MediaPlayer 实例且有效契约是无焦点混播、重复 start 不回零时走第 4、5 步的播放状态与会话分支。
2. 在池初始化时注册 on('loadComplete')，预加载每个样本。HAP rawfile 用 getRawFd 或 getRawFdSync 取 fd、offset、length 原样传给 load(fd, offset, length)，按返回的 soundID 与就绪事件汇合，只有该 ID 就绪后才由事件调用 play。源音乐流的无焦点混播用 STREAM_USAGE_MUSIC，需低时延通路时用 rendererFlags: 1；媒体用途另有约定时用其有效用途。
3. 对已就绪样本按每次事件调用 play，单次、本速、满量且无相对优先级差时用默认参数；源另设循环、等声道音量或优先级时按源传入，倍速 1×、2×、0.5× 分别用 AudioRendererRate 的 0、1、2；需要单流控制时保留 streamID，源结束独立池时释放该池。源确有同一样本的重叠声音时，预加载得到不同 soundID 的副本，给各同时播放项不同 ID，并核实真机同时出声；API 18 起可按 playFinishedWithStreamId 回收占用的槽。
4. 把源混播、流用途和正在播放时的动作写到实际提示音端口。Stage API 12 起使用 @kit.AudioKit 的 AudioSessionManager 激活 CONCURRENCY_MIX_WITH_OTHERS，然后开始播放。源为音乐媒体用途而目标需要显式指定时，在 AVPlayer 到达 initialized 且首次 prepare() 前设置 audioRendererInfo 的 STREAM_USAGE_MUSIC，纯音频已命中该缺省值时沿用。
5. 播放调用先按 AVPlayer 状态裁决。已在 playing 或同次启动尚未结束时保持原播放位置，实现开始与重复触发共用同一个启动守卫。源停完可再次播放时，从新的可播状态开始。只在自己持有且最后一个使用者结束时释放混音会话。

## 可选检查

- 真机分别量同一触发到实际发声的延迟，并验证连续触发时应响的次数、同样本与异样本重叠和与背景媒体的混播。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-6734103a0f798cbf6699](../../../store/cases/case-6734103a0f798cbf6699/bde268ebe7dbbe6e8f8e6dafc53b7811c47d729c8579d1eda716a60e9db26712.json) · 结论：diagnosis, recommendation:1, recommendation:4, recommendation:5
  卡片版本：`bde268ebe7dbbe6e8f8e6dafc53b7811c47d729c8579d1eda716a60e9db26712`
- [case-e332c2cc4929f36c08c7](../../../store/cases/case-e332c2cc4929f36c08c7/99990fa89f7be35793b896d170fd65a4dbe46e7c285f99e1fd707e9d8d36f301.json) · 结论：diagnosis, recommendation:6
  卡片版本：`99990fa89f7be35793b896d170fd65a4dbe46e7c285f99e1fd707e9d8d36f301`
