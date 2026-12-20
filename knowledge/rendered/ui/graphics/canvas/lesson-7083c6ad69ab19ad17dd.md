# 按 Android px 公式移植自绘 View 时先定画布上下文单位：用 LengthMetricsUnit.PX 构造，让字号、测宽、几何与触点同域，dp 常量与 vp 输入在边界换算

## 何时使用

规格提取与渲染实现阶段，创建 CanvasRenderingContext2D，并为字体串、measureText、几何公式、触点坐标、窗口避让值和 dp 常量确定单位域时

## 适用情境

源端是 Android 自定义 View：onSizeChanged 给出 int px 尺寸，Paint.setTextSize/measureText 在 px 域推导字号与派生间距，drawable 圆角等常量以 dp 声明，位图资源的固有尺寸（getIntrinsicWidth/Height）也作为 px 量进入格宽、边界等公式；目标用 ArkUI Canvas 逐式移植，规格或已有代码对画布单位的表述不一致（字体串写 px、映射写 vp、触点写 px 域）。 也包括源端 ImageView/ScalingImageView 以 ScaleType.MATRIX 把位图矩形 (0,0,w,h) 映射到视图，目标在默认 vp 的 Canvas 上用 transform/scale 复现这一像素域矩阵再 drawImage PixelMap。 也包括源端经平台无关的画布接口在逻辑单位里计算字号与几何（如按画布高度取 min(14, h×0.06)），安卓适配层再按密度换算；目标在默认 vp 上下文沿用同一公式，字体串却拼了 px 后缀。

## 原因

CanvasRenderingContext2D 默认按 vp 解释坐标与尺寸参数（字号按字体串里写明的 px 或 vp 后缀解释，未设 font 时默认 14px），要在 px 域运算须在构造时传入 LengthMetricsUnit.PX。单位没定下来时，各写者按各自理解混用：px 字号被当成 vp 放大、measureText 结果偏小、已 vp2px 的触点与 vp 几何比较而点不中。多数写法一致不能代替对构造签名的核对。 源字号若是 sp，还含系统字体缩放，只乘密度或写固定 px 都会偏；三参数 drawImage 按图片像素数以物理像素绘制，与按 vp 写的矩阵混用时图像按密度缩小。

## 做法

1. 按源端运算域选择构造：源公式在 int px 上推导时用 new CanvasRenderingContext2D(settings, LengthMetricsUnit.PX)，再逐式移植布局函数；保留默认 vp 时，整套公式都按 vp 推导，不混用。
2. 选定域后逐项换算跨域输入：字体串后缀与上下文单位一致；TouchObject.x/y 等 vp 量、窗口避让值（getWindowAvoidArea 等窗口接口给的是 px，经 px2vp 写入窗口模型后才是 vp）按域决定是否换算；来自 drawable 或 dimens 的 dp 常量（圆角、描边）在 px 域用 uiContext.vp2px 换算。位图固有尺寸（Drawable.getIntrinsicWidth/Height）是从资源所在密度目录缩放到设备密度后的 px，不是解码像素：目标只保留某一密度目录的位图时，按 Android Bitmap.scaleFromDensity 的整数式 (px×设备dpi + 目录dpi/2) / 目录dpi 换算后再进公式（设备 dpi = vp2px(160)；目录 dpi：mdpi 160、hdpi 240、xhdpi 320、xxhdpi 480、xxxhdpi 640）。源端位图放在不带密度限定的 drawable 目录时，目录 dpi 按 160 算；放在 drawable-nodpi 时不缩放，固有尺寸就是解码像素，不套这个换算式。
3. 字号与位图绘制尺寸同样按域换算：字体串的 px 后缀按物理像素解释（默认 vp 上下文中也是如此，固定写 'Npx' 会随密度变小）；源字号是 sp（N×scaledDensity）时还含系统字体缩放，用 fp2px(N) 得到物理像素再以 px 后缀写入，不只乘密度（fp2px 只有在应用 configuration 的 fontSizeScale 配为 followSystem 时才随系统字体设置变，缺省的 nonFollowSystem 不跟随），并保留源 Typeface 的粗细。三参数 drawImage(pm, x, y) 按 PixelMap 像素数以物理像素绘制；与按 vp 计算的变换矩阵或目标矩形同用时，改用五参数 drawImage(pm, x, y, w, h)，w、h 取与矩阵源矩形同一组数值（如都取 getImageInfoSync().size）。
4. 规格提取时只写一份画布单位契约：上下文构造参数，以及字体串（含 sp 字号的换算）、measureText、ctx.width、触点、避让值、dp 常量、位图固有尺寸（连同其来源密度目录）和 drawImage 绘制尺寸各自的单位，各 feature 映射引用同一表述。

## 可选检查

- 单位仍有疑问时，在目标设备打印一次 ctx.width 与组件尺寸、同字号的 measureText 结果，对照源端 px 值确认所在域。

来源支持：5 张卡 · 已知 4 次迁移（部分未记录） · 已知 4 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 android-37.0 的平台资源；android-36.1 的源码与 api-versions.xml；AOSP frameworks/base 的 android-13.0.0_r84、14.0.0_r1、14.0.0_r75、15.0.0_r1、15.0.0_r36、16.0.0_r4（TypedValue、FontScaleConverterFactory）；ScalingImageView 1.4.3（官方仓库 tag 1.4.3 的源码）；另比对 AOSP 17.0.0_r2 的 FontScaleConverterFactory、TypedValue、ResourcesImpl 与 14.0.0_r1 的 TypedValue、ResourcesImpl。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕CanvasRenderingContext2D 从 API 12 起可在构造时传 unit：LengthMetricsUnit.DEFAULT（vp）或 LengthMetricsUnit.PX；不传或只传 settings 时按 DEFAULT 即 vp，单位模式构造后不能再改
- 〔原因 / 做法第 4 步〕CanvasRenderingContext2D 的 width、height 是只读的组件宽高，默认单位 vp
- 〔原因 / 做法第 3 步〕画布的 font 串语法是 'font-style font-weight font-size font-family'，font-size 单位支持 px、vp，必须写单位；没设 font 时为 'normal normal 14px sans-serif'；font、fillStyle 等是只写属性，读取返回 undefined
- 〔做法第 3 步〕ArkUI 像素单位：px 是屏幕物理像素；vp 与 px 的比例取决于屏幕像素密度，数值不带单位时默认 vp；fp 与 vp 类似，另外随系统字体大小设置变化
- 〔做法第 3 步〕应用 app.json5 的 configuration 里 fontSizeScale 取 followSystem 时应用字号跟随系统，取 nonFollowSystem 时不跟随；不写时为 nonFollowSystem
- 〔适用情境 / 做法第 3 步〕安卓 Paint.setTextSize 的参数按像素解释；DisplayMetrics.scaledDensity 和 density 相同，但会按用户的字体大小偏好调整（ResourcesImpl 里取 density × Configuration.fontScale），所以 N × scaledDensity 是按系统字体缩放线性放大后的像素值。scaledDensity 自 API 34 起标为弃用：Android 14 起，fontScale 达到门槛时 TypedValue.applyDimension 把 sp 经 fontScaleConverter 非线性换算，结果一般不等于 N × scaledDensity，大字号增幅被压小（如 Android 14 最后发布标签及以后 fontScale 1.1 时 30sp 换成 30dp，线性是 33dp）。门槛是最小一档曲线的 fontScale 减一个余量：Android 15 起到 Android 17（17.0.0_r2）为 1.04（最小档 1.05 减 0.01），Android 14 的最后发布标签为 1.08（最小档 1.1 减 0.02；14 的首个标签 r1 为 1.13）。fontScale 低于门槛时，以及 Android 13 及以前的系统上，sp 都按 N × scaledDensity 线性换算
- 〔适用情境〕ImageView 的 scaleType 为 MATRIX、drawable 固有宽高都大于 0 时，configureBounds 把 drawable 的 bounds 设为 (0, 0, getIntrinsicWidth(), getIntrinsicHeight())，绘制时先平移 paddingLeft、paddingTop（cropToPadding 为 true 时先裁到去掉 padding 的区域），再原样 concat setImageMatrix 设的矩阵（单位矩阵时不变换）；drawable 固有宽或高 ≤ 0（没有固有尺寸）或 scaleType 为 FIT_XY 时，bounds 铺满视图去掉 padding 的区域、不用矩阵，其中固有宽或高恰为 0 时 onDraw 直接不画
- 〔适用情境〕ScalingImageView（markusfisch，1.4.3）继承 ImageView，初始化时把父类 scaleType 设为 MATRIX，但它覆写的 getScaleType() 返回自己记的缩放方式（缺省 CENTER_INSIDE；setScaleType 只接受 CENTER、CENTER_CROP、CENTER_INSIDE，其他值抛 UnsupportedOperationException）。布局 XML 写的 android:scaleType 在父类构造时就经这个覆写的 setScaleType 校验（不支持的值同样抛异常），但子类字段初值随后把缩放方式重置为 CENTER_INSIDE，只有构造完成后调 setScaleType 才改得了。布局变化时把 onLayout 收到的 left、top、right、bottom（父容器坐标系里的位置，不是以视图左上角为原点）设为 bounds；每次布局都调 centerRemap：首次布局、图没放大到超出 bounds、旋转角或固有宽高比变了时，按这个缩放方式把图居中放进 bounds 重算矩阵，否则按新旧固有尺寸之比调整矩阵、保持原来的显示区域；私有的 getDrawableRect() 返回 (0, 0, drawable.getIntrinsicWidth(), drawable.getIntrinsicHeight())（没有 drawable 时宽高为 0），getMappedRect() 用它的 transformMatrix 映射这个矩形；外部调 setImageMatrix(m) 时，restrictTranslation 为 true（缺省）会先调整平移：图比 bounds 大的方向不留空边，小的方向居中；各种变换最终都经 super.setImageMatrix(transformMatrix) 交给 ImageView
- 〔适用情境 / 做法第 3 步〕CanvasRenderer.transform(a: number, b: number, c: number, d: number, e: number, f: number): void 把之后绘制的点按 x' = a·x + c·y + e、y' = b·x + d·y + f 变换，平移量 e、f 默认单位 vp，a–d 是倍数；scale(x: number, y: number): void 按倍数缩放；三参数 drawImage(image: ImageBitmap | PixelMap, dx: number, dy: number) 只给左上角位置（默认单位 vp），声明和文档都没写不给 dw、dh 时按什么尺寸绘制
- 〔适用情境 / 做法第 3 步〕九参数 drawImage(image, sx, sy, sw, sh, dx, dy, dw, dh)：image 为 PixelMap 时源矩形 sx、sy、sw、sh 在 API 18 之前默认单位 px、API 18 起默认 vp，image 为 ImageBitmap 时一律 vp；目标矩形 dx、dy、dw、dh 默认 vp。五参数 drawImage(image, dx, dy, dw, dh) 把整张图拉伸或压缩到目标矩形，dw、dh 默认 vp
- 〔适用情境 / 做法第 3 步〕PixelMap.getImageInfoSync(): ImageInfo（API 12）同步返回图像信息；ImageInfo.size 的 width、height 单位 px，取正整数
- 〔适用情境〕默认 vp 的 CanvasRenderingContext2D 上，先用 transform 或 scale 设一个把 (0, 0, PixelMap 像素宽, 像素高) 映射到视图 vp 矩形的矩阵，再调三参数 drawImage(pixelMap, 0, 0) 时，图像只占映射矩形的 1/屏幕密度（3.5 倍密度设备上约 1/3.5），缩在映射矩形左上角
- 〔原因〕上下文保持默认 vp 时，font 串里写的 px 字号按物理像素绘制，按 px 域公式推出的字号在 3.5 倍密度设备上 measureText 结果偏小约 3.5 倍
- 〔原因 / 做法第 2 步〕TouchObject 的 x、y 是触点在响应组件坐标系中的坐标，单位 vp
- 〔原因〕已经 vp2px 换成 px 的触点和按 vp 算出的几何比较时，图标点不中
- 〔做法第 2 步〕窗口接口返回的 Rect（如避让区域里的矩形）left、top、width、height 单位都是 px
- 〔做法第 2 步〕安卓 shape drawable 的 <corners> 里 radius 和 topLeftRadius、topRightRadius、bottomLeftRadius、bottomRightRadius 都是 dimension 格式（值带单位，如 dp、px）；GradientDrawable 解析时用 getDimensionPixelSize 换成当前设备密度下的整数像素，没写的单角取 radius 的值
- 〔做法第 2 步〕安卓 BitmapDrawable 的固有宽高取 bitmap.getScaledWidth/Height(设备 dpi)，即把位图从它记的密度换算到设备密度后的像素数，不是图片文件里的原始像素数。资源位图在 android-36.1 里经 ImageDecoder 解码：目录 dpi 高于设备 dpi 时解码就缩小，宽高为 (int)(原像素 × 设备dpi/目录dpi + 0.5)，位图密度记为设备 dpi；目录 dpi 低于设备 dpi 且 targetSdk ≥ 28 时按原像素解码、位图密度记为目录 dpi，放大由 getScaledWidth 按 scaleFromDensity 的整数式算（targetSdk < 28 时放大也在解码时做）；drawable-nodpi 的位图密度为 DENSITY_NONE，固有尺寸就是原像素
- 〔做法第 2 步〕安卓 Bitmap.scaleFromDensity(size, sdensity, tdensity) 按整数式 ((size × tdensity) + (sdensity >> 1)) / sdensity 换算，两个密度相同或任一为 DENSITY_NONE 时原样返回
- 〔做法第 2 步〕安卓密度目录对应的 dpi：ldpi 120（DENSITY_LOW）、mdpi 160（DENSITY_MEDIUM）、tvdpi 213（DENSITY_TV）、hdpi 240（DENSITY_HIGH）、xhdpi 320（DENSITY_XHIGH）、xxhdpi 480（DENSITY_XXHIGH）、xxxhdpi 640（DENSITY_XXXHIGH）；其他数值的目录写成 <N>dpi；不带密度限定的目录按 DENSITY_DEFAULT 即 160 算，nodpi 目录不缩放
- 〔做法第 3 步〕CanvasRenderer.drawImage 的五参数形式按 dw、dh 缩放到目标矩形绘制；三参数形式 drawImage(image, dx, dy) 不给绘制尺寸
- 〔原因 / 做法第 3 步〕三参数 drawImage(pm, x, y) 按 PixelMap 的像素尺寸以物理像素绘制，在默认 vp 上下文里和按 vp 算的变换矩阵同用时图像按密度缩小、位置错开
