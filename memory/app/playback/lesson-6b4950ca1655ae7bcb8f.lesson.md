# 视频页按源 Activity 绑定 surface，源端等比适配时 XComponent 按视频宽高比内接，切换显示模式用 videoScaleType

ID：`lesson-6b4950ca1655ae7bcb8f` · 版本：6

[本主题](index.md)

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

## 来源（按需复核）

- [case-5e35bb283520acf3bd35](../../../store/cases/case-5e35bb283520acf3bd35/597d98972bc65fb13bf096064ca6f7a140796a62e574a20937b021c11bf3704d.json) · 结论：diagnosis, recommendation:4, recommendation:5
  卡片版本：`597d98972bc65fb13bf096064ca6f7a140796a62e574a20937b021c11bf3704d`
- [case-5eedfd4355565ca441a6](../../../store/cases/case-5eedfd4355565ca441a6/db9994313a295459e0f297d4193a737a04f8986098cbd6b2c0d9d3e561c1925e.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`db9994313a295459e0f297d4193a737a04f8986098cbd6b2c0d9d3e561c1925e`
