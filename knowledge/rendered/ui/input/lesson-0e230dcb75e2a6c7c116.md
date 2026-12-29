# 带图标且子 EditText 写 padding=0dp 的描边 TextInputLayout，框高按图标槽定，不照搬 56dp

## 何时使用

界面实现阶段，把带起始或末端图标的 TextInputLayout OutlinedBox 写成 ArkUI TextInput 组合时

## 适用情境

源布局是 Material 的描边 TextInputLayout，带 startIcon 或 endIcon，子 TextInputEditText 写 android:padding="0dp"。

## 例外与边界

- 子 EditText 保留默认内距时按库默认最小框高处理

## 原因

常见的 56dp 框高来自子 EditText 的默认上下内距；内距被 padding=0dp 抵掉后，框高实际由首尾图标按钮决定。

## 做法

1. 单行框高写 48vp（首尾图标按钮默认最小 48dp 撑高，应用另设 startIconMinSize、endIconMinSize 时按应用值；hintEnabled 未关时，控件总高在框上方另加约半个上缩标签的高度，没写 hint 文字也照加）；有起始图标时文字起点距框左缘 52vp（48dp 图标槽加 4dp 间距，系统字体缩放 ≥ 1.3 时库把这 4dp 置 0；24vp 图标左距 12vp 时 TextInput 左内距给 16），不写 0（material 1.14.0-alpha05）。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 material 1.14.0-alpha05 源码与资源（另比对 1.5.0、1.9.0、1.13.0、1.14.0）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕Material 描边输入框里的 TextInputEditText，应用的样式和布局没有另设内距时：上下各 17dp（…TextInputEditText.OutlinedBox.Dense 变体为 13dp）、左右各 16dp（MaterialComponents 与 Material3 的 OutlinedBox 样式都从 Base.Widget.MaterialComponents.TextInputEditText 取这组值）。布局里写 android:padding="0dp" 时上下变为 0；默认样式还另给了 paddingStart/paddingEnd=16dp，应用清单开了 android:supportsRtl="true" 且 targetSdk ≥ 17 时框架让 start/end 盖过 left/right，左右仍是 16dp，要清掉须另写 paddingStart、paddingEnd="0dp"。
- 〔做法第 1 步〕startIcon 和 endIcon 是 CheckableImageButton，默认 minWidth、minHeight 均为 mtrl_min_touch_target_size = 48dp（横竖屏、平板同值）；material 1.8.0 起布局或样式可用 app:startIconMinSize、app:endIconMinSize 另设，另设时按所设值。
- 〔做法第 1 步〕应用没有另设时，起始图标按钮末端外距、末端图标按钮起始外距各 4dp；系统字体缩放 ≥ 1.3 时库在初始化时把这两个外距置 0。
- 〔做法第 1 步〕TextInputLayout 在内层 EditText 量出的高度小于首尾图标区高度时把它的最小高度设成图标区高度，所以内距为 0 的单行框被 48dp 图标按钮撑高；文字高度超过图标区时框随文字增高。
- 〔做法第 1 步〕有起始图标时库给 EditText 放一个占位 drawable，宽度为起始图标区宽减 EditText 的 paddingLeft，所以只要 paddingLeft 小于图标区宽，文字都从图标区右缘起排：图标按钮为默认 48dp（应用没有另设其尺寸时）距框左缘 48dp + 4dp = 52dp（字体缩放 ≥ 1.3 时 48dp），paddingLeft 是 0 还是 16dp 结果相同。
- 〔做法第 1 步〕描边模式且 hintEnabled（布局和代码没有另设时为 true）时，内层输入区上方另有顶部外距，单行标签时等于上缩标签文字高度的一半（描边画在标签中线上）；所以整个控件比描边框高出这一段。
- 〔做法第 1 步〕Material 描边框的描边宽度：未聚焦 1dp、聚焦 2dp。颜色：MaterialComponents 样式未聚焦为 ?attr/colorOnSurface alpha 0.38、聚焦为 ?attr/colorPrimary（库基线主题浅色 #61000000 / #6200EE，深色 #61FFFFFF / #BA86FC）；Material3 样式未聚焦为 ?attr/colorOutline、聚焦为 ?attr/colorPrimary（material 1.14.0-alpha05 基线主题浅色 #79747E / #6750A4，深色 #938F99 / #D0BCFF）。应用主题另设这些属性时以应用的为准；布局把 app:boxStrokeColor 写成单个颜色时，这个颜色只用作聚焦色，未聚焦改为库的固定色 #6B000000（没有深色变体）。目标侧用跟主题走的颜色资源。
- 〔做法第 1 步〕ArkUI TextInput 的 padding 默认 { top: 8vp, right: 16vp, bottom: 8vp, left: 16vp }（下划线模式为上下 12vp、左右 0）；要让文字起点和框高与上述数值一致须显式写 padding。
- 〔做法第 1 步〕TextInput 把 padding 设为 0 时可同时把 borderRadius 设为 0，避免光标被截断。
- 〔做法第 1 步〕ArkUI 组件的内容区大小 = 组件区域大小减去 border：在固定高 48vp 的容器上用 border 画描边，里面的可用高度和宽度随之变小；overlay 浮层叠在组件上方绘制描边则不占内容区（浮层默认拦住下层交互，需 hitTestBehavior(HitTestMode.Transparent) 放行）。
