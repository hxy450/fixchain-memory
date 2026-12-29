# 源端按目标像素尺寸缩放位图时 PixelMap.scale 传倍数而非像素边长；缩小含细线小字的图显式给抗锯齿级别

## 何时使用

图像处理实现阶段，把按目标像素尺寸缩放位图的调用迁成 PixelMap.scale / scaleSync 时

## 适用情境

源端用 ThumbnailUtils.extractThumbnail(bitmap, 宽px, 高px)、Bitmap.createScaledBitmap 等给出目标像素尺寸；目标准备用 PixelMap.scale / scaleSync。也包括源端把含细线、小字的大位图（地图、图表）直接交给 ImageView，目标为服务卡片图片内存上限先缩小再经 formImages 交给卡片页。

## 原因

PixelMap.scale(x, y) 的 x、y 是宽高缩放倍数；只看 (x: number, y: number) 签名分不出像素还是倍数，照源端实参位置填像素边长等于请求放大数百倍，图片异常不显示。

## 做法

1. 传倍数：x = 目标宽 ÷ 当前宽，y = 目标高 ÷ 当前高；先 crop 再缩放的，当前宽高取裁剪后的边长。目标为卡片图片上限、缩略图自己新增缩小步骤、图里有细线或小字时，显式传第三参 image.AntiAliasingLevel（MEDIUM 或 HIGH），不用缺省或 NONE（缺省按最近邻处理）；源端明确以 filter=false 做像素风缩放的照源端用 NONE。
2. 只需在解码时缩放的，也可以用 image.DecodingOptions.desiredSize 直接给目标像素尺寸（宽高比与原图不同时会拉伸，不做裁剪；源端是 extractThumbnail 这类居中裁剪的，另用 desiredRegion 按原图像素给与目标同宽高比的最大居中区域，并设 cropAndScaleStrategy 为 CROP_FIRST。cropAndScaleStrategy 是 API 18 起的参数，更低版本解码后用 cropSync 裁居中区域再 scaleSync）。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 框架源码 AOSP android-16.0.0_r1（ThumbnailUtils、Bitmap）、android-36.1（BitmapDrawable、ImageView、RemoteViews）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕ThumbnailUtils.extractThumbnail(source, width, height) 输出正好 width×height 像素：按比例缩放到盖住目标后居中裁掉多余部分，缩放带过滤；需要的缩放比落在 0.9 到 1 之间时不缩放、只居中裁。
- 〔适用情境〕ImageView 设位图（setImageBitmap，RemoteViews.setImageViewBitmap 调的也是它）时经 BitmapDrawable 绘制，其画笔默认带 Paint.FILTER_BITMAP_FLAG：应用没有另设（没另关过滤）时，缩放绘制是双线性过滤的，不是最近邻
- 〔适用情境〕服务卡片经 formImages 传图的限额（createFormBindingData，共享内存刷新）：API 20 起刷新数据总大小不超过 10MB、图片不超过 20 张；API 19 及之前图片不超过 5 张且每张内存 2MB；超出限制的图片显示异常
- 〔适用情境〕Bitmap.createScaledBitmap(src, dstWidth, dstHeight, filter) 把整张图按 dstWidth/宽、dstHeight/高 分别缩放到目标像素尺寸（不保持比例、不裁剪），filter 决定缩放时是否过滤；返回位图，源位图内容不变，尺寸相同时返回的可能就是源对象。
- 〔原因 / 做法第 1 步〕PixelMap.scale(x: number, y: number): Promise<void> 与 scaleSync(x, y) 的 x、y 是宽、高缩放倍数（缩放后尺寸 ÷ 缩放前尺寸），不能为 0，负数产生翻转。
- 〔做法第 1 步〕scale、scaleSync、crop、cropSync 原地改这个 PixelMap 本身、不返回新对象。要保留原图用 createScaledPixelMap / createScaledPixelMapSync(x, y, level?)（API 18 起，x、y 同样是倍数，返回的新位图不可编辑，不拷贝 EXIF 和 HDR 元数据）。
- 〔做法第 1 步〕当前宽高取 pixelMap.getImageInfoSync().size.width / height（首段 @since 12），单位 px。
- 〔做法第 1 步〕PixelMap.cropSync(region)（首段 @since 12）、crop(region) 的 region 是 { x, y, size: { width, height } }，原点在图像左上角，单位 px，范围不能超出图片宽高。
- 〔做法第 1 步〕createCroppedAndScaledPixelMapSync(region, x, y, level?)（API 22 起）一次完成裁剪和缩放并返回新位图：region 单位 px，x、y 是缩放倍数。
- 〔做法第 1 步〕缩放插值用重载 scale(x, y, level): Promise<void> / scaleSync(x, y, level)（首段 @since 12）指定 image.AntiAliasingLevel：NONE 最近邻、LOW 双线性、MEDIUM 双线性加 Mipmap（文档列的场景是缩小图片，能消除大幅缩小时的混叠）、HIGH 三次卷积（文档列的场景是对画质要求较高的放大）；level 对 ASTC 格式的 PixelMap 不生效
- 〔做法第 1 步〕两参数 PixelMap.scale(x, y)、scaleSync(x, y) 的声明和文档都没写缺省插值级别；createScaledPixelMap、createScaledPixelMapSync（API 18 起）和 applyScale（API 26 起，超出本机 SDK 的 API 23）的 level 不传时默认 AntiAliasingLevel.NONE
- 〔做法第 2 步〕DecodingOptions.desiredSize（{width, height}，正整数 px）默认原始尺寸；与原图宽高比不一致时拉伸到指定尺寸。同时传 desiredRegion 与 desiredSize 时须用 cropAndScaleStrategy（API 18 起，CROP_FIRST 或 SCALE_FIRST）指定先后，文档推荐 CROP_FIRST。
- 〔做法第 1 步〕从 API 26.0.0 起文档建议改用 applyScale / applyScaleSync（x、y 同样是倍数）；该版本超出本机 SDK 的 API 23。
