# MotionScene 终态的 <Constraint> 带 layout_* 时整组替换布局参数，未重写的 margin 为 0

ID：`lesson-6ce33b66ae504bbde1ad` · 版本：2

[本主题](index.md)

## 何时使用

规格提取阶段把 MotionLayout 两态翻成目标实现契约时；界面实现阶段确定终态各控件尺寸、外边距与缩放时

## 适用情境

源端 MotionScene 的某个 ConstraintSet 用整组接管布局参数的 <Constraint> 重写视图（标签上写了 android:id、layout_marginStart、layout_marginEnd 以外的任一属性，常见是 layout_*，只写 visibility、alpha 这类也算；或带 <Layout> 子标签），布局 XML 里该视图原本带 layout_margin*；目标用状态动画实现两态。

## 例外与边界

- 用 <ConstraintOverride> 改属性时是在原布局参数上叠加，未写的 margin 沿用（它的属性表里没有 layout_constraint*_to*Of 这类约束连接属性，写了不生效）；<Constraint> 标签上除 android:id、layout_marginStart、layout_marginEnd 外没写属性、也没有 <Layout> 子标签时，布局参数同样整组沿用（这时标签上写的 marginStart/End 反被沿用来的值盖掉）。沿用的来源是 deriveConstraintsFrom 所指的 ConstraintSet，没写时是布局 XML；deriveConstraintsFrom 不会把父集合的布局参数并进整组接管的 <Constraint>

## 原因

把终态理解成“布局沿用、只改某个属性”，会让起始态 margin 常驻，或漏掉 margin 归零带来的尺寸变化，终态位置偏移、放大效果丢失。

## 做法

1. 按终态自己的 <Constraint> 重算每个控件的宽高、外边距和位置：整组替换时未重写的 layout_margin* 按 0；0dp 视图换算出两态实际 dp，规格分两态列出尺寸、margin、rotation、scale、alpha，不写“约束与布局相同”。
2. 起始态 margin 写成随状态切换（终态 0），与高度、缩放放进同一个 animateTo；终态内容尺寸与初态不同就由同一状态变量同时驱动 scale（终态/初态），再次触发一起还原。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-0a6af98afe0f39f8b805](../../../store/cases/case-0a6af98afe0f39f8b805/9bb200b8028cf73591d838391600e2c5200b9b40db522527fe665743681ec0f8.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`9bb200b8028cf73591d838391600e2c5200b9b40db522527fe665743681ec0f8`
- [case-38b8841f9a989d6ea1a6](../../../store/cases/case-38b8841f9a989d6ea1a6/6a7da88e96f8463701a8243e1cdfc11bbc704e36db20f573a603c6bb647e407c.json) · 结论：diagnosis, recommendation:1
  卡片版本：`6a7da88e96f8463701a8243e1cdfc11bbc704e36db20f573a603c6bb647e407c`
