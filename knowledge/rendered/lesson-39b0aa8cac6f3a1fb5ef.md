# 源缩略图用 inSampleSize 和 EXIF 方向时，按 ImageSource 的缩放与方向值解码

## 何时使用

源 BitmapFactory 缩小图片并按 EXIF 方向显示，目标把 inSampleSize 原样写进 DecodingOptions.sampleSize、把 getImageProperty 的方向一律 Number 化，或已旋正又旋一次。

## 适用情境

用于从可读媒体 URI 解码图库缩略图、预览或幽灵图，复用同一种正尺寸计算和方向交付契约。

## 例外与边界

- 目标已在解码或消费路径完成等效旋正时只做一次。源不采用方向元数据时保持源显示语义。

## 原因

两端的采样参数和值域不同。复制 Android 的采样因子可能让插件解码失败，方向字符串当数字会让竖拍图片横躺。

## 做法

1. 源 inSampleSize 大于 1 或已有目标 sampleSize 非 1 时，将采样映射为 desiredSize。用解码前的正尺寸按源有效采样因子算出同比例的正整数宽高，源 BitmapFactory 的非二次幂因子按向下的二次幂折算；源无采样缩小或因子不大于 1 时保留原尺寸。
2. 可读 URI 以 fd 创建 ImageSource，先读原尺寸再解码，等待 createPixelMap 返回图像。读完在 finally 释放 ImageSource 并关闭 fd，消费方各自按约定拥有 PixelMap。
3. 源按 EXIF 旋正且目标仍交原图方向时，getImageProperty(ORIENTATION) 读字符串，规范大小写并按参考识别描述值与数字串。源只旋转时遵循它原来的方向分支；源处理镜像时执行该方向的镜像或转置，缺失或未知值走源回退。

## 可选检查

- 核大于 1 的采样、纵向标记和正常方向图片；源处理镜像时核镜像输入，确认原尺寸、显示尺寸与方向都只变换一次。

## 参考

- EXIF 方向值正向变换。1 Top-left 原样，2 Top-right 水平镜像，3 Bottom-right 转 180°，4 Bottom-left 垂直镜像，5 Left-top 主对角转置，6 Right-top 顺时针 90°，7 Right-bottom 副对角转置，8 Left-bottom 顺时针 270°。
