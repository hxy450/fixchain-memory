# 运行快照在空数据、无选择或未登录状态采集时，菜单与操作项按源菜单资源和可见条件实现，不按快照删项

ID：`lesson-fc180f869ee67dfc9449` · 版本：3

[本主题](index.md)

## 何时使用

页面转换阶段，依据运行快照与源码菜单资源确定溢出菜单、多选菜单或工具栏包含哪些项时；功能切片实现菜单分派类验收项时

## 适用情境

源菜单项在 onPrepareMenu/onCreateMenu 一类回调里按数据条件显隐（如有行时才显示预览），可用的运行快照是在空集合、无选择或未登录状态下采集的，快照菜单缺少这些条件项。 也包括菜单 XML 把条目声明为默认隐藏（android:visible="false"），代码在创建或准备菜单时按偏好（如开发者模式）setVisible(true)；或布局把条目声明为默认隐藏（android:visibility="gone" 或 "invisible"），代码按条件 setVisibility(View.VISIBLE)；两种情形快照里都看不到该项。

## 原因

快照只反映采集时的数据状态，条件项被隐藏就不在快照里；照快照逐项抄写会删掉源端有数据时才出现的入口，后续切片只替换已有占位也补不回来。

## 做法

1. 把快照菜单与源菜单 XML、onPrepare/onCreate 回调逐项对照；快照缺少的项先查可见条件，按同一条件实现（如有行才显示），当场接不上的登记占位。 默认隐藏、由代码按条件显示的项同样按该条件实现，不因 XML 默认隐藏就省略；条件依赖的偏好、文字资源与选中分派一并列入接线交接。
2. 功能切片实现菜单分派类验收项（预览、撤销、编辑）时，先确认页面上有对应入口；转换阶段没留占位的缺失入口补上或回报，不只替换已有占位就报完成。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-70b9a21dacf8294df672](../../../store/cases/case-70b9a21dacf8294df672/90230e335187687c8f728d0946ad02e38a1bd07ab7be6fc9a4f396afda926aab.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`90230e335187687c8f728d0946ad02e38a1bd07ab7be6fc9a4f396afda926aab`
- [case-f94bc272c32d024b0d35](../../../store/cases/case-f94bc272c32d024b0d35/747e86e2ca64a88cfdfed6c813ac33bd1d78ff45811ef987a85d8d83afb8bc9b.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`747e86e2ca64a88cfdfed6c813ac33bd1d78ff45811ef987a85d8d83afb8bc9b`
