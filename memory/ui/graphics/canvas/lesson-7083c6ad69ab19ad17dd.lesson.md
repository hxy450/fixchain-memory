# 按 Android px 公式移植自绘 View 时先定画布上下文单位：用 LengthMetricsUnit.PX 构造，让字号、测宽、几何与触点同域，dp 常量与 vp 输入在边界换算

ID：`lesson-7083c6ad69ab19ad17dd` · 版本：7

[本主题](index.md)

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

## 来源（按需复核）

- [case-0543bbad1d6bc5c2cfde](../../../../store/cases/case-0543bbad1d6bc5c2cfde/1f117a56133a182f108d93493ca4895285b93999a6ce91a2784894404cf38e18.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:5
  卡片版本：`1f117a56133a182f108d93493ca4895285b93999a6ce91a2784894404cf38e18`
- [case-57f4bba7252f6a5ba3c7](../../../../store/cases/case-57f4bba7252f6a5ba3c7/1a93f58896555c5a37dbc4ce53ce84f977975d1bd94e0ca469ee5cd4d7a6da8f.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`1a93f58896555c5a37dbc4ce53ce84f977975d1bd94e0ca469ee5cd4d7a6da8f`
- [case-86f59bc73c08b834ff40](../../../../store/cases/case-86f59bc73c08b834ff40/52234d302cff159b8be9ad623f34c316c6eef1f0e3c2f2428c89868905ad53b5.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:6
  卡片版本：`52234d302cff159b8be9ad623f34c316c6eef1f0e3c2f2428c89868905ad53b5`
- [case-bd9a84dbd913f1138289](../../../../store/cases/case-bd9a84dbd913f1138289/f73c2c28e98f99f6202ddd64f584a814b67c02cbba123478615119793eda8085.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`f73c2c28e98f99f6202ddd64f584a814b67c02cbba123478615119793eda8085`
- [case-caa0a4c6289286b0e6ba](../../../../store/cases/case-caa0a4c6289286b0e6ba/940cfcf14dd8d3c4ca63df699d25bc146a30ac39369301844230a132c382f6f2.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`940cfcf14dd8d3c4ca63df699d25bc146a30ac39369301844230a132c382f6f2`
