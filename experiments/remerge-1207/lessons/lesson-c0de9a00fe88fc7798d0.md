<!-- lesson-c0de9a00fe88fc7798d0 · 由 lesson-c3a3797da8b412c31aa7 那组卡重新归并 · 新建 -->

# 源端显式指定半粗等字重且 ArkUI 无等值枚举成员时，按源数值设置文字字重

## 何时使用

界面实现、排版样式迁移或编译修复阶段，Compose 为文字显式指定 FontWeight，或 Android TextView 通过 android:textFontWeight 或带 weight 的 Typeface.create 指定字重，而目标用 ArkUI 的 fontWeight 表达时。

## 适用情境

字重可能写在 Compose Text 或段内 SpanStyle、共享 TextStyle、Android 布局或样式中。目标直接照搬源端枚举名，或在缺成员时用相邻枚举值，导致编译报错或文字变轻、变重。

## 例外与边界

- 目标属性已使用同一数值或等值枚举时沿用；源端单独指定了字体文件时保留该字体文件和其注册映射。
- 本机 API 23 声明下，源端精确值超出目标组件支持的范围，或源值为非整百数且目标组件只支持整百档时，保留源数值并登记能力缺口。

## 原因

Compose 的命名常量表示数值字重，ArkUI 枚举只命名了部分档位。把同名或近名成员当作字重会丢掉原值，目标属性实际接受的数值也取决于组件和是否启用可变字重。

## 做法

1. 源端明确给了字重，目标引用缺失的 FontWeight 成员或已换成不等值成员时，按源字重写入属性。100～900 的整百档直接写 fontWeight(原数值)，例如 Compose SemiBold 或 W600 写 fontWeight(600)，ExtraLight、Light、ExtraBold 分别写 200、300、800。
2. 按源样式的作用范围落值。整段在 Text 上设字重，Compose SpanStyle 只给局部加字重时在对应 ArkUI Span 上显式设置；单行或多行输入文字用 TextInput 或 TextArea 自己的 fontWeight。
3. 源端在 100～900 内用非整百整数，且目标是 Stage 模型 API 12 起的 Text、所用字体支持可变字重时，设置 fontWeight(原数值, { enableVariableFontWeight: true })。目标属性只收整百值或源值超出范围时按例外登记。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 android-36.1 源码，androidx.compose.ui:ui-text 1.0.0、ui-text-android 1.8.3 和 1.13.1（Google Maven 源码包）。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 原因 / 做法第 1、2、3 步〕Compose TextStyle 和 SpanStyle 的 fontWeight 使用 FontWeight(weight: Int)，接受 1～1000 的整数；W100 到 W900 对应各自的整百字重，别名 Thin、ExtraLight、Light、Normal、Medium、SemiBold、Bold、ExtraBold、Black 分别对应 100、200、300、400、500、600、700、800、900。
- 〔何时使用 / 做法第 1 步〕在 android-36.1 的 TextView 中，解析到非负的 android:textFontWeight 时，TextView 将该值限制在上限 1000 内，以 Typeface.create(typeface, weight, italic) 设置指定字重和斜体状态；若未指定数值，则走原有的 textStyle 分支。
- 〔标题 / 适用情境 / 例外与边界 / 原因 / 做法第 1 步〕ArkUI 内置 FontWeight 自 API 7 提供 Lighter（字重 100）、Normal 和 Regular（400）、Medium（500）、Bold（700）、Bolder（900），此枚举缺少字重为 200、300、600、800 的成员。
- 〔适用情境 / 做法第 1 步〕在目标编译使用的 ArkUI SDK 中，Text.fontWeight 引用 FontWeight.SemiBold 时，编译报该成员不存在。
- 〔做法第 1、2 步〕ArkUI 内置 Text 的 fontWeight(value: number | FontWeight | ResourceStr): TextAttribute 自 API 7 可设字重，Resource 入参自 API 20 支持；单参传 100～900 的整百数值时按该档设置文字粗细，数值越大越粗，超范围或非整百时取默认档 400，过大的字重在某些字体下可能截断。
- 〔做法第 1、2 步〕ArkUI 内置 Span 的 fontWeight(value: number | FontWeight | ResourceStr): SpanAttribute 自 API 7 可对当前文字段设置 100～900 的整百字重，Resource 入参自 API 20 支持；API 10 起，Span 只有在自己未设该属性时才继承父 Text 的字重。
- 〔做法第 1、2 步〕ArkUI 内置 TextInput 和 TextArea 自 API 7 均用 fontWeight(value: number | FontWeight | ResourceStr) 设置输入文字的粗细，分别返回 TextInputAttribute 和 TextAreaAttribute；两者均接受 100～900 的整百数值，Resource 入参自 API 20 支持，字重过大时部分字体可能截断。
- 〔例外与边界 / 做法第 3 步〕Stage 模型 API 12 起，ArkUI 内置 Text 的 fontWeight(weight: number | FontWeight | ResourceStr, options?: FontSettingOptions): TextAttribute 对可变字体使用 options.enableVariableFontWeight 为 true 时接受 100～900 的任意整数字重，否则仅接受整百数值，非法数值取 400；FontSettingOptions.enableVariableFontWeight?: boolean 不设时为 false，Resource 入参自 API 20 支持。
