# 源端代码给 setMargins、setPadding 或 LayoutParams 传整数时按 px 写，不当 vp

## 何时使用

界面实现阶段，把代码里动态设置的间距与尺寸落成 ArkUI 数值时

## 适用情境

源端适配器或视图代码调 setMargins、setPadding 或给 LayoutParams 赋整数，数值没有经过 dp 换算。

## 原因

这些接口按像素解释整数；ArkUI 裸数字是 vp，照抄会放大约一个屏幕密度倍数。

## 做法

1. 未经换算的整数写成 'Npx' 或经 px2vp；布局与资源里的 dp，以及代码里由 dp 换算、或用 getDimensionPixelSize 读 dp 资源得到的值，按原始 dp 数写（读以 px 定义的资源得到的是原像素值，按像素写）。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 框架源码 android16-release（AOSP）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕View.setPadding(left, top, right, bottom) 和 setPaddingRelative 的四个 int 参数单位是像素
- 〔适用情境〕ViewGroup.MarginLayoutParams.setMargins(left, top, right, bottom) 设的外边距单位是像素
- 〔适用情境〕ViewGroup.LayoutParams 的 width、height（含各容器子类构造器里的宽高参数）是像素值，或常量 MATCH_PARENT（旧名 FILL_PARENT，值 -1）、WRAP_CONTENT（值 -2）；这两个负数表示铺满父容器、随内容，不是尺寸
- 〔做法第 1 步〕Resources.getDimension 返回按当前密度换算好的像素（float），getDimensionPixelOffset 截断成整数像素，getDimensionPixelSize 四舍五入、非零值的绝对值至少 1 像素；三者读 dp 资源得到的都是 dp 值乘密度，读以 px 定义的资源得到原像素值
- 〔适用情境〕TextView.setTextSize(float) 的单位是 sp，不是像素；两参数形式 setTextSize(unit, size) 按第一个参数给的单位解释
- 〔适用情境〕TextView 的 setWidth、setMinWidth 这类 int 参数单位是像素
- 〔原因〕ArkUI 的 Length：number 和不带单位的字符串按 vp，带单位的字符串（如 '8px'）按所写单位；margin、padding、宽高接收 Length 时同理
- 〔原因〕ArkUI 的 px 是屏幕物理像素，vp 按屏幕像素密度换算成物理像素，两者的比值随设备密度而变
- 〔原因〕左外边距写裸数字 8 时按 vp 解释，设备上比源端同一整数 8（px）的缩进明显多出一截，约 28px 对 8px
- 〔做法第 1 步〕像素转 vp 用 UIContext 的 px2vp(value: number): number（this.getUIContext().px2vp(8)，自 API version 12）；全局 px2vp 自 API version 18 起废弃
