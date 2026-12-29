# 源端按目标像素尺寸缩放位图时，PixelMap.scale 传倍数而不是像素边长

ID：`lesson-a98ee07d9abfb205165b` · 版本：2

[本主题](index.md)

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

## 来源（按需复核）

- [case-e27461f8cff43faf9377](../../../store/cases/case-e27461f8cff43faf9377/5946cd62b17ad4844a0595bbd09dd4fa8089cfcbeb615b1bf46829df6ccba50a.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`5946cd62b17ad4844a0595bbd09dd4fa8089cfcbeb615b1bf46829df6ccba50a`
