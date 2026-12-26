# 连接样式 MaterialButtonToggleGroup 迁自绘行时，外框画在组容器、各段只画分隔线，逐段逐态取色

## 何时使用

界面实现阶段，把 MaterialButtonToggleGroup 写成 ArkUI 自定义行，确定段宽、描边、图标尺寸和选中/未选颜色时

## 适用情境

源布局是 spacing=0、组级 shapeAppearance 圆角的单选按钮组，段内为描边按钮（可能只有 app:icon），部分段按 layout_weight 均分、部分 wrap_content；样式没写 iconSize 和未选前景色。

## 原因

每段各画完整边框再靠父级圆角裁剪，两端描边被裁、段间线叠成双倍。段宽、图标尺寸和两态前景色由按钮样式链与主题决定，按习惯值或借名称相近的颜色角色填写会整条走样。

## 做法

1. 外框连同组圆角画在容器上（border 带 radius），各段只画分隔侧的一条线。
2. 无权重的 wrap_content 段宽从布局与按钮样式链的左右内边距、inset、图标尺寸与 iconPadding 推出（有文字再加文字宽；不小于样式链给的 minWidth；描边画在背景里、不另加宽）或对原版量，不填没有来源的数；图标尺寸先查布局与样式链的 iconSize：设了就用它、不照 drawable 固有尺寸；整条链和布局都没设时库按 drawable 固有尺寸画，画出来仍对照原版画面量。
3. 前景色逐段逐态定：某个按钮写的 app:iconTint 只作用于它，其余段按库的可勾选状态色或原版画面取。
4. 主题没覆写的 Material 角色色（如 colorOnSecondaryContainer）在主题对象里补这一角色，按库默认分浅深与动态色取值（material 1.13.0 起，colorOnPrimaryContainer、colorOnSecondaryContainer、colorOnTertiaryContainer、colorOnErrorContainer 这四个角色的浅色静态默认值在 Android API 35 起与 API 34 及以下不同，按要对齐的系统版本取），不用 colorOnSecondary 一类名称相近的角色顶替。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 android-36 平台资源；material 1.5.0～1.14.0（含 1.14.0-alpha05，资源与源码）；appcompat 1.7.1。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 原因〕material 的 MaterialButtonToggleGroup 在组间距为 0 时让相邻 MaterialButton 沿排列方向重叠一个描边宽（取两者 strokeWidth 中较小的），段间只有一条描边线（组间距为负时再多叠这段负值）；组间距大于 0 时不重叠、每段各有完整描边。组间距属性是 android:spacing（1.13.0 起有；应用布局与样式没另设时，库默认和 Widget.Material3.MaterialButtonToggleGroup 都是 0dp，material 1.14.0 的 Widget.Material3Expressive.MaterialButtonToggleGroup 是 2dp）；1.12.0 及更早没有该属性，一律重叠。
- 〔适用情境 / 做法第 1 步〕material 1.12.0 及更早，MaterialButtonToggleGroup 把中间各段的圆角置 0、只保留首末按钮自身形状（shapeAppearance/cornerRadius）的外侧两角，组上的 app:shapeAppearance 不起作用；1.13.0 起内侧圆角取组的 innerCornerSize（ToggleGroup 未设时为 0），组上设了 app:shapeAppearance 时首末两段的外侧圆角取它、未设时取按钮自身的。
- 〔适用情境 / 做法第 3 步〕MaterialButtonToggleGroup 把加入的每个 MaterialButton 置为可勾选（checkable=true）、文字限一行且超出在末尾省略，按钮颜色状态表按可勾选按钮取值。
- 〔做法第 2 步〕material 1.5.0～1.14.0 的样式值：Widget.Material3.Button.OutlinedButton 左右内边距 24dp、上下 inset 4dp、左右 inset 0、描边 1dp、iconPadding 4dp、整条链没有 iconSize；Widget.Material3.Button（实心）iconSize 18dp、iconPadding 8dp；Widget.MaterialComponents.Button.OutlinedButton 左右内边距 16dp、上下 inset 6dp、描边 1dp、iconPadding 4dp、没有 iconSize。Widget.Material3Expressive.* 样式的尺寸另成一套，不在此列。
- 〔做法第 2 步〕平台 android:Widget.Material.Button 给 minWidth 88dp、minHeight 48dp；MaterialButton 的 filled、outlined 样式经 Widget.AppCompat.Button 继承到它（样式链和布局都没另设 android:minWidth 时，wrap_content 的这类按钮宽不小于 88dp），图标按钮样式 Widget.Material3.Button.IconButton 另设为 20dp。
- 〔做法第 2 步〕布局没另设尺寸时，Widget.Material3.Button.IconButton（1.5.0～1.14.0）与其 Outlined 变体（1.7.0 起有，1.6.0 及更早未定义）的内边距四边 10dp、inset 四边 4dp（左右来自本样式，上下来自父样式）、iconSize 20dp、iconPadding 0、minWidth 20dp：wrap_content 时按钮视图 48×48dp，Outlined 的描边轮廓是 40×40dp。
- 〔做法第 2 步〕MaterialButton 的 iconSize 为 0（样式链与布局都没设）时按 drawable 固有宽高画图标，设了 iconSize 时宽高都取 iconSize。
- 〔做法第 2 步〕MaterialButton 把样式里的 inset 加进视图内边距，app:icon 作为 TextView 的复合图标另占内边距之内的位置；描边画在背景里，不增加按钮的测量宽高。
- 〔做法第 3 步〕material 的 Widget.Material3.Button.TextButton 与 OutlinedButton 用同一张状态色表给文字和图标着色（textColor 与 iconTint）：停用＝colorOnSurface 降透明度；不可勾选＝colorOnContainer（该样式链里是 colorPrimary）；选中＝colorOnSecondaryContainer；可勾选未选中＝colorOnSurface。某个按钮在布局里另写 app:iconTint 时只替换这个按钮自己的图标色。
- 〔做法第 3 步〕图标按钮样式（Widget.Material3.Button.IconButton 及 .Outlined）的图标状态色与文字按钮不同：material 1.7.0～1.14.0 可勾选未选中＝colorOnSurfaceVariant，选中或不可勾选＝colorPrimary，停用＝colorOnSurface 降透明度；1.5.0、1.6.0 的图标按钮没有自己的 iconTint，沿用文字按钮那张表。
- 〔做法第 3 步〕Material3 的文字、描边、图标按钮样式（material 1.14.0）：启用且选中的段背景是 colorSecondaryContainer；未选中段透明，停用的段即使选中背景也透明。描边样式的描边色启用时是 colorOutline、停用时是 colorOnSurface 12% 透明度。应用主题另设这些角色时以应用的为准。
- 〔做法第 3、4 步〕Theme.Material3.DayNight 默认值（material 1.11.0～1.14.0，应用主题与动态色都没另设时），浅色/深色：colorPrimary #6750a4/#d0bcff；colorOnSurface #1d1b20/#e6e0e9；colorOnSurfaceVariant #49454f/#cac4d0；colorSecondaryContainer #e8def8/#4a4458；colorOutline #79747e/#938f99。material 1.10.0 及更早的 colorOnSurface 是 #1c1b1f/#e6e1e5，其余四项相同。
- 〔做法第 4 步〕Theme.Material3.DayNight 里 colorOnSecondaryContainer 的库默认（应用主题没有覆写、没用动态色时）：浅色在 material 1.12.0 及更早恒为 #1d192b，1.13.0 起 Android API 34 及以下为 #1d192b、API 35 起（values-v35）为 #4a4458；深色为 #e8def8。
- 〔做法第 4 步〕应用启用了 Material 动态色（DynamicColors 覆盖层）时 colorOnSecondaryContainer 在 Android API 31 起不取静态值、随壁纸变化：material 1.11.0 起，浅色在 API 31～33 取系统色板 system_accent2_900、API 34 起取系统色 system_on_secondary_container_light，深色在 API 31～33 取 system_accent2_100、API 34 起取 system_on_secondary_container_dark；material 1.10.0 及更早在 API 31 起一律取 system_accent2_900（浅色）和 system_accent2_100（深色）。API 30 及以下仍取静态值。
- 〔做法第 4 步〕colorOnSecondary 是另一个角色：Theme.Material3.DayNight 库默认（应用主题没另设时）浅色 #ffffff、深色 #332d41，与 colorOnSecondaryContainer（浅色为深色字、深色为浅色字）明暗相反。
- 〔做法第 1 步〕通用属性 border(value: BorderOptions) 的宽度默认 0、颜色默认 Color.Black；自 API 9 起父节点的 border 画在子节点内容之上；border 里省略 color、radius 时，单独的 borderColor、borderRadius 要写在 border 之后才生效。
- 〔做法第 1 步〕BorderOptions 的 width 可按边给（EdgeWidths 的 left/right/top/bottom；API 12 起另有按 start/end 写的 LocalizedEdgeWidths，值为从 @kit.ArkUI 导入的 LengthMetrics，随 RTL 镜像），只给一侧时只画那一侧的线，color 同样可按边给。
- 〔原因 / 做法第 1 步〕容器的 borderRadius 不会自动裁掉子组件：clip(true)（默认 false）才把超出圆角范围的子组件内容裁掉。
- 〔原因 / 做法第 1 步〕横排各子项各画完整矩形边框、父容器用 borderRadius 加 clip 裁圆角时，两端圆角处子项的描边被裁掉，相邻两段的边线并排成两倍粗。
- 〔做法第 2 步〕Row 里未设 layoutWeight 的子组件先按自身尺寸占位，剩余宽度由设了 layoutWeight 的子组件按权重分配，带权重子组件自身写的宽度不起作用（最小尺寸约束仍有效）。
- 〔做法第 2、3 步〕Image 的 fillColor 只对 SVG 图源生效；PNG 图标换色用 colorFilter。
- 〔做法第 3、4 步〕资源目录 resources/dark 下的同名 color 在深色模式生效，用 $r 引用时随系统或应用的颜色模式取对应值；浅色值放 resources/base。
