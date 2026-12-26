# 源端是 ExposedDropdownMenu 或联想输入下拉时，用 bindPopup 画同宽无箭头列表，不套默认系统菜单

ID：`lesson-749a95f1b969ac9da4a7` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，为 Material 下拉选择框或联想输入下拉确定 ArkUI 弹出容器、宽度、外观与条目内容时

## 适用情境

源端用 TextInputLayout.ExposedDropdownMenu 或 MaterialAutoCompleteTextView，配自定义行布局或 ArrayAdapter，行内可能有 ?attr 着色图标；目标准备用 bindMenu(MenuElement[])，或不设箭头与宽度的 bindPopup。

## 原因

系统菜单和默认气泡的箭头、宽度、底色与行距跟库下拉不同，MenuElement 的图标只收资源、不能在使用处指定填充色。自定义适配器的过滤字段只决定匹配哪些项，不决定条目显示什么。

## 做法

1. 用 bindPopup 自绘列表并显式写 enableArrow:false（默认带箭头）、width 取锚点输入框实测宽、targetSpace:0、mask:false；popupColor、圆角按源弹层外观显式写（CustomPopupOptions 默认值为透明加模糊、圆角 20vp），写 popupColor 的同时写 backgroundBlurStyle: BlurStyle.NONE 去掉模糊填充；锚点组件底部含辅助或错误行占位时用 offset 抵掉。
2. 条目按源行布局画：ArrayAdapter<对象> 没有重写 getView 时显示对象的 toString()；行内 ?attr 着色图标在 Image 上写 fillColor。
3. 下拉选择框展开时画聚焦描边并翻转末端箭头，行高对照原版。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-0818122ee15c227dbdd8](../../../store/cases/case-0818122ee15c227dbdd8/2c4065557366e5b392febe2f4762d15704bd25c981999b5fa66ab3168b7982bc.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`2c4065557366e5b392febe2f4762d15704bd25c981999b5fa66ab3168b7982bc`
- [case-3afa41215e6d7b91da90](../../../store/cases/case-3afa41215e6d7b91da90/9af8c6d63f9150c8ed1119a9b5226c752831eefdc0c1cf47db3974aa341f92ca.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`9af8c6d63f9150c8ed1119a9b5226c752831eefdc0c1cf47db3974aa341f92ca`
