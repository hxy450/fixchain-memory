# 降采样与 EXIF 方向迁 ImageSource：用 desiredSize 不用 sampleSize，细线图区域缩小先解原尺寸再 scale，方向串转角度

ID：`lesson-108eabea8042e1daf064` · 版本：4

[本主题](index.md)

## 何时使用

图片解码与缩略图实现阶段，把 Android inSampleSize 降采样与 ExifInterface 整数方向读取翻译为 image.ImageSource 的 createPixelMap 与 getImageProperty 时；把 BitmapRegionDecoder 配 inSampleSize 的区域缩小解码映射到解码参数时

## 适用情境

源端按 inSampleSize 算法降采样解码，并以整数读取 EXIF 方向后旋转；目标准备把 sampleSize 直接填进 DecodingOptions，把 getImageProperty(ORIENTATION) 的返回值 Number() 成角度。也包括源端用 BitmapRegionDecoder.decodeRegion 配 inSampleSize 大于 1 取大图局部（地图瓦片、缩放查看），源图是带细线或小字的 WebP。

## 例外与边界

- 源端算出的 inSampleSize 小于等于 1 时安卓按原图解码，目标这时不填 desiredSize（不写即按原图尺寸），不要为了统一写法硬算一个尺寸
- 方向映射以源端实际处理的取值为准：源端只处理 1、3、6、8 四个整数、其余按不旋转的，目标对带镜像的 "Left-top" 等描述值和 "Unknown Value <number>" 也按 0 处理；源端还处理镜像方向的，把镜像值一并映射，不要只留四个旋转角

## 原因

d.ts 对 DecodingOptions.sampleSize 只写“Sampling ratio”，文档写明默认 1、当前只能取 1，在已观察的 API 24 设备上非 1 值（如 8）使解码失败；ORIENTATION 按 d.ts 返回 'Top-left'、'Right-top' 一类描述字符串，Number() 得到 NaN，旋转被跳过。凭 Android 记忆断言“直接支持”、不读 d.ts，这两处都会出错。desiredSize 只定输出尺寸，不保证像源端解码器那样平均像素。

## 做法

1. 按源端算法得到 sampleSize 后，用 getImageInfo 取原尺寸，以 desiredSize = 原宽高 ÷ sampleSize 传给 createPixelMap，不填 sampleSize（源端 sampleSize 不是 2 的幂时照原数值除，不先折成 2 的幂：BitmapFactory.Options 的文档写解码器向下取 2 的幂，但解码源码按传入的整数出图；desiredSize 的宽高取正整数）；ImageSource 用完 release。区域缩小（desiredRegion 加缩小的 desiredSize）且内容含细线或小字、源端解码器对该格式做平均（WebP、JPEG）时，不把缩小交给 desiredSize（实测 WebP 局部只抽点）：按原尺寸解出区域（超过内存上限的先用 desiredSize 缩到上限内），再 PixelMap.scale(目标宽/实际宽, 目标高/实际高, image.AntiAliasingLevel.MEDIUM) 缩小，缩放失败时 release。
2. ORIENTATION 读出后按描述值映射：Top-left→0、Right-top→90、Bottom-right→180、Left-bottom→270，并兼容返回数字串的情况。

来源支持：2 张卡 · 已知 1 次迁移（部分未记录） · 已知 1 个应用（部分未记录）

## 来源（按需复核）

- [case-d5c3514ada560cb5134d](../../../store/cases/case-d5c3514ada560cb5134d/0446aade687f5c568546de92e7cc8d97e946e320453452c183b1d46c0517131c.json) · 结论：diagnosis, recommendation:3
  卡片版本：`0446aade687f5c568546de92e7cc8d97e946e320453452c183b1d46c0517131c`
- [case-e9abaefa592a04547fc3](../../../store/cases/case-e9abaefa592a04547fc3/84ca76e68219afa2270a18a935600b915319584e89f5351565bbcbfad7a5fdaf.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`84ca76e68219afa2270a18a935600b915319584e89f5351565bbcbfad7a5fdaf`
