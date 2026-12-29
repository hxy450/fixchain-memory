# View 体系带 android:hint 的 TextInputLayout：hint 做常显浮动标签，下拉样式补末端箭头

ID：`lesson-773aaf04b7ec2bd3b124` · 版本：2

[本主题](index.md)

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

## 来源（按需复核）

- [case-6f21a0f40b918fdbb1c3](../../../store/cases/case-6f21a0f40b918fdbb1c3/dcd06d4954020c125f0d5aeefd1faa320394ada3d8ee063ae13d41d4f8ab198e.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`dcd06d4954020c125f0d5aeefd1faa320394ada3d8ee063ae13d41d4f8ab198e`
