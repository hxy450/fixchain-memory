# 自绘播放 animated-vector 时：数据结构按底图 vector 的完整节点树定，静态颜色、透明度、描边和组变换都要带

ID：`lesson-85eec6c6928da8ad92aa` · 版本：2

[本主题](index.md)

## 何时使用

实现阶段为需要 Canvas 自绘播放的 animated-vector 定义数据接口、分派数据转写与播放组件时

## 适用情境

底图 vector 带分组变换（translate、scale、rotate、pivot）和路径级静态 fillColor、fillAlpha、strokeColor、strokeWidth 等，animator 只改其中一部分属性；接口定义、数据转写、播放实现可能分给不同执行者。

## 原因

接口只收路径 d 串和关键帧时，不被动画改写的静态属性无处可放，播放端再用黑色、不透明补缺省：本应透明的路径露出，整图被涂成同一色，丢了组变换的图形错位。

## 做法

1. 定接口前清点底图：group 层级及 translate/scale/rotate/pivot，每条 path 的 fillColor、strokeColor、fillAlpha、strokeAlpha、strokeWidth、线帽线角、strokeMiterLimit、fillType、trimPathStart/End/Offset，vector 根节点的 alpha、autoMirrored，以及 tint、clip-path、渐变；接口按“完整节点树＋animator 列表”定，不按关键帧用到的属性定。
2. 转写时接口装不下源 XML 的静态属性就扩接口或在回执里报缺；写“由另一份静态 SVG 承接”之前先确认播放组件确实读那份产物。
3. 播放时没有关键帧的属性取源静态值（源 XML 本来就没写的，转写时按 VectorDrawable 缺省填进数据、不算缺：fillColor 没写就不填充，strokeColor 没写就不描边，fillAlpha 和 strokeAlpha 是 1，strokeWidth 是 0，组的 scaleX 和 scaleY 是 1，组的旋转、pivot、平移是 0），数据里没有就报缺，不用黑色、透明度 1 顶替；组上的动画只作用于该组内的路径。

## 可选检查

- 用带 fillAlpha=0 静态路径的图标和带组内平移的图标对照首帧。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-9fb23bc32f246ad91394](../../../store/cases/case-9fb23bc32f246ad91394/48625c41cfbbe23a209e95d34e2980987753640258ff95eea7afd72ed64ee7da.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`48625c41cfbbe23a209e95d34e2980987753640258ff95eea7afd72ed64ee7da`
