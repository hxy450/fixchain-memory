# Coil 全局 ImageLoader 的占位、错误图、解码器与网络拦截写进图片契约：没装 GIF 解码器时只显示动图首帧

ID：`lesson-544f9fa8eff09aca5f52` · 版本：4

[本主题](index.md)

## 何时使用

规格提取阶段整理图片加载管线与设置位归属时；界面实现阶段把经应用自定义全局 ImageLoader 加载的 Coil AsyncImage 映射为 ArkUI Image 时

## 适用情境

Android 图片组件经应用的 ImageLoaderFactory 或 Coil.setImageLoader 加载，默认 loader 设 placeholder、error、crossfade 并只装部分解码器，autoPlayGifs 一类设置位切换到带 GIF 解码器的 loader；默认 loader 还可能装网络拦截器，按偏好与网络状态改写请求（如「仅 WiFi 加载图片」开启且当前网络计费时只读缓存）。目标用 ArkUI Image（默认播放动图）与 alt 实现。

## 例外与边界

- 只对动图源取首帧，静态图照常用 Image；设置位打开、或界面本来就用带 GIF 解码器的 loader 时，直接用 Image 播放，Image 会在节点不可见时自行停止动画，不需要另写暂停逻辑
- 用 ImageSource 取首帧时 DecodingOptions.index 不写就是第 0 帧，不需要另设

## 原因

Coil 默认 loader 没装 GIF 解码器时动图只出首帧；ArkUI Image 默认播放动图，按“与 Android 一样播放”写进规格或直接用 Image，设置位就失效。占位与错误图来自全局 loader 而不在组件调用处，只看调用点会漏掉；设置位行为在两个 feature 规格之间互相推给对方时，没有人实现。

## 做法

1. 规格先读 ImageLoaderFactory 与 setImageLoader 调用点，把默认 loader 的 placeholder、error、crossfade、已装解码器、网络拦截器的请求改写及切换 loader 的设置位写进图片管线验收；只有用带 GIF 解码器的 loader 的界面才写“动图播放”。
2. 设置位关闭时（如 autoPlayGifs=false），目标对动图源解码首帧显示（如取首帧 PixelMap），不让 Image 直接播放。
3. 规格把设置位行为推给另一 feature 时，先在对方规格核到对应的行为验收（不只是持久化），没有就由本 feature 认领。
4. 默认 loader 的网络拦截器限制下载时（如「仅 WiFi 加载图片」开启且当前网络计费即改为 onlyIfCached），ArkUI Image 没有对应的拦截层：在把远程 URL 交给 Image 之前按同一偏好与网络判定决定是否下载，受限时不交远程 URL（目标能读到自管的图片缓存时，按源端只读缓存的语义显示已缓存的图）；显示开关与下载许可分开判定，计费判定照源端 isActiveNetworkMetered 的语义，按承载映射时 Wi-Fi 仍看网络自身的计费标记。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-af4252d474c172e093fc](../../../store/cases/case-af4252d474c172e093fc/483b3787fa902c0d5561da9908d3a9552238865b381dbd843639d34a87816b00.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`483b3787fa902c0d5561da9908d3a9552238865b381dbd843639d34a87816b00`
- [case-dbf46dc3784fbbd30f4d](../../../store/cases/case-dbf46dc3784fbbd30f4d/6111852cb753af0819038db4af129751dc82f3b8c9d669234e81a07f73dbadb2.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`6111852cb753af0819038db4af129751dc82f3b8c9d669234e81a07f73dbadb2`
