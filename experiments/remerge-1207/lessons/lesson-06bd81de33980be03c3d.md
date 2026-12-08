<!-- lesson-06bd81de33980be03c3d · 由 lesson-bc5b8558ab086168b462 那组卡重新归并 · 新建 -->

# 带 padding 的 ImageView 图源换成实心形状时，分别保留原内容框、外框与点击区

## 何时使用

源 ImageView 有明确宽高和 padding，可见图源落在内容框里，目标用纯色圆垫或矩形承接却把形状画成整个 View 大小。

## 适用情境

源图常与前景图标、进度环或手势区域共用同一外框，View 另有 margin。目标形状既可能是内层装饰，也可能放在平级定位槽。

## 例外与边界

- 源图是背景 drawable（android:background）时读取其实际边界和 drawable inset，不能从 ImageView 的 src 内容框推导背景尺寸。源图具有需要保真的路径、缩放裁切或透明图案时保留图源及其缩放方式。

## 原因

ImageView 的 padding 位于其外框内，src 图在扣去内距的区域完成缩放和定位。把整个外框当作纯色图形的绘制区域，会扩大实绘内容并破坏与前景装饰的相对位置。

## 做法

1. 识别定尺寸、带 padding 的 ImageView，其 src 在内容框内填充可见轮廓，而目标纯色形状直接取了 View 外宽高。把源外框和扣完四侧 padding 的绘制框分别写出来。
2. 原点击区、居中叠层和进度环留在源尺寸外框。内容框大小按原宽高分别减两侧 padding，形状偏移按原左上 padding，圆垫按扣减后的圆直径画。用原尺寸容器装饰其内部，或只对单独摆放的装饰层把 padding 并进同侧 margin，保留其外侧兄弟和命中区域。
3. 源端使用不对称 padding 时，按四边分别布置绘制框；图源按比例适配且未占满内容框时，保留其实际绘制大小和偏移。

## 可选检查

- 检查圆垫与叠加进度环的中心、装饰外缘和可点区域的边界。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 原因 / 做法第 1、2、3 步〕ImageView.configureBounds 用 View 宽高减各轴两侧 padding 得到 src 内容框，onDraw 把该图源坐标系平移到左上 padding；FIT_XY 或无固有尺寸的图源填满内容框，其余比例和定位由 ScaleType 决定。
- 〔例外与边界〕没有另加 drawable 自身 inset 时，View 背景 drawable 的 bounds 由整个 View 宽高设定，与 ImageView 为 src 计算的内容框不同。
- 〔做法第 2、3 步〕ArkUI 的 padding(value: Padding | Length | LocalizedPadding): T 与 margin(value: Margin | Length | LocalizedMargin): T 自 API 7 起分别控制内容到边框的间距、组件外侧占位，结构体参数可分别设置四边。
- 〔做法第 2 步〕CommonMethod.borderRadius(value: Length | BorderRadiuses | LocalizedBorderRadiuses): T 自 API 7 起控制圆角，数值单位 vp；等宽高的圆垫用边长一半的统一半径。
