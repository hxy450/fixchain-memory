<!-- lesson-6a8736e55fd8fcaaf090 · 由 lesson-75f4743dff663f50966b 那组卡重新归并 · 新建 -->

# 源 ImageView 按内容定尺寸或 TextView 挂复合图时，目标 Image 按有效 drawable 的固有宽高落值

## 何时使用

为 Android 随图定尺寸的按钮图标、文本附图或小插图确定 ArkUI Image 的显示尺寸时。

## 适用情境

源 ImageView 的一轴或双轴按内容定尺寸，或 TextView 的 XML 用 drawableLeft/Right/Top/Bottom/Start/End。目标已找到源图，却依据图标惯例补统一宽高，或把源矢量图换作近似字符。

## 例外与边界

- 源布局有固定轴、最小尺寸、临界约束或 adjustViewBounds 时，显式落实这些测量规则；代码提供 drawable bounds 时，按调用边界取值。
- 源位图使用 nodpi 时按实际设备 px 对应的逻辑尺寸处理；只有来源带可缩放密度时才套密度桶公式。

## 原因

固有尺寸来自实际选中的位图密度和像素，或矢量图的外部尺寸。猜测图标宽高会同时改变绘制比例、文字旁留白和行内空间。

## 做法

1. 识别按内容测量的 ImageView、XML 复合图或以固有 bounds 绑定的 drawable。目标已有正确的显式轴或调用方边界时保留，尺寸靠估算时用当前配置实际取用的 drawable 计算。
2. 普通密度位图分别用宽、高 px × 160 ÷ 源桶 dpi 得到逻辑尺寸，目标 Image 按这两个数填 vp，源控件额外 padding 和点击盒另设。已经受父约束缩放且源是 FIT_CENTER 时，在量得的有限盒内用 ImageFit.Contain。
3. 拆成 Image 与 Text 时保持复合图实际所在的一边和 drawablePadding。源用 start/end 且支持布局方向切换时，让同一对逻辑边跟随 RTL。
4. 静态 vector 转为 SVG 时，viewBox 取 viewportWidth/Height，路径按原坐标演算，目标 Image 显示宽高取源 vector 的 width/height 或控件显式尺寸；保留源图所在的热区。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 做法第 1、2 步〕未设 adjustViewBounds 的 ImageView 在 wrap_content 测量时，以 drawable 固有宽高加内边距为期望值，应用最小尺寸和每轴 MeasureSpec 约束；固定尺寸和实际约束更小时会覆盖固有值。
- 〔适用情境 / 做法第 1、3 步〕TextView 初始化时，XML drawableLeft、Top、Right、Bottom 写入固有边界，drawableStart、End 也以固有宽高设 bounds；代码调用 setCompoundDrawables 或 setCompoundDrawablesRelative 时则使用调用方已设的 bounds。
- 〔原因 / 做法第 2 步〕Android 可缩放密度位图的源桶为 ldpi 120、mdpi 160、hdpi 240、xhdpi 320、xxhdpi 480、xxxhdpi 640 dpi；无显式密度的 drawable 位图按 mdpi，drawable-nodpi 不按设备密度预缩放。普通匹配桶的设计 dp 尺寸为原图 px × 160 / 源桶 dpi，转到实际设备 px 时可能取整。
- 〔例外与边界 / 做法第 3、4 步〕Android TextView 在当前方向的复合图使用 drawablePadding 与文本分开。XML 中使用逻辑 drawableStart 或 End 时，实际边由 RTL 支持和布局方向决定；应用在 RTL 兼容模式下可用相对图填补未设的绝对边。
- 〔做法第 4 步〕VectorDrawable 的 android:width、android:height 决定固有尺寸，viewportWidth、viewportHeight 决定路径坐标系，两对数值可以不同。
- 〔做法第 2、4 步〕ArkUI Image 自 API 7 支持 Image(src: PixelMap | ResourceStr | DrawableDescriptor): ImageAttribute，其通用 width(value: Length): T 和 height(value: Length): T 可给出有限显示盒，裸数字宽高以 vp 计；Image 资源源参数可接收媒体资源，支持 SVG。
- 〔例外与边界 / 做法第 2 步〕Image 的 objectFit(value: ImageFit): ImageAttribute 自 API 7 提供；已有有限图盒时，ImageFit.Contain 保持比例并使全图可见，未另设 objectFit 时使用 ImageFit.Cover。
