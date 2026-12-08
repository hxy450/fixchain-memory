<!-- lesson-ccabd38dea2966b49c7e · 由 lesson-0e1c846868f2683cc280 那组卡重新归并 · 新建 -->

# 源端启用 RTL 且使用 start/end 或自动镜像图标时，保留逻辑边距和控件图形方向

## 何时使用

源 Android 应用支持 RTL，源边距使用逻辑起止或图标标记了自动镜像，而目标把它们写成物理左右和不镜像图片时。

## 适用情境

Compose Modifier.padding(start/end) 与支持 RTL 的 View paddingStart/End、layout_marginStart/End 随布局方向解析。Icons.AutoMirrored 或 android:autoMirrored 的方向语义在图标转换成普通图片时需要显式承接。

## 例外与边界

- 源边距本来使用 absolutePadding 或 android:paddingLeft/Right 等物理方向时保留物理值。
- 源应用未声明 supportsRtl 且实际按 LTR 布局时保留该契约，容器行为按库中固定 LTR 的经验处理。
- 源图形固定、已由资源分方向提供或已在代码中镜像时，按源已用的方向选择机制，避免镜像两次。

## 原因

物理 left/right 只会在一侧保留空白，普通图片也不会继承 Android 向量的自动镜像语义，因此 LTR 截图可相同而 RTL 的间距和箭头方向出错。

## 做法

1. 源端 supportsRtl=true 且使用 start/end、Icons.AutoMirrored 或 autoMirrored 的位置，规格记下随方向变化的契约。目标若写成 left/right 或普通 Image，分别恢复逻辑边距与图标镜像。
2. 将源逻辑内距、外距分别写成 padding 或 margin 的 start/end，数字用 LengthMetrics.vp，随配置变化的大小用 LengthMetrics.resource。源逻辑 padding 仍放在其内容层，外距仍放在原子项的外侧。
3. 常规静态 Image 以系统语言为方向来源时，对源会镜像的图标用 matchTextDirection(true)，复用按钮的镜像开关时让它落实到实际 Image。源按应用内独立方向或专用变体选图时，沿该方向选择对应资源。
4. 在 LTR 与 RTL 各核同一行的留白边和导航图标，再核组件中原本保持物理方向的边与图标。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 android-36.1 框架源码；Compose foundation-layout 1.0.0/1.7.8/1.13.1、material-icons-core 1.0.0/1.7.8（Google Maven）。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 做法第 1、2 步〕Android View 在支持 RTL 的应用中按实际布局方向解析 paddingStart 和 paddingEnd，ViewGroup.MarginLayoutParams 用方向解析 layout_marginStart 和 layout_marginEnd；RTL 兼容模式下相对内距回到固定左右语义。
- 〔例外与边界 / 做法第 1、2 步〕Compose foundation-layout 的 Modifier.padding(start, top, end, bottom) 以 placeRelative 保留逻辑方向，Modifier.absolutePadding(left, top, right, bottom) 走物理放置；在 1.0.0、1.7.8 和 1.13.1 的 Padding.kt 一致。
- 〔适用情境 / 做法第 1、3 步〕Compose material-icons-core 1.7.8 的 Icons.AutoMirrored.Filled、Outlined、Rounded、Sharp 和 TwoTone 的 ArrowBack 使用 autoMirror=true 构造向量；抽查的 1.0.0 包没有这个 AutoMirrored 图标命名空间。
- 〔例外与边界 / 做法第 3 步〕Android VectorDrawable 只有在自身 autoMirrored 为 true 且 Drawable 的布局方向是 RTL 时才启用镜像。
- 〔做法第 2 步〕API 12 起 CommonMethod.padding(value: Padding | Length | LocalizedPadding): T 与 margin(value: Margin | Length | LocalizedMargin): T 接受 LengthMetrics 型 start/end；LTR 的 start/end 为左/右，RTL 时为右/左，top 与 bottom 仍是物理上下。
- 〔做法第 2 步〕从 @kit.ArkUI 导入 LengthMetrics，API 12 起 LengthMetrics.vp(value: number): LengthMetrics 构造 vp 长度，LengthMetrics.resource(value: Resource): LengthMetrics 由资源提供长度。
- 〔做法第 3 步〕ImageAttribute.matchTextDirection(value: boolean): ImageAttribute 从 API 7 起可设；应用未设时为 false，true 使 Image 在系统 RTL 环境镜像显示，传 AnimatedDrawableDescriptor 时不生效。
