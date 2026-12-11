# 共享 AttributeModifier 已设置菜单时，为同一标题栏属性选一个设置入口

ID：`lesson-143be534afb34376cefe` · 版本：1

[本主题](index.md)

## 何时使用

源 Toolbar 菜单迁到 Navigation 或 NavDestination。共享 attributeModifier 在 applyNormalAttribute 写 menus（缺选项时常写 []），页面又在同一节点写 .menus(builder) 或第二份菜单。title 等受支持的属性遇到同一写法也适用。

## 适用情境

用于组件属性与共享修饰器同时接入的标题栏。按原菜单契约选择原生菜单数组或自绘构建器。

## 例外与边界

- 同节点各设置入口管理不同属性，且每个入口的实际行为等效时沿用。源要求固定栏位、勾选或特殊子菜单时保留该效果。

## 原因

普通属性链与动态修饰器都写同一属性时，刷新可能覆盖另一处的结果。空菜单会让复制、导出等动作入口整组消失。

## 做法

1. 套共享 AttributeModifier 时对照 applyNormalAttribute 中的实际属性写入，连同缺省 options 时仍写的空值一起判定。发现同一节点又设置同名属性时，为这个属性只保留一个提供者。
2. 源菜单允许目标原生栏位及溢出时，把保持顺序、动态可用状态 isEnabled 和动作的 NavigationMenuItem[] 交给已有修饰器选项。NavDestination.menus 自 API 12 支持此数组，由原生栏分配直显和更多项。页面移除重复 menus。
3. 源必须保留构建器菜单或专用勾选等原生数组无法表达的显示时，页面通过实际组件的 menus(CustomBuilder) 管理该属性，共享修饰器在该分支跳过整处 menus 写入或由其真实拥有方补等效入口。CustomBuilder 的实参从组件属性直接接入。

## 可选检查

- 为本次批量套用写脚本列同时出现 attributeModifier 和 menus 的节点，只检查修饰器实际也设置 menus 的命中。对照改后的菜单模型核原有动作都可从栏或更多项到达。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-519dd86dbefca61a9300](../../../store/cases/case-519dd86dbefca61a9300/19e750d4e24ec00ab3b6660a7f995e16bd92e09acd279cf4778c50b0a51fc364.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`19e750d4e24ec00ab3b6660a7f995e16bd92e09acd279cf4778c50b0a51fc364`
