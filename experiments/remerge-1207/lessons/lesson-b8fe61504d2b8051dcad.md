<!-- lesson-b8fe61504d2b8051dcad · 由 lesson-786a04847bf10d364d9d 那组卡重新归并 · 新建 -->

# 源布局支持 RTL 且用了 start/end 或自动镜像图标时，保留逻辑边距、对齐与图像镜像

## 何时使用

Android 布局会随 RTL 切换，源 XML 或 Compose 明确写了逻辑边距、起止对齐或自动镜像图标，而 Stage API 12 及以上的 ArkUI 写成了固定左右或普通图片时

## 适用情境

源清单启用 `android:supportsRtl`，列表行、抽屉、贴边控件等同时有逻辑间距和逻辑锚点，或 Compose 写了方向性内边距、自动镜像返回图标。目标的 `left/right` 使间距留在物理侧，采用逻辑对齐的容器却已换边。

## 例外与边界

- 源 View 应用未启用 `android:supportsRtl`，或源容器显式固定布局方向时，按该层实际的方向迁移。
- 源端只有物理 `Left/Right`、`absolutePadding`、固定朝向图标时，保留物理边和图标朝向。
- 目标 `Image` 使用 `AnimatedDrawableDescriptor`，或源图按局部方向而非系统语言镜像时，单独实现源图的方向分支。

## 原因

start/end 由生效的布局方向解析，物理 left/right 始终留在原侧。资源转换保留了图像路径时，自动镜像标志仍需要在使用处兑现。

## 做法

1. 源应用启用 `supportsRtl` 且布局跟随语言时，把镜像要求写入 UI 全局规格并带到页面与共享组件派工。遇到源逻辑间距或起止对齐被写为物理键、自动镜像图标被写成普通 `Image` 时，按对应分支改写。
2. 源 XML `paddingStart/End`、`setPaddingRelative` 或 Compose `padding(start/end)`（也含相对 `PaddingValues`）用 ArkUI `.padding({ start, end })`，`layout_marginStart/End` 或 `setMarginStart/End` 用 `.margin({ start, end })`。API 12 起各边填 `LengthMetrics`，源 dp 数值用 `LengthMetrics.vp`，旧版兼容的物理边值按源端生效的逻辑属性取值。
3. 源 `gravity` 或 `layout_gravity` 的 `start/end` 在容器里生效时，把对齐与该元素的间距放在同一个逻辑侧。Stack 子项共用对齐时写 `alignContent(Alignment.Start)` 或 `Alignment.BottomEnd` 一类对应枚举，只有单个子项需要自己的对齐时在 API 20 起用 `layoutGravity(LocalizedAlignment.START)` 或相应的起止枚举。
4. 外层按逻辑端贴边而源第三方或自绘容器内部自行按物理坐标摆放时，按该版本 `onMeasure/onLayout` 确认哪一层使用物理顺序。外层继续随方向换边，内层要从左到右排的 Row 设 `.direction(Direction.Ltr)`，保持物理右对齐的 Column 在 `i18n.isRTL(i18n.System.getSystemLanguage())` 为 true 时用 `HorizontalAlign.Start`、为 false 时用 `HorizontalAlign.End`，物理左对齐取相反值。
5. 源图标由 Compose `Icons.AutoMirrored` 或 Android 矢量 `android:autoMirrored="true"` 随系统语言镜像时，目标用 `Image.matchTextDirection(true)`。LTR 和 RTL 共用同一份正向图形，RTL 由 Image 翻转一次。
6. 批量迁移这些布局时，自己写脚本报出目标 `left:/right:` 对应源相对边的行，只回对报出的源属性和生效的布局方向。

## 可选检查

- 在一组 LTR、RTL 语言中分别核对起止边距、抽屉或贴边控件的位置、固定内部的相对排列、方向性图标。

来源支持：2 张卡 · 已知 1 次迁移（部分未记录） · 已知 1 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1，Compose foundation-layout-android 1.5.0、1.13.1，material-icons-core-android 1.5.0、1.6.0、1.7.8，ui-android 1.5.0、1.6.0、1.7.8、1.13.1，drawerlayout 1.0.0、1.2.0，floatingactionbutton 1.0.0、1.10.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔何时使用 / 例外与边界 / 做法第 1 步〕Android View 只有在应用支持 RTL 时才按本级 `layoutDirection` 或继承方向解析 RTL，`android:supportsRtl` 未声明或为 false 时 View 的 RTL 兼容模式保持 LTR。
- 〔做法第 2、6 步〕在支持 RTL 的 Android View 中，`paddingStart`、`paddingEnd` 或 `setPaddingRelative` 的水平值按 View 的有效方向解析，RTL 时 start 对应右、end 对应左，LTR 时 start 对应左、end 对应右。
- 〔做法第 2、6 步〕在 Android 的非 RTL 兼容模式下，当 `MarginLayoutParams` 有相对边距时，`layout_marginStart/End` 或 `setMarginStart/End` 解析为相应的物理边，RTL 模式下 end 成为左侧、start 成为右侧。
- 〔适用情境 / 例外与边界 / 做法第 2 步〕Compose 的 `Modifier.padding(start, top, end, bottom)` 与带起止边的 `PaddingValues` 跟随当前 `LayoutDirection` 交换物理侧，`Modifier.absolutePadding(left, top, right, bottom)` 保留物理左右。
- 〔原因 / 做法第 2、6 步〕ArkUI 通用 `padding(value: Padding | Length | LocalizedPadding): T` 与 `margin(value: Margin | Length | LocalizedMargin): T` 自 API 12 接受本地化对象，其 `top/end/bottom/start` 都是可选 `LengthMetrics`，只有 start/end 随 RTL 换边，普通 `Padding` 和 `Margin` 的 left/right 保持物理边。
- 〔做法第 2 步〕`import { LengthMetrics } from '@kit.ArkUI'` 的 `static vp(value: number): LengthMetrics` 自 API 12 构造单位为 vp 的长度对象。
- 〔做法第 3 步〕当 Android 父容器使用 `Gravity.getAbsoluteGravity(int gravity, int layoutDirection)` 解析 `START` 或 `END` 时，RTL 下分到右侧或左侧，LTR 下分到左侧或右侧。
- 〔做法第 3 步〕AndroidX `DrawerLayout` 按抽屉 `LayoutParams.gravity` 和容器方向求绝对边，`start` 的抽屉从 LTR 的左侧换到 RTL 的右侧。
- 〔适用情境 / 做法第 3 步〕ArkUI `StackAttribute.alignContent(value: Alignment): StackAttribute` 自 API 7 设置整组子项的起止对齐，`Alignment.Start`、`Alignment.BottomEnd` 在采用 RTL 方向的 Stack 中分别指右侧和左下。
- 〔做法第 3 步〕Stage 中自 API 20 的 `layoutGravity(alignment: LocalizedAlignment): T` 只对父级为 Stack 的子项生效，其中 `LocalizedAlignment.START`、`LocalizedAlignment.BOTTOM_END` 按有效方向指起始端和底部末端，设置时优先于通用 `align`。
- 〔适用情境 / 做法第 4 步〕`com.getbase:floatingactionbutton` 1.10.1 的 `FloatingActionsMenu` 竖直展开时用 `mLabelsPosition` 算按钮与标签的绝对 x 坐标，样式和 XML 未另设 `fab_labelsPosition` 时标签在物理左边、按钮在右边，1.0.0 的布局将按钮放在物理 x=0。
- 〔例外与边界 / 做法第 4 步〕通用 `direction(value: Direction): T` 自 API 7 在 Row 等支持该属性的容器上控制横向布局，`Direction.Ltr` 固定从左到右，未设时 `Direction.Auto` 跟随系统语言，在 Column 上这一属性不生效。
- 〔做法第 4 步〕`ColumnAttribute.alignItems(value: HorizontalAlign): ColumnAttribute` 自 API 7 设子项的水平对齐，有效方向为 RTL 时 `HorizontalAlign.Start` 是物理右侧、`End` 是左侧，LTR 时相反。
- 〔做法第 4 步〕`import { i18n } from '@kit.LocalizationKit'`，`System.getSystemLanguage(): string` 自 API 9 返回系统语言 ID，`i18n.isRTL(locale: string): boolean` 自 API 7 判断这个语言 ID 是否是 RTL。
- 〔适用情境 / 做法第 5 步〕Compose `Icons.AutoMirrored.Rounded.ArrowBack` 在 `material-icons-core-android` 1.6.0、1.7.8 的源文件里将 `autoMirror` 置为 true，Compose `VectorPainter` 对此标志为 true 的矢量仅在当前 `LayoutDirection.Rtl` 时反射水平绘制坐标。
- 〔适用情境 / 做法第 5 步〕Android `VectorDrawable` 只有启用 `autoMirrored` 且 Drawable 的方向为 RTL 时，才在绘制时镜像矢量路径。
- 〔例外与边界 / 做法第 5 步〕ArkUI `ImageAttribute.matchTextDirection(value: boolean): ImageAttribute` 自 API 7 控制普通图片按系统语言镜像，未设时为 false，设为 true 时只在 RTL 下翻转，对 `AnimatedDrawableDescriptor` 图源不生效。
