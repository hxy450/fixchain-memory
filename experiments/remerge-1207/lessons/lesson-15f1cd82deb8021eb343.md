<!-- lesson-15f1cd82deb8021eb343 · 由 lesson-8bc258c2833be65f4fcd 那组卡重新归并 · 新建 -->

# 源端启用 RTL 且使用逻辑边距或自动镜像图标时，保留 start/end 并按原图标语义启用镜像

## 何时使用

规格提取与界面实现阶段，把启用 RTL 的 Android 界面迁到 ArkUI，源控件的边距或图标随有效布局方向变化时。

## 适用情境

源应用清单声明 android:supportsRtl="true"，使用点随系统语言切换方向。源有 Compose 的 start/end 内距、Android View 的相对内外边距，或随 RTL 镜像的矢量。目标把逻辑边写死为 left/right，或把需要镜像的图改成没有开启镜像的普通 Image。

## 例外与边界

- 源使用 absolutePadding 或固定左右尺寸时，保留物理边。源图标未启用自动镜像时，保留原朝向。源显式指定了局部布局方向时，以该使用点的实际方向为准，只有随目标系统语言的图标才用 Image.matchTextDirection(true)。
- 源 View 界面未启用 RTL 且实际保持 LTR 时，沿用固定 LTR 的容器契约。

## 原因

start/end 随布局方向换边，left/right 始终指同一物理边。自动镜像是矢量的绘制属性，静态媒体引用本身不会继承它。

## 做法

1. 源清单启用 supportsRtl 且使用点随系统语言时，把方向契约写入规格。看到源 start/end 边距被写成 left/right 就恢复逻辑边，看到 Icons.AutoMirrored 或 autoMirrored=true 被接到不镜像的 Image 就恢复图像镜像。
2. Stage API 12 起，原内距层用 padding({ start: LengthMetrics.vp(n), end: LengthMetrics.vp(m) })，原外距层用 margin 的同形参数，只传源端实际设置的边。资源值用 LengthMetrics.resource，顶底项保留在原层，跟系统方向的控件沿用 Direction.Auto。
3. 跟随系统语言的自动镜像矢量转为静态图源后，在实际承载它的 Image 上调用 matchTextDirection(true)，包括封装图标按钮内部的 Image。保留源图的 LTR 朝向作为素材基准。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台资源和源码 android-36.1，Compose foundation-layout 1.0.0、foundation-layout-android 1.13.1，material-icons-core 1.0.0、material-icons-core-android 1.7.8，ui 1.0.0、ui-android 1.13.1，material3 1.0.0、material3-android 1.4.0-alpha17、1.5.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 例外与边界 / 做法第 1 步〕Android <application> 不写 android:supportsRtl 时默认 false，显式写 true 时声明支持 RTL。未声明支持 RTL 的平台 View 处于兼容模式，相对内边距按 LTR 解析。
- 〔适用情境 / 做法第 1、2 步〕Android View 启用 RTL 且给出相对内距时，XML 的 paddingStart/paddingEnd 或 setPaddingRelative 的 start/end 在 LTR 分别解析为左/右，在 RTL 分别解析为右/左。非兼容模式的 MarginLayoutParams 有 layout_marginStart/layout_marginEnd 等相对外距时，也按该映射解析。
- 〔适用情境 / 例外与边界 / 做法第 1、2 步〕已核的 Compose foundation-layout 1.0.0 与 foundation-layout-android 1.13.1 中，Modifier.padding(start, top, end, bottom) 用相对放置，start/end 随当前 Compose 布局方向换边。Modifier.absolutePadding(left, top, right, bottom) 固定物理左右。
- 〔适用情境 / 例外与边界 / 做法第 1、3 步〕Android ImageView 将有效布局方向传给其 Drawable。平台 VectorDrawable 仅在 autoMirrored 为 true 且 drawable 布局方向为 RTL 时水平镜像。
- 〔适用情境 / 例外与边界 / 做法第 1、3 步〕Compose material-icons-core-android 1.7.8 中，Icons.AutoMirrored 系列的方向性矢量如返回箭头带 ImageVector.autoMirror=true。已核的 Material3 Icon 接收 ImageVector 时交给 rememberVectorPainter，ui-android 1.13.1 的 VectorPainter 只在 autoMirror 为 true 且绘制方向为 LayoutDirection.Rtl 时水平镜像。autoMirror 为 false 时两种方向都按矢量原形绘制。
- 〔原因 / 做法第 2 步〕Stage 从 API 12 支持 CommonMethod.padding(value: Padding | Length | LocalizedPadding): T 和 CommonMethod.margin(value: Margin | Length | LocalizedMargin): T 的本地化入参，start、end、top、bottom 均为可选 LengthMetrics，LocalizedMargin 是 LocalizedPadding 的别名。LTR 时 start/end 是左/右，RTL 时是右/左，顶底不随方向变化。物理左右类型的 left/right 仍指固定边。
- 〔做法第 2 步〕API 12 起，import { LengthMetrics } from '@kit.ArkUI' 提供 static vp(value: number): LengthMetrics 和 static resource(value: Resource): LengthMetrics，分别承载 vp 数值和长度资源。
- 〔例外与边界 / 做法第 2 步〕CommonMethod.direction(value: Direction): T 自 API 7 可用，在支持该属性的组件没有另设 direction 时默认为 Direction.Auto，Auto 跟随系统语言。Direction.Ltr 和 Direction.Rtl 分别显式指定方向。direction 属性在 Column 上不生效。
- 〔原因 / 例外与边界 / 做法第 3 步〕从 API 7 起，ImageAttribute.matchTextDirection(value: boolean): ImageAttribute 为普通 Image 提供系统语言镜像。未设置时默认 false，图片保持原形。true 时 LTR 显示原形，RTL 水平镜像。Image 使用 AnimatedDrawableDescriptor 时该属性不生效。
