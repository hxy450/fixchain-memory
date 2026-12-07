# 视频页按源 Activity 绑定 surface，源端等比适配时 XComponent 按视频宽高比内接，切换显示模式用 videoScaleType

## 何时使用

规格提取与功能实现阶段，移植视频播放页的 surface 绑定时机、画面尺寸与显示模式（适应与裁切切换、按偏好恢复）时

## 适用情境

源新版播放视图在控制器就绪后即挂接播放器、默认等比适配，旧版页另有“surface 就绪且 PLAYING”双守卫；目标用 XComponent(SURFACE) 加共享 AVPlayer 引擎。 也包括源端用裁切按钮在 RESIZE_MODE_FIT 与 RESIZE_MODE_ZOOM 间切换并持久化模式，规格把它映射成 XComponent 或外层容器的 objectFit。

## 例外与边界

- 源端 PlayerView 设了 resize_mode（fill、zoom、fixed_width、fixed_height）或源页本来就铺满拉伸时，按源端那一种映射，不一律改成内接；裁切铺满（zoom）对应 AVPlayer 的 VIDEO_SCALE_TYPE_FIT_CROP；拉伸铺满（fill，或源页本来就铺满拉伸）对应 VIDEO_SCALE_TYPE_FIT（AVPlayer 没设 videoScaleType 时就是它）；fixed_width、fixed_height 没有对应的 videoScaleType，保持 XComponent 的宽（或高）等于根区域、另一边按视频宽高比算出。
- 工程已把 AVPlayer.videoScaleType 设为 VIDEO_SCALE_TYPE_SCALED_ASPECT（API 20 起，等比缩放、短边居中）时，平台已经按宽高比内接，XComponent 可以铺满根区域，不必再按宽高比计算尺寸。

## 原因

套用旧页的双守卫、又不在 PLAYING 边沿补挂时，页面先于播放进入就只有声音黑屏；XComponent 直接写满宽高会拉伸画面。 objectFit 不是通用属性，XComponent 没有这个属性方法；显示模式只接到它时，切换只改提示和图标，画面不裁切。

## 做法

1. 以目标页对应的源 Activity 为准绑定 surface；保留状态门时在状态回调的 PLAYING 边沿补挂，并先确认引擎能否在非 PLAYING 状态接收 surfaceId。
2. 按视频宽高比在根区域内接计算 XComponent 宽高。
3. 源端有显示模式切换时，每个模式落到 AVPlayer.videoScaleType（适应 → VIDEO_SCALE_TYPE_SCALED_ASPECT（API 20 起；工程 compatibleSdkVersion 低于 20 时，适应模式按第 2 步内接计算 XComponent 尺寸），裁切 → VIDEO_SCALE_TYPE_FIT_CROP（API 9 起）），在 prepared 后与每次切换时设置，或按模式重算 XComponent 尺寸并裁切；不以 objectFit 作映射目标。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 androidx.media3:media3-ui 1.0.0、1.9.3、1.11.1（Google Maven 源码包与 aar）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1 步〕AVPlayer.surfaceId 可在 initialized 状态设置；在 initialized 状态设置过之后，prepared、playing、paused、completed、stopped 状态下可再次设置
- 〔原因 / 做法第 2 步〕应用没有设置 AVPlayer.videoScaleType 时取 VIDEO_SCALE_TYPE_FIT：内容拉伸铺满显示区域，视频宽高比与区域不同时不保持比例
- 〔做法第 2 步〕AVPlayer.on('videoSizeChange') 只在视频播放场景支持，默认只在 prepared 状态上报一次，HLS 码流分辨率变化时也会上报
- 〔做法第 2 步〕AVPlayer.width、height 单位为 px，prepared 之后有效，可在 prepared、playing、paused、completed 状态查询
- 〔适用情境 / 做法第 2 步〕media3-ui 1.0.0、1.9.3、1.11.1 三版相同：布局和给 PlayerView 的 style 里都没写 app:resize_mode、代码也没调 setResizeMode 时，PlayerView 取 0（fit，按视频宽高比内接）；resize_mode 的取值为 fit=0、fixed_width=1、fixed_height=2、fill=3、zoom=4
- 〔原因〕AVPlayer.videoScaleType 未设置（取默认 VIDEO_SCALE_TYPE_FIT）、XComponent 宽高直接写成 100%×100% 铺满时，视频宽高比与区域不同的画面被拉伸（横屏、竖屏都见到）
- 〔原因 / 做法第 3 步〕objectFit(value: ImageFit) 只在 ImageAttribute（首段 @since 7）、ImageSpanAttribute（首段 @since 10）、VideoAttribute（首段 @since 7）里声明；通用属性 CommonMethod 和 XComponentAttribute 里都没有 objectFit。
- 〔做法第 3 步〕VideoScaleType（import { media } from '@kit.MediaKit'）：VIDEO_SCALE_TYPE_FIT = 0（默认，拉伸到与窗口等大、不保持宽高比，首段 @since 9）；VIDEO_SCALE_TYPE_FIT_CROP = 1（保持宽高比缩放到短边填满窗口，长边超出窗口的部分被裁掉，首段 @since 9）；VIDEO_SCALE_TYPE_SCALED_ASPECT = 2（保持宽高比缩放到长边填满窗口，短边居中，未填满的部分留黑，@since 20）。
- 〔做法第 3 步〕AVPlayer.videoScaleType?: VideoScaleType（首段 @since 9）是动态属性，允许在 prepared、playing、paused、completed 状态设置。
- 〔做法第 3 步〕卡里设备上，XComponent(SURFACE) 铺满竖屏、AVPlayer.videoScaleType 设为 VIDEO_SCALE_TYPE_SCALED_ASPECT 时，宽高比与屏幕不同的视频按比例居中、画幅完整、其余部分留黑；播放中把 videoScaleType 设为 VIDEO_SCALE_TYPE_FIT_CROP 时画面随即裁切铺满屏幕，再设回 VIDEO_SCALE_TYPE_SCALED_ASPECT 时黑边恢复。
- 〔适用情境 / 做法第 3 步〕media3-ui 1.0.0、1.9.3、1.11.1 三版相同：PlayerView 把 resizeMode 交给内容框 AspectRatioFrameLayout（PlayerView 自带布局 exo_player_view 里内容框铺满并居中）；视频宽高比按视频宽 × 像素宽高比 ÷ 高算，还没拿到视频尺寸（宽高比为 0）时不调整，surface_type 为 spherical_gl_surface_view 时也不按视频宽高比调整；视频与视图宽高比相差超过 1% 时按模式调整内容框——RESIZE_MODE_FIT（0）缩小宽或高，内容框落在 PlayerView 内、两侧或上下等量留空；RESIZE_MODE_ZOOM（4）放大宽或高，内容框铺满 PlayerView 并在一个方向上超出它；RESIZE_MODE_FIXED_WIDTH（1）保持宽度、按视频宽高比算高度，RESIZE_MODE_FIXED_HEIGHT（2）保持高度、按视频宽高比算宽度，算出的一边可能超出 PlayerView 也可能留空；RESIZE_MODE_FILL（3）忽略视频宽高比；相差在 1% 以内时不调整。
