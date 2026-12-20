# 源 TextField/OutlinedTextField 的 label 用常显 Text，不放进 placeholder（有值即消失）

## 何时使用

界面实现阶段，把带 label 的 Compose TextField/OutlinedTextField 转成 ArkUI TextInput 时；修编译时处理目标 SDK 不存在的 TextInput label 接口（报 TextInputAttribute 没有 label）时

## 适用情境

源端输入框的 label 槽传字段名，value 绑定当前值，可能另传 placeholder；表单会回填已有值（编辑页）或由用户输入。ArkUI TextInput(TextInputOptions) 只有 placeholder、text、controller 三项，placeholder 只在没有输入时显示；写者可能先写出不存在的 .label() 引发编译错误。

## 例外与边界

- 源端只传 placeholder、没有 label 时，文案放 TextInput 的 placeholder 就是对的

## 原因

label 是字段名，有值或聚焦时缩到上沿仍然可见；placeholder 只在空值时出现。把 label 改放进 placeholder，或修编译时删掉 label、只留源端原有的 placeholder，空表单看着正常，一输入或回填已有值字段名就消失。accessibilityText 只给读屏，不能代替可见的字段名。

## 做法

1. 按源参数分三个角色落实：label → 常显 Text（位置随源组件变体：filled TextField 画在容器内，见 Compose M3 TextField 一条；OutlinedTextField 的缩小态在描边上沿）；value → TextInput 的 text；源端 placeholder → TextInput 的 placeholder。TextInput 的 placeholder 在输入为空时显示，文档没有按焦点区分；源端没传 label 时 Compose 也是输入为空就显示 placeholder、不论聚焦与否，两边一致。源端带 label 时 Compose 只在聚焦且输入为空时显示 placeholder（未聚焦的空字段只显示展开的 label；material3 1.4.0 起的 TextFieldState 重载把 labelPosition 设为始终缩小或 Above 时例外，输入为空就显示），要一致时用 onFocus、onBlur 记录焦点，未聚焦时 placeholder 传空字符串。源端没传 placeholder 时，不拿 label 文案补成 placeholder。
2. 修编译遇到 TextInput 没有 label 接口时，同样补独立 Text 承载 label，不把 label 挪进 placeholder，也不直接删掉。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 依赖库 androidx.compose.material3:material3 1.0.0、1.0.1、1.1.0、1.1.1、1.1.2 与 material3-android 1.2.0、1.2.1、1.3.0、1.3.1、1.3.2、1.4.0、1.5.0-rc01、1.5.0（另比对 1.6.0-alpha03）（Google Maven 源码包）；安卓平台资源、框架源码不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔何时使用 / 适用情境 / 做法第 2 步〕TextInput(value?: TextInputOptions)：TextInputOptions 只有 placeholder?: ResourceStr、text?: ResourceStr（首段 @since 7）和 controller?: TextInputController（首段 @since 8）三项，text 从 API 10 起支持 $$、API 18 起支持 !! 双向绑定；本机 SDK（API 23）的组件声明里没有名为 label 的属性方法，TextInputAttribute 和通用属性 CommonMethod 都没有。
- 〔何时使用 / 做法第 2 步〕在 TextInput 上调用 .label(...) 时编译报 TextInputAttribute 没有 label（卡里工程的目标 SDK 为 26.0.0，超出本机 SDK 的 API 23）。
- 〔适用情境 / 原因 / 做法第 1 步〕TextInput 的 placeholder（TextInputOptions.placeholder?: ResourceStr）按文档是「无输入时的提示文本」：输入为空时显示，有输入后不显示，文档没有按是否聚焦区分；不设时没有提示文本；颜色用 placeholderColor(value: ResourceColor) 设，不设时跟随主题（Wearable 设备默认 '#99ffffff'），字体用 placeholderFont 设。
- 〔原因〕TextInput 回填了已有值时，放在 placeholder 里的字段名在设备上看不到；同页源端带 label 的输入框有值时仍显示字段名。
- 〔原因 / 做法第 1 步〕Compose material3 TextField、OutlinedTextField 的 String / TextFieldValue 重载传了 label 时（1.0.0 到 1.5.0）：未聚焦且输入为空时 label 以 bodyLarge 展开在输入区内；聚焦或有输入时缩成 bodySmall 移到上方（filled TextField 在容器内顶部，OutlinedTextField 压在描边上沿、描边在 label 处断开），有值时一直可见。1.4.0 起的 TextFieldState 重载把 labelPosition 设为始终缩小或 Above 时，label 不展开、一直在上方。
- 〔原因 / 做法第 1 步〕Compose material3 TextField、OutlinedTextField 的 String / TextFieldValue 重载（1.0.0 到 1.5.0）传了 label 时，placeholder 只在聚焦且输入为空时显示，未聚焦的空字段只显示展开的 label；没传 label 时输入为空就显示 placeholder，不论聚焦与否；有输入时都不显示。1.4.0 起的 TextFieldState 重载可传 labelPosition，label 设为始终缩小（alwaysMinimize 或 isAlwaysMinimized 为 true）或放在 Above 时，输入为空就显示 placeholder。placeholder 文字用 bodyLarge，颜色取 onSurfaceVariant（禁用时 onSurface 38% 透明度）。
- 〔做法第 1 步〕Compose material3 TextField 与 OutlinedTextField 的 label 文字（1.0.0 到 1.5.0）：缩小态用 typography.bodySmall（基线 12sp、行高 16sp），展开态用 bodyLarge（基线 16sp、行高 24sp）；颜色按 enabled 为 false → onSurface 38% 透明度、isError 为 true → error、聚焦 → primary、其余 → onSurfaceVariant 的先后取（基线配色 onSurfaceVariant 浅色 #49454F、深色 #CAC4D0，primary #6750A4、#D0BCFF，error #B3261E、#F2B8B5，onSurface 1.3.0 起 #1D1B20、#E6E0E9，1.2.1 及以前 #1C1B1F、#E6E1E5）；字号行高是 1.0.0 与 1.5.0 的 TypeScaleTokens 基线值；应用另设 typography 或 colorScheme 时以应用的为准。目标侧用分浅色、深色两套取值的颜色资源承载这些颜色，两套各按源端在该模式下实际取到的 colorScheme 填（源端 MaterialTheme 不传 colorScheme 时两套都填浅色那组），不写死单个色值。
- 〔原因〕通用属性 accessibilityText(value: string)（首段 @since 10；API 12 起另有 accessibilityText(text: Resource)）设无障碍文本，文档写的作用都是屏幕朗读时的播报：组件没有文本时朗读播报它，组件同时有文本属性时朗读只播报无障碍文本；默认值为空字符串。
- 〔做法第 1 步〕通用事件 onFocus(event: () => void) 与 onBlur(event: () => void)（首段 @since 8）在组件获焦、失焦时回调；TextInput、Button 这类有默认交互的组件默认可获焦，不用另设 focusable；Text、Image 默认不可获焦，要设 focusable(true) 才触发焦点事件。
