# OutlinedTextField 转 TextInput 时显式写透明底与四角圆角描边，不沿用 filled 底色或默认灰底

## 何时使用

界面实现阶段，把 Compose Material3 OutlinedTextField 转成 ArkUI TextInput，确定容器底色、圆角与描边时

## 适用情境

源端用 androidx.compose.material3.OutlinedTextField，源码没有另传 colors、shape，可带 label 与 placeholder；目标 TextInput 不设 backgroundColor、borderRadius 时显示为胶囊形灰色底框，写者可能沿用 filled TextField 的容器底色（material3 1.3.0 起 surfaceContainerHighest，基线浅色 #E6E0E9、深色 #36343B；1.2.1 及以前 surfaceVariant，基线 #E7E0EC、#49454F），或只留目标默认外观、不写描边。

## 例外与边界

- 源码给 OutlinedTextField 传了 colors 或 shape 时按传入值写；源码类名是 TextField（filled）时不套本条，按 Compose M3 TextField 一条的 filled 外观实现

## 原因

OutlinedTextField 和 TextField 的区别在容器变体：前者透明底、四周描边，后者有底色和底部指示线。TextInput 自带灰色底框，不显式覆盖或套上 filled 的底色时，输入框成了实色填充框，和源端的细线描边框不同。

## 做法

1. 按源码类名定形态：OutlinedTextField 在 TextInput 上写 backgroundColor(Color.Transparent)，四角同半径圆角取 shapes.extraSmall（应用没改时 4dp）；描边未聚焦 1dp 取 colorScheme.outline、聚焦 2dp 取 colorScheme.primary（material3 1.0.0 至 1.5.0 的默认值相同；基线配色 outline 浅色 #79747E、深色 #938F99，primary 浅色 #6750A4、深色 #D0BCFF，应用传了自己的 colorScheme 时以应用的为准），颜色用随深浅色切换的资源承载。源端没用 Modifier 定高时，描边框最小高 56dp（OutlinedTextFieldDefaults.MinHeight，1.0.0、1.0.1 为 TextFieldDefaults.MinHeight），内容加上下各 16dp 内边距超过 56dp 时（如字体放大）随内容长高，TextInput 用 constraintSize({ minHeight: 56 }) 给 56vp 的最小高；源端定了高度时按源端的高度。圆角写进 border 的 radius，或让 borderRadius 写在 border() 之后，避免被不带 radius 的 border 重置成直角。
2. 聚焦与否用 TextInput 的 onFocus、onBlur 记录状态，按状态切换描边粗细与颜色；不用 stateStyles 的 focused 来切（多态样式的焦点态只在焦点激活态下生效，触屏点击会退出焦点激活态）。源端传了 isError = true 且 enabled 不为 false 时，描边不论聚焦与否都取 colorScheme.error（基线配色浅色 #B3261E、深色 #F2B8B5，应用传了自己的 colorScheme 时以应用的为准，同样用随深浅色切换的颜色资源承载），label 文字也取 error。不论是否出错，可用时描边粗细都按聚焦与否取 2dp、1dp。源端 enabled = false 时不论是否出错、是否聚焦，描边固定 1dp、颜色取 onSurface 的 12% 透明度，label 取 onSurface 的 38% 透明度。
3. 带 label 时按 label 与 placeholder 一条用常显 Text 承载字段名（源端缩小态的 label 位于描边上沿），源端 placeholder 仍放 TextInput 的 placeholder。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 依赖库 androidx.compose.material3:material3 1.0.0、1.0.1、1.1.0、1.1.1、1.1.2 与 material3-android 1.2.0、1.2.1、1.3.0、1.3.1、1.3.2、1.4.0、1.5.0-rc01、1.5.0（另比对 1.6.0-alpha03）（Google Maven 源码包）；安卓平台资源、框架源码不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 原因〕ArkUI TextInput 没设 backgroundColor、border 时，设备上显示为灰底的圆角框、没有描边；同页源端 OutlinedTextField 是透底的细线描边框。
- 〔适用情境 / 例外与边界〕Compose material3 filled TextField 不传 colors、shape 时（TextFieldDefaults 的默认值），容器底色 1.3.0 起为 surfaceContainerHighest（基线配色浅色 #E6E0E9、深色 #36343B），1.2.1 及以前为 surfaceVariant（#E7E0EC、#49454F），形状只圆上面两个角、半径 4dp（CornerExtraSmallTop）；应用另设 colorScheme、shapes 时以应用的为准；filled TextField 迁到目标侧时，这个底色用分浅色、深色两套取值的颜色资源承载，不写死单个色值。OutlinedTextField 不传 colors 时容器色在聚焦、未聚焦、出错、禁用各状态都是透明。
- 〔原因 / 做法第 1 步〕Compose material3 OutlinedTextField 不传 colors、shape 时（1.0.0 到 1.5.0 各正式版相同）：容器在各状态都透明；形状取 OutlinedTextFieldTokens.ContainerShape（CornerExtraSmall），即 MaterialTheme.shapes.extraSmall，Shapes() 默认 RoundedCornerShape(4dp)；可用且未出错时描边未聚焦 1dp 取 colorScheme.outline、聚焦 2dp 取 colorScheme.primary，粗细和颜色在两态间带动画过渡（isError 为 true 时颜色取 error、粗细仍按聚焦与否；enabled 为 false 时颜色取 onSurface 12% 透明度、固定 1dp）；应用改了 shapes.extraSmall 或 colorScheme 时以应用的为准。
- 〔做法第 1、2 步〕Compose material3 基线配色（lightColorScheme() / darkColorScheme() 的默认值，1.0.0 到 1.5.0 相同）：outline 浅色 #79747E、深色 #938F99；primary #6750A4、#D0BCFF；error #B3261E、#F2B8B5；onSurfaceVariant #49454F、#CAC4D0；onSurface 不同：1.3.0 起 #1D1B20、#E6E0E9，1.2.1 及以前 #1C1B1F、#E6E1E5。MaterialTheme 不传 colorScheme、外层也没有 MaterialTheme 时用 lightColorScheme()，不随系统深色模式切换；应用传了自己的 colorScheme 时以应用的为准。目标侧用分浅色、深色两套取值的颜色资源承载这些颜色，两套各按源端在该模式下实际取到的 colorScheme 填（源端 MaterialTheme 不传 colorScheme 时两套都填浅色那组），不写死单个色值。
- 〔做法第 1 步〕通用属性 border(value: BorderOptions)（首段 @since 7）里没写的宽度默认 0（不显示边框）、圆角半径默认 0、颜色默认 Color.Black；border 里缺省 color、radius 时，borderColor、borderRadius 要写在 border 之后才生效，写在 border 前面时不生效。borderRadius 默认单位 vp，可传 Length、BorderRadiuses 或 LocalizedBorderRadiuses。
- 〔做法第 1 步〕ArkUI TextInput 设了 backgroundColor(Color.Transparent)，并用 border 给 1vp 宽的描边和 4vp 圆角时，设备上显示为透底的细线描边框，默认的灰底不显示。
- 〔做法第 1 步〕Compose material3 OutlinedTextField 在调用方 modifier 之后接 defaultMinSize（OutlinedTextFieldDefaults.MinWidth 280dp、MinHeight 56dp，1.0.0、1.0.1 为 TextFieldDefaults 的同名常量）：调用方没用 Modifier 另设宽高时最小 280dp × 56dp，内容加内边距更大时随内容长大，另设了时按调用方的；输入区内边距没另设时四边 16dp。带 label 时组件顶上另加一段 padding 给缩小态 label 的上半截，56dp 的最小高不含这段：1.2.1 及以前固定 8dp，1.3.0 至 1.3.2 为 bodySmall 基线行高 16sp 的一半（按字体缩放换算成 dp），1.4.0 起取 MaterialTheme.typography.bodySmall 行高的一半（行高不是 sp 值时按 16sp）；1.4.0 起的 TextFieldState 重载把 label 放在 Above 时（1.5.0 起放在 Inside 时也一样）不加这段。
- 〔做法第 1 步〕TextInput 没设 padding 时默认上下 8vp、左右 16vp；开启下划线模式（showUnderline）时默认上下 12vp、左右 0；文档提示 padding 设为 0 时可把 borderRadius 设为 0 以免光标被截断。
- 〔做法第 2 步〕通用事件 onFocus(event: () => void) 与 onBlur(event: () => void)（首段 @since 8）在组件获焦、失焦时回调；TextInput、Button 这类有默认交互的组件默认可获焦，不用另设 focusable；Text、Image 默认不可获焦，要设 focusable(true) 才触发焦点事件。
- 〔做法第 2 步〕stateStyles(value: StateStyles)（首段 @since 8）的 focused 态只在焦点激活态下生效；焦点激活态默认隐藏，按外接键盘 Tab 键或调用 FocusController.activate(true) 才进入，发生触屏点击或鼠标左键点击时退出，手指点 TextInput 获焦的场景不在焦点激活态，focused 里的样式不生效。多态样式只支持通用属性，TextInput 的 backgroundColor 是组件私有属性，写在 stateStyles 里不生效（文档指向 attributeModifier）。
- 〔做法第 2 步〕Compose material3 OutlinedTextField（1.0.0 到 1.5.0）的描边色按 enabled 为 false → onSurface 12% 透明度、isError 为 true → error、聚焦 → primary、其余 → outline 的先后取；描边粗细只看聚焦与否（聚焦 2dp、未聚焦 1dp），isError 不影响粗细，enabled 为 false 时固定 1dp。
- 〔做法第 3 步〕Compose material3 OutlinedTextField 传了 label 时，label 缩小后压在描边上沿：描边在 label 处断开，断口宽为 label 宽加左右各 4dp；label 缩小态按起始对齐时（String / TextFieldValue 重载都是这样，1.4.0 起的 TextFieldState 重载 labelPosition 的 minimizedAlignment 默认也是起始），断口起点在内容起始内边距减 4dp 处（内边距没另设时 16dp，即距起始边 12dp），minimizedAlignment 另设成居中或末端时断口随 label 移动；String / TextFieldValue 重载未聚焦且输入为空时 label 以 bodyLarge 展开在输入区内，聚焦或有输入时缩成 bodySmall 移到描边上沿（1.0.0 到 1.5.0 相同）。
- 〔做法第 3 步〕Compose material3 TextField 与 OutlinedTextField 的 label 文字（1.0.0 到 1.5.0）：缩小态用 typography.bodySmall（基线 12sp、行高 16sp），展开态用 bodyLarge（基线 16sp、行高 24sp）；颜色按 enabled 为 false → onSurface 38% 透明度、isError 为 true → error、聚焦 → primary、其余 → onSurfaceVariant 的先后取（基线配色 onSurfaceVariant 浅色 #49454F、深色 #CAC4D0，primary #6750A4、#D0BCFF，error #B3261E、#F2B8B5，onSurface 1.3.0 起 #1D1B20、#E6E0E9，1.2.1 及以前 #1C1B1F、#E6E1E5）；字号行高是 1.0.0 与 1.5.0 的 TypeScaleTokens 基线值；应用另设 typography 或 colorScheme 时以应用的为准。目标侧用分浅色、深色两套取值的颜色资源承载这些颜色，两套各按源端在该模式下实际取到的 colorScheme 填（源端 MaterialTheme 不传 colorScheme 时两套都填浅色那组），不写死单个色值。
- 〔做法第 3 步〕Compose material3 TextField、OutlinedTextField 的 String / TextFieldValue 重载（1.0.0 到 1.5.0）传了 label 时，placeholder 只在聚焦且输入为空时显示，未聚焦的空字段只显示展开的 label；没传 label 时输入为空就显示 placeholder，不论聚焦与否；有输入时都不显示。1.4.0 起的 TextFieldState 重载可传 labelPosition，label 设为始终缩小（alwaysMinimize 或 isAlwaysMinimized 为 true）或放在 Above 时，输入为空就显示 placeholder。placeholder 文字用 bodyLarge，颜色取 onSurfaceVariant（禁用时 onSurface 38% 透明度）。
- 〔做法第 3 步〕TextInput 的 placeholder（TextInputOptions.placeholder?: ResourceStr）按文档是「无输入时的提示文本」：输入为空时显示，有输入后不显示，文档没有按是否聚焦区分；不设时没有提示文本；颜色用 placeholderColor(value: ResourceColor) 设，不设时跟随主题（Wearable 设备默认 '#99ffffff'），字体用 placeholderFont 设。
