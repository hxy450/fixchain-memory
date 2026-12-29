# Canvas 加 PorterDuff 的位图裁形用 drawing.Canvas 改写，搬字节时写明源像素格式

ID：`lesson-3f873dcbdabd18040124` · 版本：1

[本主题](index.md)

## 何时使用

界面与通知实现阶段，把 Android 对 Bitmap 做圆形等形状裁剪的代码改写成 PixelMap 处理时

## 适用情境

源端对解码出的 Bitmap 做形状裁剪（drawOval 后以 PorterDuff SRC_IN 画回原图，颜色不变）供通知大图标等使用；目标打算用 readPixelsToBuffer 读出字节、改像素后 image.createPixelMap 重建。

## 原因

createPixelMap 不写 srcPixelFormat 时按 BGRA_8888 解释输入缓冲区，pixelFormat 只决定生成位图的格式；缓冲区是 RGBA_8888 时红蓝通道互换。

## 做法

1. 建空白可编辑 PixelMap，用 drawing.Canvas 按圆形等路径 clipPath 后 drawImage 原图（可开抗锯齿），不自己搬运像素字节。
2. 必须用字节重建时，InitializationOptions 同时写 srcPixelFormat（取源图 getImageInfoSync().pixelFormat），alphaType 照源图。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-94e6158e37e5369d054a](../../../store/cases/case-94e6158e37e5369d054a/04f8ebb7f6180cf8c3691c43e1e8209aa0f61753fff54fb5a0ec27e38bf31272.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`04f8ebb7f6180cf8c3691c43e1e8209aa0f61753fff54fb5a0ec27e38bf31272`
