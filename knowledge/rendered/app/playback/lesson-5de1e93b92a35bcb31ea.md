# 方向锁定、画中画比例等源端取播放器 Format 的输入用 AVPlayer 解码后的视频宽高，不用 XComponent 或容器尺寸

## 何时使用

播放页接线与播放服务实现阶段，为按视频方向锁屏、画中画宽高比等提供视频尺寸输入时

## 适用情境

源端用 player.getVideoFormat() 的宽高与旋转角，经 isPortrait、getRational 一类工具决定方向锁定和画中画比例；目标的播放服务封装 AVPlayer、尚未暴露视频尺寸，页面手里现成的只有 XComponent 或全屏容器的 onAreaChange 尺寸。

## 原因

容器尺寸是屏幕或窗口的形状，不是视频的形状：竖屏全屏容器会让横向视频判成竖屏，画中画比例变成屏幕比例，方向锁定与画中画窗口随之错误。AVPlayer 在 prepared、playing、paused、completed 状态下提供视频宽高（width、height，单位 px；其他状态下的值无效，文档以 0 表示无效值），并默认在进入 prepared 时经 videoSizeChange 上报一次（HLS 码流切换分辨率时再报），平台并不缺这项输入。

## 做法

1. 播放服务在 AVPlayer 处于 prepared、playing、paused 或 completed 状态时读取 AVPlayer.width、height（px；其他状态下的值无效，文档以 0 表示无效值，不能用），或在调用 prepare() 之前订阅 videoSizeChange（默认只在进入 prepared 时上报一次，HLS 码流切换分辨率时再报），经服务与 ViewModel 暴露为视频格式访问器；方向判定、画中画比例等源端取 Format 的输入都从这里取，画中画比例按源端公式（含源端的钳制范围）计算。
2. XComponent 或容器的 onAreaChange 尺寸只用于视图侧的缩放适配；播放服务缺尺寸访问器时补上，或登记带负责方的移交项，不以“近似”写进风险栏放行。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台资源 android-37.0（另比对 android-30、33、34、35、36、36.1，AOSP android-12.0.0_r34、android-12.1.0_r27 的 config.xml）；源码 android-36.1；AOSP frameworks/base android-16.0.0_r1（ActivityClientController、PinnedTaskController）、android-8.0.0_r1（ActivityManagerService、PinnedStackController）；androidx.media3 media3-common、media3-exoplayer 1.0.0 与 1.11.1（源码包），media3-common 另比对 1.6.0、1.7.1、1.8.0、1.8.1、1.9.0、1.10.0。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕AVPlayer.width、AVPlayer.height（readonly number，单位 px，首段 @since 9；import { media } from '@kit.MediaKit'）只在 AVPlayer 处于 prepared、playing、paused、completed 状态时有效；在 idle、initialized、stopped、error 等其他状态读到的值无效，文档写无效值为 0。
- 〔原因 / 做法第 1 步〕AVPlayer.on(type: 'videoSizeChange', callback: OnVideoSizeChangeHandler): void（首段 @since 9；type OnVideoSizeChangeHandler = (width: number, height: number) => void 自 API 12 起）只对视频播放生效，默认只在进入 prepared 状态时上报一次，HLS 码流切换分辨率时会再上报；取消订阅用 off(type: 'videoSizeChange', callback?: OnVideoSizeChangeHandler)。
- 〔适用情境 / 做法第 1 步〕AVPlayer 没有视频旋转角属性；MediaDescriptionKey 里描述视频尺寸的键是 MD_KEY_WIDTH、MD_KEY_HEIGHT（单位 px）和 API 21 起的 MD_KEY_ORIGINAL_WIDTH、MD_KEY_ORIGINAL_HEIGHT，没有旋转角的键；视频旋转角在 AVMetadataExtractor 取到的 AVMetadata.videoOrientation 里（string，单位度，首段 @since 11）。
- 〔做法第 1 步〕AVMetadataExtractor 用 media.createAVMetadataExtractor(): Promise<AVMetadataExtractor>（首段 @since 11）创建，取元数据前要设 fdSrc（AVFileDescriptor）或 dataSrc（AVDataSrcDescriptor），API 20 起也可调 setUrlSource(url: string, headers?: Record<string, string>)；fetchMetadata(): Promise<AVMetadata> 返回元数据，格式不支持时报 5400106。交给 AVMetadataExtractor 的 fd 不能再交给 AVPlayer 等其他实例读写，同一 fd 同时读写会使数据获取异常。
- 〔做法第 1 步〕声明和文档都没有写 AVPlayer.width、height 以及 videoSizeChange 回调对带旋转元数据（90°、270°）的视频给的是编码宽高还是旋转后的显示宽高。
- 〔适用情境〕androidx.media3（1.0.0 与 1.11.1 相同）：ExoPlayer.getVideoFormat() 返回当前正在播放的视频 Format，没有视频在播时返回 null；实现上它返回视频渲染器最近一次收到的输入格式（onVideoInputFormatChanged 时记下），视频渲染器收到第一个格式之前和被禁用之后为 null。Format.width、Format.height 是视频的像素宽高，未知或不适用时为 Format.NO_VALUE（-1）；Format.rotationDegrees 是要让视频按正确方向显示须对它施加的顺时针旋转角，只支持 0、90、180、270，未知或不适用时为 0。1.8.0 起（1.7.1 没有）Format 另有 decodedWidth、decodedHeight，是解码画面的像素宽高，显示前做了裁剪时可能大于 width、height。
- 〔做法第 1 步〕安卓 PictureInPictureParams.Builder.setAspectRatio(Rational)（API 26 起）的比例是宽/高，不随设备旋转而变，注释要求在 2.39:1 到 1:2.39 之间（含端点）；系统服务在 enterPictureInPictureMode、setPictureInPictureParams 时，对设了比例的参数按设备框架资源 config_pictureInPictureMinAspectRatio、config_pictureInPictureMaxAspectRatio（AOSP 平台资源里分别为 0.41841004184 与 2.39）校验（含端点），超出时抛 IllegalArgumentException（Aspect ratio is too extreme）。Android 16（android-16.0.0_r1，ActivityClientController）和这个 API 引入时的 Android 8.0（android-8.0.0_r1，ActivityManagerService）都是这样校验，两者之间的版本未逐版核。
- 〔做法第 1 步〕AOSP 平台资源 values/config.xml 里 config_pictureInPictureMinAspectRatio 为 0.41841004184（即 100/239）、config_pictureInPictureMaxAspectRatio 为 2.39（即 239/100），android-30 到 android-37.0 相同；没有按屏幕尺寸、方向、密度或日夜区分的限定目录，常见手机竖屏、手机横屏和平板都取这一份；设备上实际用的是该设备框架资源里的值。
- 〔原因 / 做法第 1 步〕鸿蒙画中画 PiPConfiguration.contentWidth、contentHeight（number，单位 px，正整数，可选）用于确定画中画窗口比例：用 PiPWindow.create(config) 创建（不传 contentNode）且不设这两项时，默认取 XComponent 组件的宽、高；用 PiPWindow.create(config, contentNode)（API 12 起）创建且不设时，默认 1920、1080。这一节和 updateContentSize 一节都没有写宽高比的上下限。导入：import { PiPWindow } from '@kit.ArkUI'。
- 〔做法第 1 步〕PiPController.updateContentSize(width: number, height: number): void（首段 @since 11）在媒体源切换时向画中画控制器更新内容尺寸以调整窗口比例，宽、高须为大于 0 的整数，单位 px；控制器未创建或已销毁时报 401。Phone、Tablet、PC/2in1、TV 设备上可正常调用；Car 设备上（系统模板除外）调用不报错也不生效。
- 〔原因 / 做法第 2 步〕onAreaChange(event: (oldValue: Area, newValue: Area) => void) 只在布局变化使组件大小、位置变化时回调，translate、offset、scale、transform 这类绘制变化不回调；Area.width、Area.height 是组件自身的宽高，单位 vp。
- 〔做法第 2 步〕XComponent（类型为 SURFACE 或 TEXTURE）持有的 Surface 显示区域：没有调用 XComponentController.setXComponentSurfaceRect(rect: SurfaceRect)（API 12 起）时，宽、高与 XComponent 组件宽、高一致；SurfaceRect 的 surfaceWidth、surfaceHeight、offsetX、offsetY 单位 px，offsetX、offsetY 不设时居中。
- 〔做法第 2 步〕AVPlayer.videoScaleType（VideoScaleType，只能在 prepared、playing、paused、completed 状态设置）不设时为 VIDEO_SCALE_TYPE_FIT（0）：视频拉伸到与窗口等大，宽高比和窗口不同时不保持视频宽高比；VIDEO_SCALE_TYPE_FIT_CROP（1）保持宽高比、缩放到短边填满窗口、长边超出部分裁掉；VIDEO_SCALE_TYPE_SCALED_ASPECT（2，API 20 起）保持宽高比、缩放到长边填满窗口、短边居中，未填满部分留黑。
- 〔原因〕画中画小窗的形状跟着应用交给画中画的内容宽高走：交的是竖屏全屏容器的尺寸时，设备上小窗是竖长条，16:9 视频只占窗口中部一条、上下大片黑边；交的是 16:9 视频的解码宽高时，小窗按 16:9 显示（该设备上为 1236×696 px）。
