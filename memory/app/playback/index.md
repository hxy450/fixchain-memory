# app/playback

音视频播放：AVPlayer 封装的异步装载并发与停止复位、错误通道与 Promise 拒绝，本地媒体经 fd 设源（应用包 rawfile 用 fdSrc，沙箱文件用只读 fd），封装类释放方法按重载与宿主销毁分开，控制门面同步路径的回退来源，跨实现组合切换步骤时的入口守卫，视频页 surface 绑定与画面比例；短提示音的音频并发（混播/焦点）与播放中重入；源端 SoundPool 短音效改用 media.SoundPool；退后台继续播放所需的 AVSession 与音频长时任务；需要缓冲态、缓冲位或共享播放器时 AVPlayer + XComponent 与 Video 组件的取舍；源端轨道选择（音轨、内嵌字幕轨）的枚举与切换，媒体会话的播放/暂停命令，错误态到播放页的投影，方向锁定与画中画比例所需的解码视频尺寸，显示模式（适应、裁切）到 videoScaleType

[上一级](../index.md)

## 本级经验

- [AVPlayer 本地媒体只经 fd 设源：沙箱文件只读打开后设 'fd://' + fd，rawfile 用 getRawFd(Sync) 的 {fd, offset, length} 设 fdSrc，不传 file:// 也不拼 fd://N?offset=；SoundPool 短音效改用 media.SoundPool](lesson-1267d6cabb117824c67a.lesson.md)
  - 时机：规格提取阶段为音视频资源加载写平台 API 契约时；播放服务实现阶段为 AVPlayer 绑定应用包内 rawfile 资源时；为源端短音效（解码后 1MB 以内）选择目标播放 API 时；播放服务实现阶段为 AVPlayer 绑定沙箱里下载或导入的媒体文件时
  - 情境：源端用 SoundPool.load(context, R.raw.x) 或 MediaPlayer.create(context, R.raw.x) 播放 res/raw 资源，资源迁到 resources/rawfile：MediaPlayer 与较长音频目标用 AVPlayer，SoundPool 预加载的短音效目标用 media.SoundPool；resourceManager.getRawFd/getRawFdSync 返回整个 HAP 的 fd 加该资源在 HAP 内的 offset/length；AVPlayer 有 url 与 fdSrc（AVFileDescriptor）两种设源方式。 SoundPool.load 有 uri 与 (fd, offset, length) 两种重载。改用 media.SoundPool 的前提是源端那条音效解码后在 1MB 以内（44.1kHz、16bit 立体声约 5.6 秒）；源端拿 SoundPool 放更长的音频（如循环背景音）时，超出部分会被截掉，这一条走 AVPlayer，不按第 1 步改成 SoundPool。 也包括源端用 MediaPlayer/ExoPlayer 按应用私有目录里的文件名或 file URI 播放下载、导入的媒体（如卡片音频），目标改用 AVPlayer 播放沙箱文件。
- [AVPlayer 进入 completed 时由播放门面调用单集完成处理（标记已播、出队、按完成前是否在播决定续播），不只映射成界面状态](lesson-a7ffd565d36f5b8ac0d4.lesson.md)
  - 时机：播放功能实现阶段，把平台播放器的状态回调接到播放门面的完成、出队与续播处理时
  - 情境：源端由播放器结束事件（如 ExoPlayer STATE_ENDED 经本地播放器回调到播放管理器的 onCompletion）驱动标记已播、移出队列并自动播放下一项；目标的 AVPlayer 封装把 'completed' 并入状态快照回调，门面另有完成处理方法。
- [AVPlayer 错误只经一条通道上报，Promise 调用接 catch 并按状态表调用](lesson-d0736ecd82af68edb87a.lesson.md)
  - 时机：播放服务实现阶段，映射 ExoPlayer 的单次 onPlayerError，并调用 AVPlayer 的 prepare/play/pause/stop/reset 时
  - 情境：AVPlayer 同时有 on('error') 与 stateChange('error') 两条错误通道，控制方法返回 Promise；参考模板可能同时处理两条通道、prepare() 也不接 catch。
  - 例外：“stateChange('error') 只做状态处理”指不在这里再发一次错误事件，不是删掉它：状态切到 error 时用 reset()（仍为 error 再 release()）退出播放的处理要保留；on('error') 触发而状态没有切到 error 时，只做提示、不必停止播控。
- [MediaPlayer 短提示音迁 AVPlayer 时保留源端隐式语义：未申请音频焦点就与其他音频混播，复用同一实例时 start() 在播放中调用不重启；源端为 SoundPool 时不适用](lesson-5475edc47af05c1c6a5b.lesson.md)
  - 时机：规格提取与服务实现阶段，把 MediaPlayer.create(...).start() 一类短提示音映射到 AVPlayer 并写映射行、实现播放封装时
  - 情境：源端用 MediaPlayer.create(context, R.raw.x) 加 start() 播放计时提示音等短音效，没有调用 requestAudioFocus；同一实例可能在上一次未播完时再次 start()。目标用 AVPlayer 播 rawfile，规格映射行只写“AVPlayer + rawfile，play() 重置重播”。 不包括源端 SoundPool（先 load 预解码、事件时 play、maxStreams 多路叠播）。
  - 例外：源端申请了音频焦点（requestAudioFocus/AudioFocusRequest），此时按其焦点类型映射目标的焦点与打断策略；第 3 步“播放中再次触发直接忽略”只适用于源端复用同一个 MediaPlayer 实例再调 start()：源端每次触发都 MediaPlayer.create(...) 新建实例时，连续触发是几个实例各自从头播、彼此重叠，不是忽略，目标照这种重入语义映射，不改成忽略；源端用 android.media.SoundPool（new SoundPool(...) 或 SoundPool.Builder，load 与 play 分开调用）播放短音效：目标用 media.createSoundPool，按 lesson-1267d6cabb117824c67a 的 SoundPool 分支处理，不用“每次播放新建 AVPlayer 实例”模拟叠播
- [异步 AVPlayer 装载使用代数令牌与实例归属，停止服务时显式复位](lesson-511385674c16eb68c88c.lesson.md)
  - 时机：播放服务实现阶段，把源端在调用线程同步完成的停止、重建、设源、prepare 改写为含 await 的 AVPlayer 封装，并迁移前台服务停止生命周期时；目标播放封装为常驻单例、不随每次启动服务新建时
  - 情境：源播放器在单线程上串行装载，服务停止时 shutdown 置 STOPPED、下次启动重建；目标为常驻单例、方法返回 Promise。
  - 例外：第 2 步只针对常驻单例：目标每次启动服务都新建播放封装和实例、停止时整个丢弃的，复位已由重建完成，不必另写；第 1 步的代数令牌只在装载路径里有 await、可能被下一次装载插入时才需要。
- [把一套实现的切换步骤接到另一套实现的入口时，不提前改写入口守卫读取的状态](lesson-6b2879705254045a49c5.lesson.md)
  - 时机：实现阶段，组合来自不同源实现的换集或切换步骤（例如先改当前项，再调用带“同一项即忽略”守卫的入口）时
  - 情境：入口函数以“当前项是否相同且正在播放”决定是否忽略请求；另一套源实现的切换步骤直接改写当前项。
- [控制门面的同步访问路径也要具备源端懒加载 getter 的回退来源](lesson-cd4a69e85ec59eabf5b9.lesson.md)
  - 时机：播放功能实现阶段，把源端控制器懒加载的当前媒体 getter 翻译为 seekTo、getPosition、getDuration 等同步路径时
  - 情境：源 getter 在服务未运行时从偏好中保存的当前媒体 id 读库；目标服务实例只在起播后持有当前媒体，门面把 getter 做成异步方法、同步路径只读服务实例。
- [方向锁定、画中画比例等源端取播放器 Format 的输入用 AVPlayer 解码后的视频宽高，不用 XComponent 或容器尺寸](lesson-5de1e93b92a35bcb31ea.lesson.md)
  - 时机：播放页接线与播放服务实现阶段，为按视频方向锁屏、画中画宽高比等提供视频尺寸输入时
  - 情境：源端用 player.getVideoFormat() 的宽高与旋转角，经 isPortrait、getRational 一类工具决定方向锁定和画中画比例；目标的播放服务封装 AVPlayer、尚未暴露视频尺寸，页面手里现成的只有 XComponent 或全屏容器的 onAreaChange 尺寸。
- [源端 MediaSession 绑定播放器时，AVSession 注册 play/pause 等控制命令并接到播放服务，不只发布元数据和播放态](lesson-44311e5668127c2ea2ef.lesson.md)
  - 时机：规格提取与播放服务实现阶段，把安卓绑定播放器的媒体会话映射为 AVSession、确定会话服务接口时
  - 情境：安卓用 media3 的 MediaSession.Builder(context, player) 把播放器直接交给系统媒体控制（媒体键、耳机或蓝牙按键、系统播控），系统下发的播放与暂停由会话转给播放器；目标用 AVSession 承载会话，播放状态与 play/pause 由单一播放服务持有，会话服务接口只定了激活、发布元数据、发布播放态与释放。 也包括目标把 AVPlayer 封装成底层引擎、另有业务层播放门面，会话服务先于门面生成、由启动接线决定把哪个对象交给它的情形。
- [源端 onPlayerError 释放播放器或弹错误提示时，目标把服务错误态投影到播放页：显示错误与控制栏，清掉上一条媒体的画面与派生状态](lesson-a5b91f246ee2c0a7978c.lesson.md)
  - 时机：播放功能实现与跨文件接线阶段，把播放服务的错误回调接到页面状态、控制层和错误提示时
  - 情境：源端在 onPlayerError 中按错误类型释放播放器（回到无媒体、可重新打开），或弹出带详情的错误提示（控制栏不可见时暂存，可见后补展示）；目标用 AVPlayer 加 XComponent，错误经服务事件发布到 ViewModel，再由页面同步函数把快照字段投影到控制层与提示服务。
- [源端依赖缓冲态、缓冲位或多卡共享播放器时用 AVPlayer + XComponent，不选 ArkUI Video 组件](lesson-cf077549fd5c1fa1a49a.lesson.md)
  - 时机：规格提取与界面、功能实现阶段，为视频查看器与列表内嵌视频选定播放器路线，并映射缓冲状态、缓冲位置、共享播放器与前后台暂停时
  - 情境：源端用 ExoPlayer/media3：Player.Listener 区分 BUFFERING/READY、轮询 bufferedPosition、Lifecycle ON_PAUSE/ON_RESUME 暂停恢复，列表内多张卡共享一个播放器；目标决策基线写 AVPlayer，但页面规格或先生成的页面把 Video 组件列为可选或先例。
  - 例外：AVPlayer 的 on('bufferingUpdate') 只在网络播放场景上报；源端播放的是本地文件或本地 fd 时，第 2 步的缓冲态、缓冲位映射拿不到数据，不能单凭它选路线，按共享实例、前后台暂停恢复等其余能力判断；源端这些能力都没用到时，原有的 Video 组件实现不必改。
- [源端同一 release() 用在不同作用域时，目标封装拆成两个方法：重载前只释放实例并作废令牌，宿主销毁时才清空宿主 context 与事件](lesson-1a3150939a5e45c02b0e.lesson.md)
  - 时机：服务层实现阶段，把源端播放器等资源的释放调用（重载开头丢弃旧实例、宿主销毁时全清）映射到目标封装类的释放方法时
  - 情境：源端在 loadMusic 一类重载方法开头用 player.release(); player = null 只丢弃旧实例，宿主引用只在整体 release() 中置空；目标把播放器实例、宿主 context、代数令牌封装进一个通道类，由同一类提供释放方法。
- [源端在后台线程逐采样生成流式声音时，目标不在 AudioRenderer 的 writeData 回调里现算](lesson-1eee00f1683cdb3f39e0.lesson.md)
  - 时机：平台封装与功能实现阶段，把安卓流式发声（AudioStream、AudioTrack 写线程）映射到 AudioRenderer 的 writeData 时
  - 情境：源端声音由流对象逐采样生成（next 为 suspend 或在写线程、协程里运行），播放器可能在读不到源码的三方库里；目标用 writeData 拉取数据，噪声、多振荡器合成每个采样要做多次随机数或三角函数运算。
  - 例外：回调里只拷贝已解码的数据或查固定波表
- [源端退后台不停播时，AVPlayer 接入 AVSession 与音频长时任务，并声明后台模式与权限](lesson-598d3bd04a676dfa11ae.lesson.md)
  - 时机：规格提取阶段为 MediaPlayer/ExoPlayer 写 AVPlayer 映射行与生命周期验收时；服务实现阶段接入 AVPlayer，并向配置写者交接 module.json5 声明时
  - 情境：源端在页面或宿主里内联播放音频（录音附件等），宿主 onPause/onStop 不调用 pause/stop/release，只有显式停止、播完或退出才停，退后台后继续播到结束；目标 AVPlayer 未接 AVSession、未申请长时任务，module.json5 也没有 backgroundModes 与 KEEP_BACKGROUND_RUNNING。 也包括源端靠前台服务通知展示后台播放、自己没有媒体会话，目标为后台播放新建 AVSession 的情形（出声用 AVPlayer 或 AudioRenderer）。
  - 例外：AVPlayer 没有另设 audioRendererInfo 时，纯音频源的 usage 默认是 STREAM_USAGE_MUSIC（含视频的源默认 STREAM_USAGE_MOVIE），都属于媒体类，第 2 步的 AVSession 不能省；只有工程已把 usage 设成媒体类、游戏类以外的类型时，才只需音频播放类长时任务、不必接 AVSession。不要为省掉 AVSession 去改原有的 usage。
- [源端音轨、内嵌字幕轨可选时，AVPlayer 用 getTrackDescription 枚举、selectTrack 切换，内嵌字幕 cue 送入应用字幕层](lesson-ee214ffe525b13431841.lesson.md)
  - 时机：功能实现阶段，播放内核与字幕服务落地轨道枚举、手动选轨、首选音轨语言和内嵌文本轨显示时；接线收尾阶段发现服务缺这些方法、要决定补实现还是降级时
  - 情境：源端用 ExoPlayer DefaultTrackSelector（setPreferredAudioLanguages、TrackSelectionOverride）选择音轨与文本轨，持久化所选轨道与首选音轨语言，内嵌字幕（MKV SRT、MP4 tx3g 等）由 SubtitleView 显示；目标用 AVPlayer 播放，字幕由应用内文本覆盖层按播放位置显示，SDK 文档里外挂字幕接口（addSubtitleFromFd/Url、subtitleUpdate）写得最明确。
- [视频页按源 Activity 绑定 surface，源端等比适配时 XComponent 按视频宽高比内接，切换显示模式用 videoScaleType](lesson-6b4950ca1655ae7bcb8f.lesson.md)
  - 时机：规格提取与功能实现阶段，移植视频播放页的 surface 绑定时机、画面尺寸与显示模式（适应与裁切切换、按偏好恢复）时
  - 情境：源新版播放视图在控制器就绪后即挂接播放器、默认等比适配，旧版页另有“surface 就绪且 PLAYING”双守卫；目标用 XComponent(SURFACE) 加共享 AVPlayer 引擎。 也包括源端用裁切按钮在 RESIZE_MODE_FIT 与 RESIZE_MODE_ZOOM 间切换并持久化模式，规格把它映射成 XComponent 或外层容器的 objectFit。
  - 例外：源端 PlayerView 设了 resize_mode（fill、zoom、fixed_width、fixed_height）或源页本来就铺满拉伸时，按源端那一种映射，不一律改成内接；裁切铺满（zoom）对应 AVPlayer 的 VIDEO_SCALE_TYPE_FIT_CROP；拉伸铺满（fill，或源页本来就铺满拉伸）对应 VIDEO_SCALE_TYPE_FIT（AVPlayer 没设 videoScaleType 时就是它）；fixed_width、fixed_height 没有对应的 videoScaleType，保持 XComponent 的宽（或高）等于根区域、另一边按视频宽高比算出。；工程已把 AVPlayer.videoScaleType 设为 VIDEO_SCALE_TYPE_SCALED_ASPECT（API 20 起，等比缩放、短边居中）时，平台已经按宽高比内接，XComponent 可以铺满根区域，不必再按宽高比计算尺寸。
