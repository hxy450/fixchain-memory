# 菜单或下拉行的图标要按主题色着色时，用自定义行里的 Image.fillColor，不把 SVG 直传给菜单项

ID：`lesson-531fbbbe735c34ea3e26` · 版本：1

[本主题](index.md)

## 何时使用

界面实现阶段，为带图标的下拉或菜单行选定承载组件时

## 适用情境

源端菜单或下拉行的图标（drawableStart 或 item 图标）在矢量自身或布局上引用主题色，转换后的 SVG 只有占位色；目标准备用 bindMenu 的 MenuElement 数组或 MenuItem 的 startIcon。

## 例外与边界

- 图标资源自带的颜色就是源端显示色（没有主题着色）时，可直接传给系统菜单

## 原因

MenuElement 的 icon 与 MenuItem 的 startIcon 参数只收资源、没有填充色设置，占位色原样显示，深色下可能看不见。

## 做法

1. 改用 CustomBuilder 菜单或弹层的自定义行，行内 Image 设 .fillColor(对应的主题色资源)。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-65910be07b1cd8a7a7ba](../../../store/cases/case-65910be07b1cd8a7a7ba/7d5548c6376368a57ce51638b835ad98821abde535f999c45481789ef1582136.json) · 结论：diagnosis, recommendation:2
  卡片版本：`7d5548c6376368a57ce51638b835ad98821abde535f999c45481789ef1582136`
