# 源端按目标宽高缩图（extractThumbnail 等）改用 PixelMap.scale 时：传缩放倍数，不传目标边长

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 官方参考文档（未用平台资源和源码）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕ThumbnailUtils.extractThumbnail(source, width, height) 的 width、height 是目标尺寸，返回该尺寸的居中位图
- 〔适用情境〕Bitmap.createScaledBitmap(src, dstWidth, dstHeight, filter) 的 dstWidth、dstHeight 是目标像素尺寸；目标宽高等于原宽高时直接返回原位图；宽或高小于等于 0 抛 IllegalArgumentException；filter 为 true 时用双线性过滤，false 时用最近邻
- 〔原因〕PixelMap.scale(x, y)（返回 Promise<void>）与 scaleSync(x, y)（自 API 12 起）的 x、y 是缩放倍数，等于缩放后宽高除以缩放前宽高；不能为 0，取负数会翻转
- 〔做法第 1 步〕scale、scaleSync、crop、cropSync 返回值都不带新图（void 或 Promise<void>），直接改当前 PixelMap；异步版要等 Promise 完成后结果才可用。导入 import { image } from '@kit.ImageKit'
- 〔做法第 1 步〕cropSync(region: Region)（自 API 12 起）的 Region 为 { x, y, size: { width, height } }，单位 px，裁剪范围不能超过图片宽高
- 〔做法第 1 步〕scale、scaleSync 另有带 level: AntiAliasingLevel 的重载（自 API 12 起）：NONE 最近邻，LOW 双线性，MEDIUM 双线性加 Mipmap（文档称大幅缩小时能消除混叠），HIGH 三次卷积
- 〔做法第 1 步〕createScaledPixelMapSync(x, y, level?)（自 API 18 起）同样按倍数缩放，但返回一个新的不可编辑 PixelMap；level 缺省为 AntiAliasingLevel.NONE
- 〔做法第 1 步〕PixelMap.getImageInfoSync()（自 API 12 起）返回 ImageInfo，其 size.width、size.height 是图像宽高，单位 px
