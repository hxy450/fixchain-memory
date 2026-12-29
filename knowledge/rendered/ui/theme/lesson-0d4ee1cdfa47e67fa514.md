# 用脚本从依赖库 values.xml 取样式属性时按 XML 元素与 parent 链解析，不按字符串切片

## 何时使用

规格提取或界面实现阶段，用脚本从 AAR 或合并 values.xml 里取样式的文字色、字号、尺寸时

## 适用情境

源布局控件只引用依赖库的 TextAppearance 或组件样式，属性要沿库样式父链取；准备用文本查找从大的 values.xml 里截出某个 style。

## 原因

库里大量样式是自闭合的 style 元素，从样式名查找到下一个结束标签再截取，会把后面样式的 item 记到它名下，解析结果看似有出处实则串了样式。

## 做法

1. 用 XML 解析器按 name 取 style 元素，沿 parent（没写 parent 时按名字的点号前缀，写成 parent="" 的没有父样式）逐级查到属性为止（values-v21 等限定目录里的同名 style 会整条换掉默认那份，parent 和 item 都可能不同：限定目录要一起查，按源端的运行配置（API 级别、深浅模式、屏幕尺寸）命中的那一份走；android: 开头的父样式到 Android SDK 平台资源里查），不用字符串 find 到下一个 </style> 切片。
2. 几个不同字阶解析出同一条与字阶无关的 textColor（如别的组件的 macro）时按解析串了样式处理。例：material 1.14.0-alpha05 的 TextAppearance.Material3.BodyMedium 父链上的文字色来自 AppCompat.Body1 的 ?android:textColorPrimary，LabelSmall 经 AppCompat.Caption 取 textColorSecondary；换版本按所依赖版本的父链取。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 平台资源 android-36；appcompat 1.7.0/1.8.0、material 1.5.0/1.10.0/1.11.0/1.13.0/1.14.0-alpha05/1.14.0；aapt2 与 TextView 源码取 AOSP main。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕material 1.14.0-alpha05 AAR 内的 values.xml 里，TextAppearance.Material3.BodyMedium、TextAppearance.Material3.LabelSmall 这类样式是只带 parent、没有 item 的自闭合 <style …/> 元素，元素本身没有 </style> 结束标签
- 〔做法第 1 步〕AAPT2 解析 <style>：写了非空 parent 就用它；写成 parent="" 时没有父样式、也不按名字推断；没写 parent 属性时，取名字里最后一个点之前的部分作父样式
- 〔做法第 1 步〕appcompat 1.7.0 与 1.8.0 的 Base.TextAppearance.AppCompat.Body1、.Body2、.Caption 在 values/ 里自带 android:textColor（Body1、Body2 为 ?android:textColorPrimary，Caption 为 ?android:textColorSecondary）；values-v21 把这几个同名样式改成 parent=android:TextAppearance.Material.Body1、.Body2、.Caption 且不带 textColor，API 21 起颜色取自框架样式（对应的仍分别是 ?attr/textColorPrimary、?attr/textColorSecondary）
- 〔做法第 2 步〕样式 item 的值可以写成 @macro/<名字>，含义在同名的 <macro> 元素里（不是 <color> 或 <style>），展开后才是实际引用；AAPT2 只允许 <macro> 声明在不带限定的 values/ 目录里。material 1.14.0-alpha05 的 m3_comp_time_picker_headline_color 展开为 ?attr/colorOnSurfaceVariant
- 〔做法第 2 步〕material 1.13.0、1.14.0-alpha05、1.14.0：TextAppearance.Material3.BodyMedium 经 M3.Sys.Typescale.BodyMedium（不设 textColor）到 TextAppearance.AppCompat.Body1，颜色为 textColorPrimary；TextAppearance.Material3.LabelSmall 经 M3.Sys.Typescale.LabelSmall 到 TextAppearance.AppCompat.Caption，颜色为 textColorSecondary（布局、控件 style 与主题没另写 textColor，应用也没改写这些库样式时）
- 〔做法第 2 步〕material 1.13.0、1.14.0-alpha05、1.14.0 的同族字阶（布局、控件 style 与主题没另写 textColor，应用也没改写这些库样式时）：BodyLarge、LabelLarge、TitleLarge、TitleMedium、TitleSmall、HeadlineSmall、HeadlineMedium 解析到 ?attr/textColorPrimary；BodySmall、LabelMedium、DisplayLarge、DisplayMedium、DisplaySmall、HeadlineLarge 解析到 ?attr/textColorSecondary（三个 Display 和 HeadlineLarge 经 TextAppearance.AppCompat.Display* 落到次要文字色）
- 〔做法第 2 步〕material 1.5.0 的父链和 1.14.0 不同：TextAppearance.Material3.BodyMedium 的 parent 是 TextAppearance.MaterialComponents.Body2，LabelSmall 的 parent 是 Base.TextAppearance.Material3.LabelSmall，链的末端仍分别落到 AppCompat.Body1 与 AppCompat.Caption
- 〔适用情境〕TextView 先读 textAppearance 指向的样式，再读布局、style 和主题 textViewStyle 里直接写的属性（主题里直接写的 android:textColor 也算在内）；后者写了 textColor 时盖过 textAppearance 里的 textColor
- 〔做法第 2 步〕material 1.11.0 起（核到 1.14.0）基线配色、应用主题没有另设 android:textColorPrimary / textColorSecondary 时：Theme.Material3.Light 下 textColorPrimary 为 #1D1B20、textColorSecondary 为 #49454F，Theme.Material3.Dark 下分别为 #E6E0E9、#CAC4D0（DayNight 按日夜取一支）；material 1.5.0 到 1.10.0 的 textColorPrimary 是浅色 #1C1B1F、深色 #E6E1E5，textColorSecondary 同上。套用 Material3 动态取色时 API 31 起改取系统动态色。Theme.MaterialComponents 系不另设这两项，取平台框架主题的值（android-36 资源下浅色为黑 87%、黑 60%，深色为白、白 70%；旧版框架的透明度可能不同）。应用另设时以应用的为准，目标侧用 resources/base 与 resources/dark 同名的颜色资源（或应用自己的主题色机制）承载，不写死单个字面值
- 〔做法第 2 步〕material 1.14.0-alpha05 的 Theme.Material3 里，textColorPrimary / textColorSecondary 是指向颜色资源（m3_sys_color_*_on_surface、*_on_surface_variant）的状态列表，不经 ?attr/colorOnSurface、?attr/colorOnSurfaceVariant：应用只覆盖后两个主题属性时，这条链上的文字色不跟着变
