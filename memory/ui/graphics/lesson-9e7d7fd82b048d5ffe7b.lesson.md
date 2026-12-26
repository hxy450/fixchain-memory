# 源端按目标宽高缩图（extractThumbnail 等）改用 PixelMap.scale 时：传缩放倍数，不传目标边长

ID：`lesson-9e7d7fd82b048d5ffe7b` · 版本：1

[本主题](index.md)

## 何时使用

实现阶段把安卓按目标像素尺寸缩图的调用改写成 ArkTS 的 PixelMap 缩放时

## 适用情境

源端用 ThumbnailUtils.extractThumbnail(bitmap, 宽, 高)、Bitmap.createScaledBitmap 这类以目标像素尺寸为参数的接口做缩略图或压缩头像；目标用 @kit.ImageKit 的 PixelMap.crop 加 scale/scaleSync 原地缩放。

## 原因

PixelMap.scale 与 scaleSync 的 x、y 是宽、高的缩放倍数（@ohos.multimedia.image.d.ts）；把目标边长传进去等于要求放大数百倍，得不到缩略图。原图不超过上限时不进缩放分支，用小图测不出来。

## 做法

1. PixelMap.scale(x, y) 传“目标边长 / 当前边长”，宽、高分别算；先裁成方形再缩时，分母用裁剪后的边长。

## 可选检查

- 缩放后用 getImageInfoSync() 核对宽高等于目标边长，至少用一张大于尺寸上限的图走一遍。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-2f770edde9748f59ee68](../../../store/cases/case-2f770edde9748f59ee68/d9d3135d910aedcc8a79744274200ce6573e15913ff1f40c182cf9768bf6735e.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`d9d3135d910aedcc8a79744274200ce6573e15913ff1f40c182cf9768bf6735e`
