<!-- lesson-1150c0c721e6dc0dede4 · 由 lesson-21db515a505be4845497 那组卡重新归并 · 改写库里的 lesson-1150c0c721e6dc0dede4 -->

# EditText 与 AppCompatEditText 默认背景按源主题状态绘制，分开保留下划线 inset 与文字内距

## 何时使用

界面转换时，未显式设 background 的 EditText 或 AppCompatEditText 被写成透明 TextInput、默认填充 TextInput 或靠底的一条边线，包括弹窗里的密码输入。

## 适用情境

源端样式通过 editTextBackground 提供状态背景和内距，密码或数字掩码框还可能由目标控件额外显示眼睛和清除控件。弹窗中行内校验提示会改变卡片高度。

## 例外与边界

- 源布局、style 或代码确实设了输入背景、显隐按钮或清除按钮时，逐项保留该源端覆盖。

## 原因

默认背景可以由 inset 包住九宫格图，图的内容框和控件外边界不同。目标自带的填充、圆角与输入装饰也有自己的默认值。

## 做法

1. 源 EditText 或 AppCompatEditText 未声明 background，目标只给了透明底、默认填充或满宽贴底线时，按有效 editTextBackground 复制状态背景和内容区。框架 Material 用 edit_text_material，AppCompat 用其 abc_edit_text_material。如果是覆盖后的 drawable，用实际资源的状态分支。
2. 两套默认 Material drawable 的上、下、左右 inset 分别为 10、7、4dp。依源状态在 inset 内画背景与下划线，文字 padding 用 inset 加 9-patch 内容区，线色按聚焦/按压的 colorControlActivated 与普通的 colorControlNormal 分别解析浅深主题。源端为 wrap_content 时以文字内容和实际内距定高度，多行最小高度保留 minLines 及实际行距，按源 gravity 放置文字。
3. 源端无相应装饰时显式覆盖 TextInput 的填充、圆角、内距、默认高度与光标。透明 TextInput 同时用 borderRadius(0)，光标颜色按有效 textCursorDrawable 解析成浅深主题资源。默认有清除按钮但源无该按钮时，支持 cancelButton 的普通样式设 { style: CancelButtonStyle.INVISIBLE }。
4. 没有显隐按钮的密码或数字掩码输入，保留相应 Password/NUMBERPASSWORD 输入类型并写 showPasswordIcon(false)。同一次修复中自写脚本查找同用途的输入类型和默认样式，只核脚本报出的遗漏。
5. 源代码另有 EditText.setError 时，将错误图标置于输入尾部，聚焦时在该字段锚定独立气泡并保留原校验时机。使用 TextWatcher 重设错误的按源重新求值，其余输入修改按源清除，气泡不占对话框行高。

## 可选检查

- 需要对齐输入框外观时目视对照两端截图，重点看右侧装饰、光标和聚焦/非聚焦下划线位置。

来源支持：5 张卡 · 已知 3 次迁移（部分未记录） · 已知 3 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 框架源码和平台资源 android-36.1；AppCompat 1.0.0、1.7.1、1.8.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 做法第 1、2 步〕框架 Material 的 Widget.Material.EditText 继承 Widget.EditText，未另设 background 和 gravity 时，背景取 editTextBackground、文字按 center_vertical。Material 浅深主题都使用 edit_text_material，默认 drawable 的上/下/左右 inset 为 10/7/4dp，九宫格分支通过 colorControlNormal 与 colorControlActivated 随主题和控件状态取色。
- 〔做法第 1、2 步〕AppCompat 的 Base.V7.Widget.AppCompat.EditText 在未覆盖背景时取 editTextBackground。已核 1.0.0、1.7.1、1.8.0 的 abc_edit_text_material 上 10dp、下 7dp、左右各 4dp，API 21 起选择态由内层 nine-patch 与 colorControlNormal/colorControlActivated 着色，禁用态另用 disabledAlpha，实际色随主题与应用覆写。
- 〔做法第 2 步〕Android TextView 的 wrap_content 高度含文本测高和 compoundPadding，minLines 以行高补足最小测高。内容短于分配区域时按已配置的垂直 gravity 算偏移。
- 〔做法第 3 步〕TextInput 的常规 padding 默认上/下 8vp、左右 16vp，下划线模式上/下 12vp、左右 0vp。padding 为 0 且保留圆角时边缘处光标可能被截断。TextInputAttribute.caretColor(value: ResourceColor): TextInputAttribute 自 API 7 起设置光标色，API 12 起也影响文字手柄颜色，未设置时常规设备默认 #007DFF，手表默认 #5EA1FF。
- 〔做法第 3 步〕TextInputAttribute.cancelButton(options: CancelButtonOptions): TextInputAttribute 自 API 11 起可用，API 18 起另有符号选项重载。默认 CancelButtonStyle.INPUT 是有输入时显示，INVISIBLE 隐藏，内联输入样式不支持此属性。
- 〔做法第 4 步〕TextInputAttribute.type(value: InputType): TextInputAttribute 自 API 7 起可选 Password，TextInputAttribute.showPasswordIcon(value: boolean): TextInputAttribute 自 API 9 起设置密码显隐图标，默认 TV 为 false、其他设备为 true，仅在 Password、NEWPASSWORD、NUMBERPASSWORD 型输入生效。
- 〔做法第 5 步〕EditText 继承的 TextView.setError(CharSequence) 设置输入框末端的错误图标，Editor 在聚焦时以独立 ErrorPopup 显示文案，失焦隐藏气泡。TextView 的用户编辑路径在本次输入未重设错误时清除旧错误。
