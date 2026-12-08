<!-- lesson-b7a2b7a7f7e150090bfa · 由 lesson-bdc493f5950835f9bfcc 那组卡重新归并 · 新建 -->

# 图标取 drawable 固有尺寸时按源密度或矢量宽高定 Image，固定点击槽另建外层

## 何时使用

迁移 wrap_content 图片、TextView/EditText 的复合图标，或把固定槽位里的小图标写成 ArkUI Image 时。

## 适用情境

源端图形由密度目录的位图或有逻辑宽高的 VectorDrawable 提供，目标 Image 只写 objectFit、猜尺寸、把原图像素直接当 vp，或由外层点击槽尺寸覆盖了图标尺寸。

## 例外与边界

- 父级在某轴给了明确尺寸或上限时按该轴的约束量盒子。ImageView 的 adjustViewBounds 为 false 时另一轴独立测量，启用时只在源测量规格允许的轴上保留比例。
- 普通位图按生效的源密度换算，无密度限定的 drawable 位图按 mdpi。drawable-nodpi 的固有像素保持原值，显式 bounds 的复合 drawable 按 bounds，矢量取源宽高的实际单位。

## 原因

资源的逻辑尺寸、组件的布局盒、点击范围和盒内的填充是各自独立的量。固定槽位上的 Contain 会把较小图形放大，缩放模式无法补出源端对组件的尺寸约束。

## 做法

1. 遇到源端 wrap_content、使用固有 bounds 的 drawableLeft/Start 等复合图标，或固定盒居中的 centerInside，确认目标是否省略尺寸、用猜测或把槽位宽高写在 Image 上，再按当前变体恢复图形尺寸。父级约束与绘制方式都已落实的 Image 保留。
2. 对普通位图的宽高分别算 px × 160 / 源资源 dpi。要求复现 Android 参照机的整数 px 时，先取 floor((px × 参照机 dpi + floor(源资源 dpi / 2)) / 源资源 dpi)，再按参照机密度换成逻辑单位。对 VectorDrawable 取 android:width/height 的生效逻辑长度，转换得到的 SVG 保留这组显示尺寸。
3. 用显式 width/height 承载固有图形。不同资源变体分别取尺寸，能保证比例与宽度余量时可只定高并让宽按比例得到。受窄容器限制的矢量插图如果源端也按比例限宽，设置源固有最大宽，并用实际可用宽和源比例求高。
4. 固定点击槽、带 padding 的图标或叠放进度环，把槽宽高与点击留在外层，将内边距扣自图形可用区。centerInside 以内区和固有宽高算 s = min(1, 可用宽 / 固有宽, 可用高 / 固有高)，内层 Image 按两轴乘 s 的尺寸居中，可保留 Contain。源绘制为 FIT_CENTER 时可在同一个内容盒用 Contain 等比放大或缩小。
5. 从带 padding 的 ImageView 换成同位纯色形状且源图填满内容盒时，把图形宽高设成扣除各侧 padding 的尺寸，图形的边距为各侧源 margin 加各侧 padding，外层交互和进度环仍用源槽。媒体后续交付时先写入已解析的尺寸，尚缺资源时登记待补文件与尺寸断言。
6. 同一布局或多个引用同一源资源的页面，写脚本批量列出缺宽高、同组重复宽高或错误套用槽位的 Image，只看报出的项，并按各页对应的源密度、padding 与缩放规则处理。

来源支持：11 张卡 · 9 次迁移 · 9 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Android SDK 源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 做法第 2 步〕Android 的 ldpi、mdpi、hdpi、xhdpi、xxhdpi、xxxhdpi 对应 120、160、240、320、480、640 dpi，逻辑基准为 160 dpi，位图每一轴的逻辑尺寸以原像素除以目录 dpi 与 160 的比值。
- 〔例外与边界 / 做法第 2 步〕普通位图资源按 Bitmap 密度规则换算整数 px 时，尺寸为 (size × tdensity + (sdensity >> 1)) / sdensity 的整数商；Android 解码 drawable 里的无密度限定普通位图时按 mdpi，标为 nodpi 时不从目录设置密度，同密度或任一密度为 DENSITY_NONE 时原像素不变。
- 〔标题 / 例外与边界 / 做法第 2、3 步〕VectorDrawable 的 width、height 按 XML 尺寸属性换算后成为固有大小的基础，viewportWidth、viewportHeight 描述绘图坐标系。
- 〔何时使用 / 适用情境 / 例外与边界 / 做法第 1 步〕TextView（含继承此行为的 EditText）从 XML 装载 drawableLeft/Right/Top/Bottom 或 drawableStart/End 时以各自的固有宽高设 bounds，代码走 setCompoundDrawables 或 setCompoundDrawablesRelative 时使用传入 Drawable 已设置的 bounds。
- 〔原因 / 例外与边界 / 做法第 1、3、4、5 步〕ImageView 未启用 adjustViewBounds 时对宽高分轴取 drawable 固有尺寸加 padding、建议最小值，再按各自 MeasureSpec 解算；启用时仅非 EXACTLY 的轴可以参与按比例调整，调整还受规格和 maxWidth、maxHeight 限制。绘制以扣除 padding 的内容盒为准。
- 〔原因 / 做法第 4 步〕ImageView 的 CENTER_INSIDE 在固有宽高都装得下时保持原大小，否则按内容盒宽高倍率中较小的缩小并居中；FIT_CENTER 在图形和内容盒尺寸不一致时可等比放大或缩小并居中。
- 〔适用情境 / 原因 / 做法第 3、4 步〕全局 ArkUI Image 的 ImageAttribute.objectFit(value: ImageFit): ImageAttribute 自 API 7 可用，ImageFit.Contain 将图像等比放大或缩小至完整显示，ImageFit.ScaleDown 等比缩小或保持图像解码后的尺寸，Image 未设 objectFit 时取 ImageFit.Cover。
- 〔做法第 3、4、5 步〕全局 ArkUI CommonMethod.width(value: Length): T、height(value: Length): T、padding(value: Padding | Length | LocalizedPadding): T 和 margin(value: Margin | Length | LocalizedMargin): T 自 API 7 可用，无单位的布局长度按 vp，LocalizedPadding 和 LocalizedMargin 自 API 12 支持。
- 〔做法第 3 步〕全局 ArkUI CommonMethod.constraintSize(value: ConstraintSizeOptions): T、aspectRatio(value: number): T 自 API 7 可用，maxWidth/maxHeight 优先于宽高比，使用宽高比推导尺寸仍受父级内容区尺寸限制。
- 〔适用情境 / 原因 / 做法第 3、6 步〕列表角标的 Image 只设 Contain 且没有宽高约束时，设备上可见角标超出按源位图密度折算的显示尺寸。
