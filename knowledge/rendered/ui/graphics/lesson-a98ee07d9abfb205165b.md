# 源端按目标像素尺寸缩放位图时，PixelMap.scale 传倍数而不是像素边长

## 何时使用

图像处理实现阶段，把按目标像素尺寸缩放位图的调用迁成 PixelMap.scale / scaleSync 时

## 适用情境

源端用 ThumbnailUtils.extractThumbnail(bitmap, 宽px, 高px)、Bitmap.createScaledBitmap 等给出目标像素尺寸；目标准备用 PixelMap.scale / scaleSync。

## 原因

PixelMap.scale(x, y) 的 x、y 是宽高缩放倍数；只看 (x: number, y: number) 签名分不出像素还是倍数，照源端实参位置填像素边长等于请求放大数百倍，图片异常不显示。

## 做法

1. 传倍数：x = 目标宽 ÷ 当前宽，y = 目标高 ÷ 当前高；先 crop 再缩放的，当前宽高取裁剪后的边长。
2. 只需在解码时缩放的，也可以用 image.DecodingOptions.desiredSize 直接给目标像素尺寸（宽高比与原图不同时会拉伸，不做裁剪；源端是 extractThumbnail 这类居中裁剪的，另用 desiredRegion 按原图像素给与目标同宽高比的最大居中区域，并设 cropAndScaleStrategy 为 CROP_FIRST。cropAndScaleStrategy 是 API 18 起的参数，更低版本解码后用 cropSync 裁居中区域再 scaleSync）。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 框架源码 AOSP android-16.0.0_r1（ThumbnailUtils、Bitmap）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕ThumbnailUtils.extractThumbnail(source, width, height) 输出正好 width×height 像素：按比例缩放到盖住目标后居中裁掉多余部分，缩放带过滤；需要的缩放比落在 0.9 到 1 之间时不缩放、只居中裁。
- 〔适用情境〕Bitmap.createScaledBitmap(src, dstWidth, dstHeight, filter) 把整张图按 dstWidth/宽、dstHeight/高 分别缩放到目标像素尺寸（不保持比例、不裁剪），filter 决定缩放时是否过滤；返回位图，源位图内容不变，尺寸相同时返回的可能就是源对象。
- 〔原因 / 做法第 1 步〕PixelMap.scale(x: number, y: number): Promise<void> 与 scaleSync(x, y) 的 x、y 是宽、高缩放倍数（缩放后尺寸 ÷ 缩放前尺寸），不能为 0，负数产生翻转。
- 〔做法第 1 步〕scale、scaleSync、crop、cropSync 原地改这个 PixelMap 本身、不返回新对象。要保留原图用 createScaledPixelMap / createScaledPixelMapSync(x, y, level?)（API 18 起，x、y 同样是倍数，返回的新位图不可编辑，不拷贝 EXIF 和 HDR 元数据）。
- 〔做法第 1 步〕当前宽高取 pixelMap.getImageInfoSync().size.width / height（首段 @since 12），单位 px。
- 〔做法第 1 步〕PixelMap.cropSync(region)（首段 @since 12）、crop(region) 的 region 是 { x, y, size: { width, height } }，原点在图像左上角，单位 px，范围不能超出图片宽高。
- 〔做法第 1 步〕createCroppedAndScaledPixelMapSync(region, x, y, level?)（API 22 起）一次完成裁剪和缩放并返回新位图：region 单位 px，x、y 是缩放倍数。
- 〔做法第 1 步〕缩放插值用重载 scale(x, y, level) / scaleSync(x, y, level)（首段 @since 12）指定 image.AntiAliasingLevel：NONE 最近邻、LOW 双线性、MEDIUM 双线性加 Mipmap（大幅缩小时消除混叠）、HIGH 三次卷积。
- 〔做法第 2 步〕DecodingOptions.desiredSize（{width, height}，正整数 px）默认原始尺寸；与原图宽高比不一致时拉伸到指定尺寸。同时传 desiredRegion 与 desiredSize 时须用 cropAndScaleStrategy（API 18 起，CROP_FIRST 或 SCALE_FIRST）指定先后，文档推荐 CROP_FIRST。
- 〔做法第 1 步〕从 API 26.0.0 起文档建议改用 applyScale / applyScaleSync（x、y 同样是倍数）；该版本超出本机 SDK 的 API 23。
