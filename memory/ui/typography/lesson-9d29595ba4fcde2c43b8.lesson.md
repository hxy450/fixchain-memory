# 偏好对话框省略按钮文案时，按有效控件样式和代码取按钮资源

ID：`lesson-9d29595ba4fcde2c43b8` · 版本：1

[本主题](index.md)

## 何时使用

源的 ListPreference、EditTextPreference 或自定义 DialogPreference 未在 XML 填 positiveButtonText 或 negativeButtonText，目标却用同名或近义的应用 OK、Cancel、Confirm。某个按钮不显示时也要保留实际缺省行为。

## 适用情境

用于迁移偏好对话框按钮的文案来源和是否显示，按有效主题、库或框架版本与运行时构造方式分别解析。

## 例外与边界

- XML、实际 style、构造或 onPrepareDialogBuilder 已覆盖按钮时，以实际覆盖值和显隐为准。普通 AlertDialog.Builder 只有实际设置的按钮才进入此映射。

## 原因

偏好构造函数会从有效样式取按钮文案，某些子类还会把某一按钮置空。同名应用串可能来自另一词条，错误复用会换掉翻译或添出原先没有的按钮。

## 做法

1. 源省略 XML 按钮属性而目标打算用应用同名串时，先从实际偏好类型、构造默认样式、主题覆盖和 builder 重载解析正负按钮。源代码显式设值、置空或改变点击提交方式时落对应分支。
2. 平台默认 Preference.DialogPreference 及其未覆写按钮的子样式，用 Android 框架 string/ok、string/cancel。采用默认 YesNoPreference 时用框架 yes、no。标准单选 ListPreference 的 builder 取消正按钮时，保留点选提交和单独的取消按钮；输入框保留源实际正负按钮。AndroidX 走实际依赖 AAR 生效样式和 DialogFragment 回调。
3. 目标可定义独立的框架来源资源，如 android_ok、android_cancel，按源实际配置中的对应词条填值并绑定到相同按钮角色。只把框架显式值或指定默认值迁入，原覆盖继续用它真正引用的词条。

## 可选检查

- 同一地区分别打开单选与输入偏好，检查按钮数、正负键的实际译文，以及点击选项和取消时是否提交。

来源支持：1 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-4975883d1d11fd0cde40](../../../store/cases/case-4975883d1d11fd0cde40/0cbae8e20f5bd3848fc7a4f8b031a2b561d36847d51971cfc247091be63c2654.json) · 结论：diagnosis, recommendation:3
  卡片版本：`0cbae8e20f5bd3848fc7a4f8b031a2b561d36847d51971cfc247091be63c2654`
