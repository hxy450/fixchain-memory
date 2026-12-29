# Canvas 加 PorterDuff 的位图裁形用 drawing.Canvas 改写，搬字节时写明源像素格式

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 框架源码 AOSP android-16.0.0_r1（PorterDuff）；安卓官方参考文档。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕PorterDuff.Mode.SRC_IN 只保留盖在目标像素上的那部分源像素、其余丢弃：结果 alpha = 源 alpha × 目标 alpha，颜色 = 源颜色 × 目标 alpha，所以先画不透明形状、再以 SRC_IN 画原图时，形状内保留原图颜色，形状外透明（画布原本全透明时）。
- 〔做法第 1 步〕android.graphics.Canvas.drawOval(RectF) 画的是以给定矩形为外接框的椭圆：矩形取整张位图且宽高不等时裁出的是椭圆，不是圆。
- 〔做法第 1 步〕image.createPixelMapSync(options: InitializationOptions): PixelMap（首段 @since 12，import { image } from '@kit.ImageKit'）按属性创建空白 PixelMap；options.size（宽高，正整数，单位 px）必填。
- 〔做法第 1、2 步〕InitializationOptions 的默认值：editable 为 false（writePixels 等写操作会失败）、pixelFormat 为 RGBA_8888、srcPixelFormat 为 BGRA_8888、alphaType 为 AlphaType.PREMUL。文档里以 PixelMap 建 drawing.Canvas 的示例用 editable: true 创建目标位图。
- 〔做法第 1 步〕new drawing.Canvas(pixelMap: image.PixelMap)（首段 @since 11，import { drawing } from '@kit.ArkGraphics2D'）以该 PixelMap 为绘制目标，之后的绘制写进这张位图。
- 〔做法第 1 步〕Canvas.clipPath(path: drawing.Path, clipOp?: drawing.ClipOp, doAntiAlias?: boolean)（首段 @since 12）：clipOp 默认 INTERSECT，doAntiAlias 默认 false，要平滑边缘须传 true。
- 〔做法第 1 步〕drawing.Path 的 addOval(rect: common2D.Rect, start: number, pathDirection?) 加入矩形的内切椭圆（rect 为 {left, top, right, bottom}，start 0–3 依次是上、右、下、左端点）；addCircle(x, y, radius, pathDirection?) 加入圆，radius ≤ 0 时无效果。两者首段 @since 12，坐标单位是物理像素 px。
- 〔做法第 1 步〕Canvas.drawImage(pixelmap: image.PixelMap, left: number, top: number, samplingOptions?: drawing.SamplingOptions)（首段 @since 11）按给定左上角绘制整张位图，left、top 单位是物理像素 px。
- 〔原因 / 做法第 2 步〕PixelMap.readPixelsToBuffer 写进缓冲区的像素格式与该 PixelMap 自身相同（不含行对齐填充，缓冲区大小取 getPixelBytesNumber()）；解码时 DecodingOptions.desiredPixelFormat 默认 RGBA_8888。
- 〔原因 / 做法第 2 步〕image.createPixelMap(colors, options) 按 options.srcPixelFormat 解释输入缓冲区，不写时按 BGRA_8888；options.pixelFormat 只决定生成的 PixelMap 的格式，数据会拷贝并转换成它。
- 〔做法第 2 步〕PixelMap.getImageInfoSync()（首段 @since 12）返回 size（px）、pixelFormat、alphaType 等，重建位图时的 srcPixelFormat、alphaType 可从这里取。
- 〔原因〕RGBA_8888 的像素字节按 BGRA_8888 解释重建位图时红蓝通道互换，模拟器上蓝色图片显示成橙色。
- 〔何时使用〕NotificationRequest.largeIcon 是 image.PixelMap：像素总字节数（getPixelBytesNumber()）超过 192KB 时该设置不生效，建议长宽 128×128px；content 用 NotificationPictureContent 时它也不生效。
