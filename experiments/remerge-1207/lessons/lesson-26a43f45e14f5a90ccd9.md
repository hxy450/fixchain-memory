<!-- lesson-26a43f45e14f5a90ccd9 · 由 lesson-bc5b8558ab086168b462 那组卡重新归并 · 新建 -->

# XML 显式引用 style 或 textAppearance 时，逐属性展开继承并应用本实例覆写，再写 ArkUI 修饰链

## 何时使用

源控件已选中 style、textAppearance 或组件样式属性，目标却沿用邻近控件的外观、给一组实例统一取值，或只迁了样式里的字号。

## 适用情境

常见于弹层按钮引用同一样式但各自覆写圆角，键盘同样式下按键大小不同，TextView 指定外观但未写颜色，以及列表的标题、副文或进度轨道来自引用样式。

## 例外与边界

- 源控件没有选择样式，相关属性全由控件或主题隐式默认值提供时，使用隐式样式经验处理。自定义属性以控件实际读取的 attr 为准，普通布局参数或背景 drawable 则按各自来源映射。
- 已有目标取值同时保留本实例显式覆盖和状态或主题分支时，保留该映射。用于固定行数的 android:lines 走行数上下限的做法。

## 原因

Android 在属性读取时会合并选中的样式、主题回退和本实例覆写，文字外观又先于 TextView 自身属性应用。复用同一套修饰链、抄相邻圆角或只取字号，会丢掉实际生效值。

## 做法

1. 识别源 XML 的 style、textAppearance 或组件默认样式属性指向了具体定义且目标漏项或合并实例。按生效主题与资源配置展开 style 和 parent 链，每个属性取本实例 XML 显式值，其余保留样式值；源端存在运行时 setter 时按它的分支覆盖。
2. 按钮形状按本实例生效的圆角、尺寸和渐变写修饰链。自定义圆角属性须确实被控件读取，shape drawable 则取其实际圆角。用 .borderRadius 传入源半径，分别保留显式覆写的胶囊、外卡与相邻按钮的形状。需要描边时把半径一并放进 .border 的 radius。渐变保持实际色序、方向及浅深两态。
3. 文字同时映射字体、字号、字重、字距、行高、行数上限与字色中源端实际声明的项；逐键显式 textSize 传到对应实例。用 fontFamily、fontSize、fontWeight、lineHeight、maxLines 和 fontColor 分别落实，Android letterSpacing 的 em 值先乘该文字有效字号，传入 ArkUI letterSpacing 的长度字符串。
4. 源明确引用 ?android:attr/textAppearanceMedium、TextView 未覆写文字大小和颜色时，取解析后的整个 Medium 外观。android-36.1 的 Material 系与 AppCompat 走平台 Material 父主题且无主题覆盖时，启用普通态为 18sp 和 textColorSecondary（浅 #99000000、深 #B3FFFFFF），用成对颜色资源。Holo 的 Medium 为 18sp 和 textColorPrimary（浅 #FF000000、深 #FFF3F3F3）。其他主题、祖先覆盖、限定词与状态色按各自解析链保留。
5. Material 线性进度条样式给了 trackColor 时，把解析后的轨道色绑到 ArkUI Linear Progress 的 .backgroundColor，选中行底色仍写外层容器。样式未给 trackColor 时按所用库的回退。Material 1.12.0 / 1.14.0 将首个 indicatorColor 的透明度乘主题 disabledAlpha，主题缺该项时使用 0.2。深浅色、透明度及行状态各自保留源值。

## 可选检查

- 自己写脚本批量比较源实例的展开值与目标修饰链，只看报出的值和缺项。

来源支持：4 张卡 · 4 次迁移 · 4 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台源码和资源 android-36.1；appcompat 1.0.0、1.7.1、1.8.0；material 1.0.0、1.12.0、1.14.0（无本机缓存，取 Google Maven）。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 原因 / 做法第 1、2、3、4 步〕通过 Theme.obtainStyledAttributes 取属性时，实例 AttributeSet 显式属性优先于 XML style，之后才是 defStyleAttr/defStyleRes 和主题基值；TextView 构造先读 textAppearance，实例合并后的 TextView 文本属性最后读取和应用。
- 〔做法第 2 步〕GradientDrawable 的 shape 资源可在 size 指定宽高，在 corners 指定统一或分角半径，在 gradient 指定渐变色及角度；这些字段由该 drawable 解析，与承载 View 的布局宽高分开。
- 〔做法第 2 步〕ArkUI borderRadius(value: Length | BorderRadiuses | LocalizedBorderRadiuses): T 从 API 7 起设置圆角；数值单位为 vp，统一圆角受组件尺寸限制。border(value: BorderOptions): T 可在同一参数中设置 width、color 和 radius。
- 〔做法第 2 步〕CommonMethod.linearGradient(value: LinearGradientOptions): T 自 API 7 起按方向和色标绘制线性渐变；LinearGradientOptions.colors 的每项为 [ResourceColor, number]，第二项是色标位置。
- 〔做法第 3、4 步〕TextAttribute.fontFamily(value: string | Resource): TextAttribute、fontSize(value: number | string | Resource): TextAttribute、fontColor(value: ResourceColor): TextAttribute、fontWeight(value: number | FontWeight | ResourceStr): TextAttribute 均自 API 7 起提供，分别设置字体、字号、文字颜色和字重；fontSize 的数值单位为 fp，FontWeight.Medium 对应 500。
- 〔做法第 3 步〕ArkUI TextAttribute.letterSpacing(value: number | ResourceStr): TextAttribute 从 API 7 起接收以 fp 表示的长度值，字符串可显式带单位，API 20 起还接收资源类型；TextAttribute.lineHeight(value: number | string | Resource): TextAttribute 从 API 7 起接收 fp 数值或带单位字符串，和有效 lineHeightMultiple 同设时由后者决定行高；maxLines(value: number): TextAttribute 从 API 7 起限制可见行数。
- 〔做法第 3 步〕Material 1.12.0、1.14.0 中 TextAppearance.Material3.LabelSmall 继承 LabelSmall typescale；未覆盖该样式时，字号 11sp、plain medium 字体、字距 0.04545455em、行高 16sp，约合 0.5sp 字距。
- 〔例外与边界 / 做法第 4 步〕AppCompat 1.0.0、1.7.1、1.8.0 的 TextAppearance.AppCompat.Medium 在基础资源中取 18sp 和 android:textColorSecondary，values-v21 里的 Base.TextAppearance.AppCompat.Medium 改继承平台 TextAppearance.Material.Medium；这三个版本在 API 25 起的标准 Theme.AppCompat.Light、Theme.AppCompat 的父链分别落到平台 Material 的浅色、深色 NoActionBar 主题，DayNight 的 night 变体选深色父链。
- 〔做法第 4 步〕在 android-36.1 的 Theme.Material.Light / Theme.Material 且主题链、控件样式和实例均无覆写时，textAppearanceMedium → TextAppearance.Material.Medium → 18sp 与 textColorSecondary；其启用普通态经 text_color_secondary 的前景色与透明度解析为浅色黑 × 0.60（#99000000）、深色白 × 0.70（#B3FFFFFF）。禁用态取选择器的 disabledAlpha 项。
- 〔做法第 4 步〕在 android-36.1 的 Theme.Holo.Light / Theme.Holo 且无主题或控件覆写时，textAppearanceMedium 回到平台 TextAppearance.Medium 的 18sp 和 textColorPrimary；启用普通态浅 #FF000000、深 #FFF3F3F3，其他状态由 primary_text_holo 选择器解析。
- 〔做法第 2、4、5 步〕ArkUI 的 $r('app.color.资源名') 以当前资源配置解析颜色；dark 下有匹配的同名键时命中该键，缺少限定配置的同名项时回到 base。
- 〔原因 / 做法第 5 步〕Material 1.12.0、1.14.0 的 BaseProgressIndicatorSpec 有 trackColor 时直接使用其颜色。缺省时用首个 indicatorColor，将其 alpha 与主题 android:disabledAlpha 合成。主题缺该项时回退到 0.2。标准 Material3 线性样式可直接给出 trackColor。
- 〔做法第 5 步〕Progress 的 backgroundColor(value: ResourceColor): T 用在 Linear Progress 上时指定进度底轨颜色；同名属性用在包裹容器上时指定包含 Progress 的整块背景。
- 〔做法第 3 步〕Android TextView.setLetterSpacing(float letterSpacing) 的参数以 em 表示，按该文字的字号换算到长度。
