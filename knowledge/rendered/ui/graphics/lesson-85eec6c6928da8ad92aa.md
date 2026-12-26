# 自绘播放 animated-vector 时：数据结构按底图 vector 的完整节点树定，静态颜色、透明度、描边和组变换都要带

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 平台资源 android-36；安卓官方参考文档。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1 步〕VectorDrawable 的根节点：width、height 是固有尺寸，viewportWidth、viewportHeight 是路径和组变换所用的坐标系；alpha 缺省 1，tint 缺省没有、tintMode 缺省 src_in，autoMirrored 缺省 false（为 true 时 RTL 布局下镜像）
- 〔做法第 1、3 步〕<group> 的变换按 缩放 → 旋转 → 平移 的次序作用在 viewport 坐标上，pivotX、pivotY 是缩放和旋转的中心；缺省 rotation 0、pivot (0,0)、scaleX 和 scaleY 1、translate 0；group 可以嵌套子 group
- 〔做法第 1、3 步〕<path> 没写 fillColor 时不填充，没写 strokeColor 时不描边；缺省 strokeWidth 0、fillAlpha 1、strokeAlpha 1、strokeLineCap butt、strokeLineJoin miter、strokeMiterLimit 4、trimPathStart 0、trimPathEnd 1、trimPathOffset 0；fillType（SDK 24 起）缺省 nonZero，另一值 evenOdd
- 〔做法第 1 步〕VectorDrawable 的 <clip-path> 只裁剪所在的 group 及其子节点
- 〔做法第 3 步〕fillColor、strokeColor 这类属性被动画改写时，动画给的值覆盖 XML 里写的静态值
- 〔做法第 2、3 步〕安卓十六进制颜色的透明度在前（#AARRGGBB）：#00ffffff 是全透明的白色。代码里的 Color.parseColor 支持 #RRGGBB、#AARRGGBB（另认一些颜色名）；XML 资源里还可以写 #RGB 简写（平台资源里有 #fff、#ddd）
- 〔做法第 2、3 步〕ArkUI 的颜色字符串支持 '#aarrggbb'（透明度在前）；颜色写成 number 时按数值大小判断是 rgb 还是 argb，0x00ffffff 会按 rgb 解析成不透明白色
- 〔做法第 2、3 步〕CanvasRenderingContext2D 的 fillStyle、strokeStyle 类型是 string | number | CanvasGradient | CanvasPattern（不接收 Resource），两者缺省都是 '#000000'（黑色）；异常值设置无效；用 number 赋色时不支持设置全透明色
- 〔做法第 3 步〕Canvas 绘图状态缺省：globalAlpha 1.0（填充和描边共用这一个值）、lineWidth 1vp（设 0 或负数按缺省值处理）、lineCap 'butt'、lineJoin 'miter'、miterLimit 10（安卓 vector 的缺省是 4）
- 〔做法第 1、3 步〕Canvas 画路径用 new Path2D(d: string)（SVG 路径字符串，API 8 起；API 12 起可加第二个参数 LengthMetricsUnit），再调 fill(path: Path2D, fillRule?: CanvasFillRule)、stroke(path: Path2D)、clip(path: Path2D, fillRule?: CanvasFillRule)；fillRule 缺省 "nonzero"，另一值 "evenodd"
- 〔做法第 3 步〕Canvas 的 translate(x, y)（默认单位 vp）移动当前坐标系原点，rotate(angle) 按弧度顺时针旋转当前坐标轴，scale(x, y) 缩放后续绘制：依次调 translate、rotate、scale 后画出的点，相当于先缩放、再旋转、最后平移
- 〔做法第 3 步〕Canvas 的 save() 把当前绘图状态压栈，restore() 弹出并恢复属性、剪切路径和变换矩阵；restore() 多于 save() 时不做任何改变
