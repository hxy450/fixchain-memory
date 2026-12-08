<!-- lesson-5f695c5bebda16a6498a · 由 lesson-08b9064f678f1635e647 那组卡重新归并 · 新建 -->

# 源 painterResource 使用 vector 固有 dp 尺寸时按 XML 宽高设 Image，SVG 导出数值不再除位图密度

## 何时使用

迁移没有显式定宽高的 Android vector 图片或清理按 PNG 密度缩放 SVG 的生成结果时

## 适用情境

源 Compose Image(painterResource(...)) 使用 drawable 中 vector 的固有尺寸，XML 的 android:width/height 以 dp 表达。目标媒体是由该 vector 导出的 SVG，尺寸机械修正把它当位图像素按密度桶再缩小，或只用了 objectFit。

## 例外与边界

- 源显式指定图片槽大小或改变 contentScale 时，保留源约束和图片缩放模式。
- 源是带密度桶的位图时，从位图对应的实际密度计算。只有转换前后尺寸来源确实一致时才把 SVG 根宽高当作源 dp。
- 矢量的 viewportWidth/viewportHeight 用于路径坐标，不替代 android:width/height。

## 原因

矢量的 XML 宽高参与固有尺寸解析，SVG 的 viewport 坐标和程式导出的逻辑尺寸与位图像素密度不是同一个量。objectFit 只决定图片内容在已分配框内怎么缩放。

## 做法

1. 看到源图是未显式定尺寸的 painterResource vector，目标 SVG 出现除以默认 3 倍密度或无尺寸时，从该 vector XML 的 android:width/height 取实际 dp。父约束容纳固有尺寸时直接以这两个数设 Image 的 vp 宽高。
2. 源允许在窄父内容区等比缩小时，以父内容宽为上限也以固有宽为上限。目标可写 .width('100%').constraintSize({ maxWidth: 固有宽 }).aspectRatio(固有宽 / 固有高)，并在源为 Fit 时用 ImageFit.Contain。若父级还限制高度，按宽高两边约束共同算出缩小后的尺寸后再绘制。
3. 自己的批量尺寸核对脚本对 vector 转出的 SVG 比对 XML 的 dp 与产物尺寸，并把缺源或导出值不同的项报告出来。保留资源源型，只有确认是位图像素的资源才进行密度换算。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1；Compose foundation 1.0.0、1.11.1；Compose ui 1.0.0、1.11.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 原因 / 做法第 1、3 步〕Android VectorDrawable 的 android:width/height 解析为图形固有尺寸，getIntrinsicWidth/getIntrinsicHeight 返回按资源密度缩放的像素尺寸。XML 中带 dp 的原始宽高是逻辑尺寸。viewportWidth/viewportHeight 是矢量路径使用的坐标范围。
- 〔适用情境 / 做法第 1、2 步〕Compose painterResource 读取 vector 资源会返回带矢量固有尺寸的 Painter。Image 根据 Painter 固有尺寸和传入约束测量，没有另设 contentScale 时按 ContentScale.Fit 在可用框内缩放。
- 〔做法第 1、2 步〕ArkUI 全局声明 CommonMethod.width(value: Length): T、height(value: Length): T 和 constraintSize(value: ConstraintSizeOptions): T 从 API 7 提供。给图片框传数值时为 vp，100% 宽取父级宽度基准，maxWidth 限制布局时允许的最大宽度。
- 〔原因 / 例外与边界 / 做法第 2 步〕ArkUI 全局声明 CommonMethod.aspectRatio(value: number): T 从 API 7 以宽高比约束尺寸，父内容区及 maxWidth/maxHeight 优先。ImageAttribute.objectFit(value: ImageFit): ImageAttribute 自 API 7 设置图片的框内缩放，Contain 保持宽高比且完整显示，未设时 Image 默认 Cover。
