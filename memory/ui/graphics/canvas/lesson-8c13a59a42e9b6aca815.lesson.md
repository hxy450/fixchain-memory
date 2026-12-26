# 用 new Path2D(pathData 字符串) 在 ArkUI Canvas 画矢量时：路径与画布同设 PX，按显示框/viewport 缩放

ID：`lesson-8c13a59a42e9b6aca815` · 版本：1

[本主题](index.md)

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

## 来源（按需复核）

- [case-631323aa3f296f36ec82](../../../../store/cases/case-631323aa3f296f36ec82/0a8a4128cfd2fd62f54fbfa16906bdd5d8f8a39118c6df03c2347420e1c545cd.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`0a8a4128cfd2fd62f54fbfa16906bdd5d8f8a39118c6df03c2347420e1c545cd`
