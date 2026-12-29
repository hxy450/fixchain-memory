# View 体系带 android:hint 的 TextInputLayout：hint 做常显浮动标签，下拉样式补末端箭头

## 何时使用

界面实现阶段，把带 android:hint 的 Material TextInputLayout（含 ExposedDropdownMenu 样式的下拉框）翻成 ArkUI 输入框，决定字段名画在哪、框内有哪些图标时

## 适用情境

源端是 View 体系的 TextInputLayout（OutlinedBox 或 filled），字段名写在 android:hint（写在 TextInputLayout 上或内层 EditText 上都由外层画成浮动标签），有值时仍显示；下拉框用 ExposedDropdownMenu 样式，末端箭头由库样式提供、布局里不写。目标 ArkUI TextInput 只有有值即消失的 placeholder，没有浮动标签和末端图标。

## 例外与边界

- 布局里写 app:hintEnabled="false" 时 TextInputLayout 不画浮动标签，写在 TextInputLayout 上的 android:hint 也不显示，占位只取内层输入框自己的 android:hint

## 原因

hint 和末端箭头都由库控件画出：把 hint 放进 placeholder，填值或回填后字段名就消失；箭头不在布局和应用资源里，容易被当成没有。原生控件缺这项外观不是平台缺口，可以组合实现。

## 做法

1. hint 按浮动标签实现：空值且未聚焦时在框内，聚焦或有值时缩到上沿（描边框在描边线上，filled 框在框内上方）并继续显示，标签颜色聚焦时取 hintTextColor、未聚焦（含有值常显）时取 android:textColorHint（库默认：MaterialComponents 分别是 colorPrimary 与 colorOnSurface 60%，Material3 是 colorPrimary 与 colorOnSurfaceVariant；应用另设时以应用的为准），用跟主题和深浅色走的颜色资源承载；不只写 placeholder: hint。用描边框叠 Text 做成公共组件，标签底色取所在面板色；只读字段和带默认值的下拉框标签常显在上沿。
2. 样式名含 ExposedDropdownMenu（且布局没把 app:endIconMode 改成别的值）或 app:endIconMode="dropdown_menu" 时，框末端画库默认的下拉箭头：工程缺素材就取依赖库自带矢量或用 Path 画三角，展开时翻转。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 material 1.14.0-alpha05 源码与资源（另比对 1.5.0、1.14.0）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 例外与边界〕TextInputLayout 的 hintEnabled 默认 true、expandedHintEnabled 默认 true；hintEnabled 时内层 EditText 的 android:hint（外层没写时）被移到外层当浮动标签。
- 〔做法第 1 步〕浮动标签缩到上方的条件：输入框有文字，或启用状态下获得焦点，或 expandedHintEnabled 为 false；否则标签展开在框内当占位。所以只读字段、下拉框只要有值标签就常在上方。
- 〔做法第 1 步〕标签颜色（应用主题、样式、布局和代码没有另设时）：MaterialComponents 样式 android:textColorHint 为 @color/mtrl_indicator_text_color（?attr/colorOnSurface alpha 0.6，禁用 0.38）、hintTextColor 为 ?attr/colorPrimary（库基线主题浅色 #99000000 / #6200EE，深色 #99FFFFFF / #BA86FC）；Material3 样式两者都是 m3_textfield_label_color（默认 ?attr/colorOnSurfaceVariant、聚焦 ?attr/colorPrimary；material 1.14.0-alpha05 基线主题浅色 #49454F / #6750A4，深色 #CAC4D0 / #D0BCFF）。聚焦取 hintTextColor，未聚焦取 textColorHint，出错时改用错误色；都随主题与深浅色变化，目标侧用跟主题走的颜色资源。
- 〔做法第 1 步〕缩到上方的标签字号由 hintTextAppearance 决定：MaterialComponents 描边/填充样式用 textAppearanceCaption、Material3 描边样式用 textAppearanceBodySmall，两者库默认都是 12sp（应用主题另设时以应用的为准）。
- 〔做法第 1 步〕描边框在标签处留缺口（不是靠标签底色盖住描边线），缺口在标签文字两侧各加 4dp（mtrl_textinput_box_label_cutout_padding）。
- 〔做法第 1 步〕Material 描边框的描边宽度：未聚焦 1dp、聚焦 2dp。颜色：MaterialComponents 样式未聚焦为 ?attr/colorOnSurface alpha 0.38、聚焦为 ?attr/colorPrimary（库基线主题浅色 #61000000 / #6200EE，深色 #61FFFFFF / #BA86FC）；Material3 样式未聚焦为 ?attr/colorOutline、聚焦为 ?attr/colorPrimary（material 1.14.0-alpha05 基线主题浅色 #79747E / #6750A4，深色 #938F99 / #D0BCFF）。应用主题另设这些属性时以应用的为准；布局把 app:boxStrokeColor 写成单个颜色时，这个颜色只用作聚焦色，未聚焦改为库的固定色 #6B000000（没有深色变体）。目标侧用跟主题走的颜色资源。
- 〔做法第 2 步〕Material3 与 MaterialComponents 的 *.ExposedDropdownMenu 样式（OutlinedBox、FilledBox 及 Dense 变体）都设 endIconMode=dropdown_menu，末端箭头由库画出，布局和应用资源里没有对应图标。
- 〔做法第 2 步〕下拉箭头是 mtrl_dropdown_arrow：收起时实心下三角（24dp 视口，路径 M7 10l5 5 5-5z），列表弹出时换成上三角（M7 14l5-5 5 5z）；末端图标按钮最小 48×48dp。
- 〔做法第 2 步〕末端箭头的默认着色：MaterialComponents 描边样式为 ?attr/colorOnSurface alpha 0.6（库基线主题浅色 #99000000、深色 #99FFFFFF），填充样式为 alpha 0.54（#8A000000、#8AFFFFFF）；Material3 描边与填充样式默认态为 ?attr/colorOnSurfaceVariant（material 1.14.0-alpha05 基线主题浅色 #49454F、深色 #CAC4D0）。随主题与深浅色变化，应用另设 endIconTint 时以应用的为准，目标侧用跟主题走的颜色资源。
- 〔做法第 2 步〕dropdown_menu 模式下触摸内层 AutoCompleteTextView 本身也弹出或收起列表，不只点箭头。
- 〔原因〕ArkUI TextInput 的 placeholder 是无输入时显示的提示文本。
- 〔做法第 1 步〕TextInput 的焦点变化用通用事件 onFocus(() => void)、onBlur(() => void) 取得。
- 〔做法第 1 步〕overlay 浮层不传 align 时默认 Alignment.TopStart，offset 相对该位置再偏移；浮层默认拦住下层组件的交互。
- 〔做法第 2 步〕Path 组件的 commands 是 SVG 路径命令串，坐标单位是 px（不是 vp），按 24 视口画三角要先换算成 px；fill 默认 Color.Black，要显式给主题色资源。
