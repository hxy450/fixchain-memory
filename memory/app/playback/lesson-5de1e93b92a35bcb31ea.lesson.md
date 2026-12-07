# 方向锁定、画中画比例等源端取播放器 Format 的输入用 AVPlayer 解码后的视频宽高，不用 XComponent 或容器尺寸

ID：`lesson-5de1e93b92a35bcb31ea` · 版本：2

[本主题](index.md)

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

## 来源（按需复核）

- [case-1999ec62f083fb6fbb69](../../../store/cases/case-1999ec62f083fb6fbb69/1430e5fb8e262d81e83af33a8ccddfc56bbaf28e8b946c5a33c1adf353f2e68a.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`1430e5fb8e262d81e83af33a8ccddfc56bbaf28e8b946c5a33c1adf353f2e68a`
