# 源 SearchView 作为展开的工具栏 actionView 时，按当前栏绘制搜索背景、图标与提示文字

ID：`lesson-7da36ee792f8f65ce4fa` · 版本：1

[本主题](index.md)

## 何时使用

菜单把 SearchView 放在 Toolbar 的 actionView 中。源码实际搜索槽没有填色胶囊，目标 ArkUI Search 却沿用兄弟页的 surface 填充、默认提示色或默认搜索图标时适用。

## 适用情境

用于工具栏内搜索动作展开后的外观，不同页面各自解析菜单、actionView 控件的样式与有效主题。

## 例外与边界

- 源 search/query 背景或图标明确由主题、样式或代码设置时沿用其可见装饰；独立搜索卡或非展开 actionView 按各自真实结构。目标的可见背景、色与节点已等效时沿用。

## 原因

源工具栏提供整体底色，搜索 actionView 的内部图标、提示和底图又各有自己的生效属性。套用独立搜索栏外壳会多出一层胶囊，并使文字与栏底对比失真。

## 做法

1. 先看当前页菜单、展开的 actionView 布局与 widget 主题，取实际搜索槽的有效填充、图标、提示和清除行为。源槽实际与栏共底时，将 ArkUI Search 的背景设 Color.Transparent，复用栏底。
2. 源内联放大镜同栏图标时用同角色的深浅资源，API 10 起可直接给 Search.searchIcon 传实际 color 与图标源；源使用装饰图或旧 SDK 时沿用等效的自绘行。用 placeholderColor 绑定当前控件有效 textColorHint 的深浅两值，源实际保留清除或按钮时保留其交互。

## 可选检查

- 比较展开后浅色、深色两档的底色、图标和提示，以及实际有输入后的清除入口。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-f226842558d82e3f3ad9](../../../store/cases/case-f226842558d82e3f3ad9/1ae9be15ea67757c6cc912d634ea8b20b6d5e09d750e9e93dd6fa6131ccf14a7.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`1ae9be15ea67757c6cc912d634ea8b20b6d5e09d750e9e93dd6fa6131ccf14a7`
