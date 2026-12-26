# 用 new Path2D(pathData 字符串) 在 ArkUI Canvas 画矢量时：路径与画布同设 PX，按显示框/viewport 缩放

## 何时使用

界面与公共组件实现阶段，用 Canvas 加 Path2D 自绘 VectorDrawable 或 animated-vector 图标，确定画布单位、路径单位和缩放时

## 适用情境

源 pathData 写在 viewport 坐标里，vector 的 width/height 与布局里 ImageView 的显示框用 dp；目标准备用默认单位的 CanvasRenderingContext2D 加 new Path2D(d) 绘制，或外层用 .scale() 放大固定尺寸的画布。

## 原因

不带单位参数的 Path2D 字符串坐标按 px 解释、默认画布按 vp（HarmonyOS 6.1.0 模拟器实测），混用时图形只有应有大小的约 1/屏幕密度。整体 .scale() 放大画布不会消除这一比例差。

## 做法

1. 画布用 new CanvasRenderingContext2D(settings, LengthMetricsUnit.PX)，路径用 new Path2D(d, LengthMetricsUnit.PX)（带单位的重载 API 12 起），不把默认 vp 画布和不带单位的路径混用。
2. 公共绘制组件接收显示框尺寸（取源布局里该 ImageView 的 dp 尺寸，缺省用 vector 的 width/height），内部按框的 px 尺寸对 viewportWidth/Height 缩放后绘制。
3. 调用处传目标尺寸，不用 .scale() 放大固定尺寸的画布。

## 可选检查

- 检索 new Path2D(，逐个确认所在画布的单位和 viewport 到显示框的缩放；能上机时与源端同一位置截图比图标占框比例。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 官方参考文档（未用平台资源和源码）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕VectorDrawable 的 android:width、android:height 是固有尺寸（通常用 dp）；viewportWidth、viewportHeight 定义画路径的虚拟画布，pathData（格式同 SVG 的 d 属性）的坐标在这个 viewport 空间里
- 〔原因〕LengthMetricsUnit.DEFAULT（值 0）以 vp 为单位，PX（值 1）以 px 为单位；CanvasRenderingContext2D 构造时不传 unit 即 DEFAULT，单位模式构造后不能更改
- 〔原因〕Path2D 带 unit 参数的重载文档写默认值 DEFAULT，moveTo 等路径方法的坐标默认单位写的是 vp；不带 unit 的 constructor(d: string) 的文档和声明都没写字符串里坐标的单位
- 〔原因〕HarmonyOS 6.1.0 上，new Path2D(路径字符串) 不传单位、画在默认单位（vp）的 CanvasRenderingContext2D 上时，字符串坐标按 px 解释，图形只有按 vp 理解时应有大小的约 1/屏幕密度
- 〔做法第 1 步〕new CanvasRenderingContext2D(settings?: RenderingContextSettings, unit?: LengthMetricsUnit) 与 new Path2D(description: string, unit: LengthMetricsUnit) 自 API 12 起、仅 Stage 模型；导入 import { LengthMetricsUnit } from '@kit.ArkUI'
- 〔做法第 1 步〕RenderingContextSettings 的构造参数是 antialias?: boolean；CanvasRenderingContext2D 不传 settings 时不开启抗锯齿
- 〔做法第 2 步〕UIContext.vp2px(value: number): number 把 vp 值换成 px（自 API 12 起，组件内经 this.getUIContext() 取 UIContext）
- 〔做法第 2 步〕CanvasRenderer 的 scale(x: number, y: number) 作用于其后的绘制（声明注释写的是在现有缩放上增加）；save()、restore() 保存和恢复绘制状态，resetTransform() 用单位矩阵重置当前变换
- 〔做法第 2 步〕画已有 Path2D 用 fill(path: Path2D, fillRule?: CanvasFillRule) 或 stroke(path: Path2D)
