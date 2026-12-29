# 降采样与 EXIF 方向迁 ImageSource：用 desiredSize 不用 sampleSize，细线图区域缩小先解原尺寸再 scale，方向串转角度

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 框架源码 android-36.1；AOSP android-16.0.0_r1（BitmapFactory、external/skia、external/webp），比对 android-7.0.0_r1（BitmapFactory、external/skia）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕DecodingOptions.sampleSize 在声明里只注释为采样比；文档写明默认 1、当前只能取 1
- 〔原因〕设备上 DecodingOptions.sampleSize 传非 1 值（如 8）时解码失败（卡里设备为 API 24，超出本机 SDK 的 API 23）
- 〔做法第 1 步〕DecodingOptions.desiredSize 是期望输出尺寸，宽高须为正整数，比例和原图不一致时拉伸或缩放到指定尺寸；不写时按原图尺寸，(0, 0) 也表示按原图尺寸解码
- 〔原因 / 做法第 1 步〕desiredSize 缩小时的处理按格式分：JPEG、PNG、HEIF 在解码过程中按最优采样率下采样，其他格式（含 WebP）先完整解码原图再缩放到期望尺寸；声明和文档都没有规定缩小时用什么插值或是否平均像素
- 〔做法第 1 步〕鸿蒙模拟器上用 1 像素黑白条纹实测：desiredRegion 加缩小的 desiredSize 解 WebP 局部区域时每处只取单个像素（结果全黑或全白），同样缩小 JPEG、整张缩小 WebP 得到平均后的灰色
- 〔做法第 1 步〕同时传 desiredRegion 和 desiredSize 时须用 cropAndScaleStrategy（API 18 起）指定先后，推荐 image.CropAndScaleStrategy.CROP_FIRST（先裁再缩）；区域坐标和大小须在原图范围内、大小为正整数
- 〔做法第 1 步〕声明（import { image } from '@kit.ImageKit'）：ImageSource.getImageInfo(index?: number): Promise<image.ImageInfo>（size.width、size.height 单位 px）；ImageSource.createPixelMap(options?: image.DecodingOptions): Promise<image.PixelMap>；ImageSource.release(): Promise<void>、PixelMap.release(): Promise<void>
- 〔做法第 1 步〕PixelMap.scale(x: number, y: number, level: image.AntiAliasingLevel): Promise<void>（API 12 起）的 x、y 是缩放倍数（缩放后尺寸 ÷ 缩放前尺寸），原地改这个 PixelMap；MEDIUM 是双线性加 Mipmap，文档写它用于缩小图片时能消除大幅缩小时的混叠；level 对 ASTC 格式的 PixelMap 不生效
- 〔做法第 1 步〕安卓 BitmapFactory.Options.inSampleSize 大于 1 时输出宽高约为原图的 1/inSampleSize，小于等于 1 按 1。API 文档写解码器按 2 的幂取最终值、其他值向下取到最近的 2 的幂；解码源码没有这一步取整：BitmapFactory（Android 7.0、16）和区域解码（Android 16）把传入的整数原样交给 Skia，整图解码输出为 原尺寸 ÷ inSampleSize（除不尽时按格式向下或向上取整，可能差 1 px）
- 〔原因 / 做法第 1 步〕安卓 inSampleSize 缩小时（BitmapFactory 与 BitmapRegionDecoder 同一套 Skia 解码，android-16 源码）按格式不同：WebP 由 libwebp 缩放器按面积平均（至少 Android 7.0 起就经 libwebp 缩放）；JPEG 由 libjpeg 直接按 1/2、1/4、1/8 缩（带平均），inSampleSize 是它们的倍数时余下的倍数抽点、不含 2 的因子时整个抽点；PNG 只抽点（按步长取行和像素，不平均）
- 〔原因 / 做法第 2 步〕getImageProperty 读 PropertyKey.ORIENTATION 时以字符串返回描述值："Top-left" 不旋转、"Right-top" 顺时针 90°、"Bottom-right" 180°、"Left-bottom" 顺时针 270°，另有带镜像的 "Left-top" 等；读到未定义值时返回 "Unknown Value <number>"
- 〔做法第 2 步〕安卓 ExifInterface 的整数方向取值：ORIENTATION_NORMAL = 1、ORIENTATION_ROTATE_180 = 3、ORIENTATION_ROTATE_90 = 6、ORIENTATION_ROTATE_270 = 8
