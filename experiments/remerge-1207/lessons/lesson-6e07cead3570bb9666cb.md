<!-- lesson-6e07cead3570bb9666cb · 由 lesson-e3077bf60cfc3f34d0a2 那组卡重新归并 · 新建 -->

# 源端使用 start/end 或自动镜像图标时，按实效保留逻辑方向，逻辑边距各边用 LengthMetrics

## 何时使用

迁移 Android 的相对内外边距或随语言翻转的图标到 ArkUI 时，目标把逻辑边写成 left/right、给 start/end 对象填入裸数值，或把待镜像图标写成普通 Image。

## 适用情境

源端 XML 的 layout_marginStart/End、paddingStart/End 或 Compose 的 padding(start/end) 决定边距，或者 `Icons.AutoMirrored`、View 上启用 autoMirrored 的图源决定朝向。按源控件最终生效的布局方向区分随语言翻转和固定方向，然后分别落实边距和图片属性。

## 例外与边界

- 源端明确按物理 left/right 定位，或依赖 View 的 RTL 兼容模式固定为 LTR 时，保留物理边。普通图标保留原朝向。
- ArkUI 的 LocalizedMargin 和 LocalizedPadding 从 API 12 起可用。Image 的 matchTextDirection 跟随系统语言，适用于源图标也跟随语言的场景，局部强制方向、RTL 专用图源或 AnimatedDrawableDescriptor 要按各自的图源和方向契约处理。

## 原因

物理边不会随布局方向交换，普通 Image 默认也不会镜像。在 ArkUI 中用 start/end 会选用本地化边距对象，这个对象的上下边也需要 LengthMetrics。

## 做法

1. 源 Manifest 声明 supportsRtl=true 时，把 RTL 契约写进全局规格并传给用到 start/end 或自动镜像的页面。目标把随方向变化的逻辑边写成 left/right 或给 start/end 写数字时，按第 2 步写本地化边距，固定 LTR 的边缘按第 3 步写物理边，随 RTL 翻转的图标在目标只传普通图源时按第 4 步加镜像。
2. 逻辑边距保留原来的内外关系。源端 padding 写 `.padding({ end: LengthMetrics.vp(e) })`，源端 margin 写 `.margin({ bottom: LengthMetrics.vp(b), end: LengthMetrics.vp(e) })`，start 同样处理。使用 `import { LengthMetrics } from '@kit.ArkUI'`，本地化对象内已设置的上下边也用 LengthMetrics，主题尺寸资源用 `LengthMetrics.resource($r('app.float.<资源名>'))`。
3. 源端边缘固定为 LTR 时，start/end 分别落到 left/right，数字 dp 直接按 vp 写，例如 `.margin({ bottom: b, right: e })`。若 XML 在 RTL 兼容模式下同时显式指定物理边，以同侧的物理值优先；只有缺少该物理边时才用相应的逻辑边值。
4. 单张普通位图或 SVG 对应源端随语言镜像的图标时，使用 LTR 图源并在实际绘图的 `Image` 上调用 `.matchTextDirection(true)`，共享按钮可传 `mirrored` 给内部 Image。普通定向图标继续使用原图源。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1；androidx.compose.foundation:foundation-layout 1.0.0、1.13.1；androidx.compose.material:material-icons-core 1.0.0、1.7.8，material-icons-core-android 1.6.0、1.7.8；androidx.compose.ui:ui 1.0.0、ui-android 1.5.0、1.13.1；androidx.compose.material3:material3-android 1.2.0、1.4.0-alpha17、1.5.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 做法第 1、2 步〕Compose 的 Modifier.padding(start, top, end, bottom) 把边距按相对方向布置，LTR 时 start/end 对应左/右，RTL 时对应右/左。absolutePadding 的 left/right 使用绝对放置。
- 〔适用情境 / 例外与边界 / 做法第 1、3 步〕Android 框架在应用未声明 android:supportsRtl 时按 false 解析，View 使用 RTL 兼容模式。XML 的显式 paddingLeft/paddingRight 和 layout_marginLeft/layout_marginRight 各优先于同侧 start/end 后备值，后备值按固定 LTR 映射。
- 〔适用情境 / 做法第 1、2 步〕Android 的 RTL 支持开启时，View 按实际布局方向解析已提供的 paddingStart/End，未提供的边使用相应的初始内边距。MarginLayoutParams 的相对外边距也按实际方向解析，只要有一个 start/end 外边距，另一个未给出的相对外边距按 0 解析。
- 〔适用情境 / 原因 / 做法第 1、4 步〕Compose Icons.AutoMirrored 的返回向量带 autoMirror=true，Material3 的 Icon(ImageVector) 用 rememberVectorPainter 传递该标记，VectorPainter 在标记为 true 且实际布局方向为 RTL 时横向翻转，LTR 或标记为 false 时保持原向。
- 〔适用情境 / 做法第 1、4 步〕Android ImageView 把自身的布局方向交给 Drawable，VectorDrawable 和 BitmapDrawable 仅在 autoMirrored 为 true 且 Drawable 的布局方向为 RTL 时横向翻转。
- 〔例外与边界 / 原因 / 做法第 2 步〕ArkUI CommonMethod.padding(value: Padding | Length | LocalizedPadding): T 和 margin(value: Margin | Length | LocalizedMargin): T 自 API 7 起可用，自 API 12 起支持 LocalizedPadding 及其别名 LocalizedMargin。两者的 start、end、top、bottom 均是可选 LengthMetrics，RTL 时仅 start/end 对调。
- 〔做法第 2 步〕从 @kit.ArkUI 导入 LengthMetrics 后，LengthMetrics.vp(value: number): LengthMetrics 生成 vp 长度，LengthMetrics.resource(value: Resource): LengthMetrics 从尺寸资源生成长度，二者自 API 12 起可用。
- 〔原因 / 做法第 2、3 步〕ArkUI 编译时，margin 对象出现 end 且 bottom、end 都给 number 时，编译器在两处报告 number 不能赋给 LengthMetrics。
- 〔例外与边界 / 做法第 3 步〕ArkUI 的普通 Padding 和 Margin 对象以 left/right/top/bottom 指向物理边，这些字段为可选 Length，传数值时单位为 vp。
- 〔例外与边界 / 原因 / 做法第 4 步〕ImageAttribute.matchTextDirection(value: boolean): ImageAttribute 自 API 7 起可用，未设置或传 false 时保持图片朝向，传 true 时仅在系统语言为 RTL 时横向镜像，AnimatedDrawableDescriptor 图源不受该属性影响。
