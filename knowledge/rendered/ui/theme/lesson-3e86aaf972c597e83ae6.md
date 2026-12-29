# Material 主题把面层色覆盖成与 colorSurface 同一底色时，带高度的面层按叠加主色后的合成色写

## 何时使用

规格提取阶段从源主题解析各面层实际底色、写色板时；界面实现阶段给底栏、底部面板、对话框、浮起按钮、下拉层上色时

## 适用情境

源端用 Material Components 或 Material3 主题，某套主题变体（常见于纯黑 AMOLED）把 colorSurface 与各面层容器色覆盖成同一底色；底栏、底部面板、对话框、浮起按钮等带 elevation。

## 例外与边界

- 主题 elevationOverlayEnabled 为 false，或面层底色取值与 colorSurface 不同，按声明值写；面层背景不是 MaterialShapeDrawable 时不按高度公式叠加，按该背景实际的图层写（material 1.14.0-alpha05 的 Material3 标准 PopupMenu 是单层 shape，取声明值；MaterialComponents 深色主题的弹出菜单和 material 1.10.0 及更早的 Material3 弹出菜单，API 23 起在底色上固定盖一层叠加色（分别 11%、8%），不看 elevationOverlayEnabled，要合成进去）

## 原因

主题里声明的覆盖色不是带高度面层的画面颜色，组件绘制时会按高度再叠一层叠加色；照抄声明值会让面层与页面融成一片。

## 做法

1. 主题 elevationOverlayEnabled 为 true（Material3 主题浅色、深色都默认开启，叠加色 elevationOverlayColor 默认 colorPrimary；MaterialComponents 深色主题默认开启、叠加色默认 colorOnSurface，MaterialComponents.Light 系默认关闭；DayNight 主题按当前深浅模式取对应一支；应用主题另设时以应用的为准）时，底色等于 colorSurface 且带高度的面层，按 (4.5·ln(高度dp+1)+2)% 的不透明度把叠加色合成到底色上，高度 0 的面不叠加；规格按组件实际高度写合成后的色值，随强调色变化的写成公式。
2. 色板按面层高度分别留键（底栏、底部面板、对话框、浮起按钮、下拉层），换强调色时重算，不与页面背景共用一个底色值。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 material 1.5.0/1.6.0/1.6.1/1.7.0/1.8.0/1.9.0/1.10.0/1.11.0/1.12.0/1.13.0（AAR 资源）、1.14.0-alpha05/1.14.0（资源与源码包）、appcompat 1.8.0、androidx.core 1.16.0。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1 步〕叠加比例 = min((4.5×ln(1+d)+2)/100, 1)，d 是高度 dp（像素高度 ÷ 屏幕密度）；d ≤ 0 时直接取 0（不是 2%）。常见档：1dp 约 5.1%、3dp 约 8.2%、6dp 约 10.8%、8dp 约 11.9%
- 〔做法第 1 步〕合成按 8 位整数算：叠加色不透明时 α = round(255×比例)；合成时底色一律先当不透明色，每个通道 = (叠加色通道×α + 底色通道×(255−α)) / 255，向下取整，结果再套回底色原来的 alpha
- 〔做法第 1 步〕MaterialShapeDrawable 只在初始化过叠加、主题 elevationOverlayEnabled 为 true、且填充色（忽略 alpha）等于该组件所在上下文的 colorSurface 时叠加；作用于填充色（含 tint 状态列表解析出的颜色），不作用于描边
- 〔做法第 1 步〕参与计算的高度是 drawable 的 elevation + translationZ 再加父级累计高度；NavigationBarView、FloatingActionButton 这类调用 setParentAbsoluteElevation 的组件，父级累计高度是各层祖先 View 的 elevation 之和
- 〔做法第 1 步〕主题另设了 elevationOverlayAccentColor（非透明）时，叠加比例大于 0 的面层在主叠加之上再叠一层该色、alpha 为 5/255；material 1.5.0、1.14.0-alpha05、1.14.0 的库主题都没有设它
- 〔做法第 1 步〕material 1.5.0、1.14.0-alpha05、1.14.0 的库主题默认值：Theme.Material3 浅色与深色 elevationOverlayEnabled=true、elevationOverlayColor=?attr/colorPrimary（基线浅色 #6750A4、深色 #D0BCFF）；Theme.MaterialComponents（深色）true、?attr/colorOnSurface（基线 #FFFFFF）；Theme.MaterialComponents.Light 系（含 Light.DarkActionBar）为 false；DayNight 主题按日夜取对应一支。应用另设时以应用的为准（套用 Material3 动态取色时 colorPrimary 在 API 31 起取系统动态色）；目标侧合成出的颜色放进 resources/base 与 resources/dark 同名资源（或应用自己的主题色机制）
- 〔适用情境〕基线 colorSurface（应用没有另设时）：Theme.Material3 在 material 1.11.0 起浅色 #FEF7FF、深色 #141218，1.5.0 到 1.10.0 为浅色 #FFFBFE、深色 #1C1B1F；Theme.MaterialComponents 浅色 #FFFFFF、深色 #121212。应用的主题变体覆盖了 colorSurface 时（套用 Material3 动态取色也算），叠加判断比的是覆盖后的值；目标侧按主题和深浅模式分别给资源
- 〔何时使用〕material 1.11.0 起（核到 1.14.0）的 Theme.Material3（非 Expressive 主题；应用没有另设组件样式和这些色值时）默认组件底色和高度：BottomNavigationView 为 colorSurfaceContainer（基线浅色 #F3EDF7、深色 #211F26）、3dp；模态底部面板为 colorSurfaceContainerLow（#F7F2FA、#1D1B20）、1dp；MaterialAlertDialogBuilder 对话框为 colorSurfaceContainerHigh（#ECE6F0、#2B2930）、6dp；默认 FloatingActionButton 为 colorPrimaryContainer（#EADDFF、#4F378B）、6dp。这些属性和 colorSurface 取值不同时不叠加，叠加开启且应用主题把它们覆盖成和 colorSurface 同色时才叠加；目标侧这些底色用跟主题和深浅模式走的资源
- 〔何时使用〕material 1.5.0 到 1.10.0 的 Material3（应用没有另设组件样式时）不同：BottomNavigationView 背景是 colorSurface、3dp；MaterialAlertDialogBuilder 对话框底色是 colorSurface、6dp；模态底部面板底色是 colorSurface，高度在 1.5.0 到 1.7.0 为 6dp、1.8.0 到 1.10.0 为 1dp；默认 FloatingActionButton 同样是 colorPrimaryContainer、6dp。前三处底色就是 colorSurface，叠加开启时（Material3 默认开启）不改主题也会叠加
- 〔做法第 2 步〕material 1.14.0-alpha05 的下拉层分两种（应用没有另设弹出背景时）。TextInputLayout（outlined / filled 框）的下拉菜单（exposed dropdown）背景是能按高度叠加的 MaterialShapeDrawable，高度取 MaterialAutoCompleteTextView 的 popupElevation（Material3 样式 3dp），底色取 dropDownBackgroundTint（Material3 样式为 colorSurfaceContainer，和 colorSurface 不同，默认不叠加，主题把两者覆盖成同色时才叠加；没设这个 tint 时底色是 colorSurface，按高度叠加）。Material3 主题下标准 PopupMenu 背景是填 colorSurfaceContainer 的单层普通 shape，不按高度叠加；material 1.5.0 到 1.10.0 的 Material3 PopupMenu 则是 colorSurface 上固定盖一层 8% 的 elevationOverlayColor（API 23 起；API 23 以下只有底色）
- 〔做法第 2 步〕material 1.14.0-alpha05 的 Theme.MaterialComponents（深色）弹出菜单背景是 colorSurface 上再盖一层固定 11% 的 elevationOverlayColor，不按高度公式算，API 23 起如此（API 23 以下只有 colorSurface）；MaterialComponents.Light 的弹出菜单只是 colorSurface。基线：深色 colorSurface #121212、叠加色 #FFFFFF，浅色 colorSurface #FFFFFF；应用另设时以应用的为准，目标侧用跟深浅模式走的资源
- 〔做法第 2 步〕ArkUI 侧：ResourceColor 的字符串可写 argb 格式（如 '#ff000000'）或 rgb 格式，number 也可按 rgb / argb 解析；颜色模式限定词目录（resources/dark）里的同名资源在深色模式下生效，跟深浅色走的颜色（含合成色）用 resources/base 与 resources/dark 同名资源承载
