# MotionLayout 展开/收起迁成状态动画时按 end 约束重算每个控件位置，不沿用展开态顶距

ID：`lesson-0b91a5d577ae4ac1c7c1` · 版本：2

[本主题](index.md)

## 何时使用

规格提取写 end 状态几何时，以及界面实现阶段把两个 ConstraintSet 的展开/收起写成 ArkUI 状态动画时

## 适用情境

MotionScene 把顶部卡片收起为高 0、top 对父顶，end 的 Constraint 没有再写展开态的 layout_marginTop；跨卡片上沿的图标按钮收起态只约束 top，下方列表约束在卡片底边。

## 原因

收起态若只改高度和缩放，固定写在容器上的展开态顶距残留，列表整体偏低；跨边按钮沿用展开态偏移，收起并放大后顶出内容区被裁。

## 做法

1. 按 end ConstraintSet 重算收起态每个控件的完整位置：end 里用 <Constraint> 重写了布局（元素上带 android:id、layout_marginStart、layout_marginEnd 之外的任一属性，或带 <Layout> 子元素）而没写 layout_marginTop 的，收起态顶距取 0，不沿用展开态 XML 的值；写成 <ConstraintOverride> 的，以及 <Constraint> 元素自身只带 android:id、子元素只有 <PropertySet>、<Transform>、<Motion> 这类而没有 <Layout> 的，没写的顶距沿用基底（约束集写了 deriveConstraintsFrom 时是那个约束集，否则是布局 XML）；margin、offset 与高度、缩放一起按状态切换。
2. 约束在卡片底边的列表和空态跟着卡片新起点上移；规格写出收起态结果几何（卡片顶距、列表与按钮从哪里开始），不写“列表不变”。
3. 顶对齐父容器的图标按钮按源视图框（不是可见圆）定位，再确认缩放后的外框不超出内容区顶边。

## 可选检查

- 收起、展开两态分别截图，对比列表起点与按钮顶边

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-90c63d835d65eb7cfbb7](../../../store/cases/case-90c63d835d65eb7cfbb7/fbb7e3b40e2015752458b35da6042d930d6474698d3e4e0dc819bbe44e9c408a.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`fbb7e3b40e2015752458b35da6042d930d6474698d3e4e0dc819bbe44e9c408a`
