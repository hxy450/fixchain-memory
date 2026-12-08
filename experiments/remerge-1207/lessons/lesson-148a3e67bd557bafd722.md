<!-- lesson-148a3e67bd557bafd722 · 由 lesson-a8452bfea5d42d3dcae3 那组卡重新归并 · 改写库里的 lesson-148a3e67bd557bafd722 -->

# 源端支持 RTL 时保留起止间距与自动镜像，源 View 固定 LTR 时逐个设布局方向

## 何时使用

规格提取与界面实现阶段，转换有起止边距、按钮顺序或方向性图标的页面与共享控件时。

## 适用情境

Android application 声明 supportsRtl 并使用 Compose start/end、View 相对间距或自动镜像图标，目标却写死 left/right 或用了普通图片。另一种是源 View 在缺省 supportsRtl 的应用中保持 LTR，目标默认语言方向却翻转了按钮条、对话框或起始对齐的容器。

## 例外与边界

- 源端使用 Compose absolutePadding、XML 物理 left/right 或固定朝向的图形时保留物理侧与图形朝向。源组件显式覆盖布局方向时，按该组件的有效方向处理。
- Image.matchTextDirection 跟随系统语言。同页刻意使用与系统不同方向时，按源有效方向选择普通或镜像图源。AnimatedDrawableDescriptor 不支持该属性。

## 原因

起止侧与物理左右侧的对应关系由布局方向决定，图形镜像又是独立属性。ArkUI 的 Direction.Auto 按系统语言解析，在外层写方向无法替内层所有布局容器兑现源端方向。

## 做法

1. 先把源 application 的 supportsRtl 和有效布局方向写进规格。源随语言翻转时保留目标自动方向，目标把相对边写成物理边就恢复起止边，目标把可镜像资源写成普通 Image 就恢复镜像。源 View 在缺省或 false 下保持 LTR 时，每个有顺序或起止对齐语义的 Row、Stack 和 Flex 分别显式设 direction(Direction.Ltr)，对话框或内容区用 Column 包裹时直接给里面实际布局的子容器设方向。
2. 源使用逻辑 start/end 时保留原修饰层级，在 API 12 及以上把内距写成 padding({ start: LengthMetrics.vp(n) }) 或对应 end，外距写成 margin 的 LocalizedMargin，同一个内距或外距对象需要顶部、底部值时也用 LengthMetrics。源是物理左右的仍写 left/right。
3. 源为 Icons.AutoMirrored，或 View 所用矢量与位图 drawable 启用 android:autoMirrored 且跟随系统布局方向时，未预先镜像的普通 ArkUI Image 加 matchTextDirection(true)。固定方向图形保持原图，已按有效方向选图的图片保留一次镜像。

## 可选检查

- 在 LTR 与阿拉伯语等 RTL 环境对照源端首尾间距、按钮顺序和方向图标。源布局恒为 LTR 时正负按钮顺序与起始对齐保持一致。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台资源 android-36.1，源码 android-36.1；Compose foundation-layout 1.0.0、foundation-layout-android 1.10.3；material-icons-core 1.6.0、material-icons-core-android 1.7.8。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕AndroidManifest 的 application 没写 android:supportsRtl 时缺省为 false，未声明 RTL 支持时 View 的 RTL 兼容模式把 start/end padding 按 left/right 处理，声明支持且 View 使用 RTL 布局时照逻辑边解析。
- 〔原因 / 做法第 1 步〕ArkUI CommonMethod.direction(value: Direction): T（API 7）默认为按系统语言解析的 Direction.Auto，Direction.Ltr 固定从左到右，此通用属性在 Column 不生效。
- 〔例外与边界 / 做法第 2 步〕Compose Modifier.padding(start, top, end, bottom) 按相对坐标放置内容，当前 RTL 时起始端对应右边，Modifier.absolutePadding(left, top, right, bottom) 采用物理坐标。
- 〔适用情境 / 做法第 2 步〕Android View 在支持 RTL 时按布局方向解析相对 padding，原生 RTL 模式下 MarginLayoutParams 一旦有相对 margin，就以 start/end 覆盖两边的物理 margin，未定义的相对边补 0，没有相对 margin 时保留物理左右值。
- 〔做法第 2 步〕ArkUI CommonMethod.padding(value: Padding | Length | LocalizedPadding): T 与 margin(value: Margin | Length | LocalizedMargin): T（API 7）自 API 12 起接受本地化对象，start/end 在 RTL 分别是右、左，四个字段都接收 LengthMetrics，@kit.ArkUI 的 LengthMetrics.vp(value: number): LengthMetrics（API 12）创建 vp 长度。
- 〔做法第 3 步〕Compose Material Icons 的 Icons.AutoMirrored 自稳定版 1.6.0 提供按 RTL 布局镜像的图标子集，Rounded.ArrowBack 在已核两版的向量构造中把 autoMirror 置为 true。
- 〔做法第 3 步〕Android VectorDrawable 与 BitmapDrawable 读取各自的 android:autoMirrored，仅在该开关为真且 drawable 布局方向为 RTL 时翻转绘制。
- 〔例外与边界 / 做法第 3 步〕ArkUI 的 ImageAttribute.matchTextDirection(value: boolean): ImageAttribute（API 7）默认 false，普通 Image 设 true 时在系统 RTL 语言下绘制镜像，AnimatedDrawableDescriptor 参数不受此属性影响。
