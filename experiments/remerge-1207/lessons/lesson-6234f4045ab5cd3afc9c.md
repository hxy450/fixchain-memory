<!-- lesson-6234f4045ab5cd3afc9c · 由 lesson-92aee54a305ea0bde363 那组卡重新归并 · 新建 -->

# ConstraintLayout 起始 packed 链中内容宽子项要贴住下一个，余宽留给链外末端入口之前

## 何时使用

迁移横向标题和相邻操作的 ConstraintLayout packed 链，发现目标 Row 给按内容定宽的标题写 layoutWeight(1)，把本应紧随的项推到末端时。

## 适用情境

源链头设 layout_constraintHorizontal_chainStyle=packed、layout_constraintHorizontal_bias=0，标题用 0dp 加 layout_constraintWidth_default=wrap 或受约束的 wrap_content，可见按钮紧邻标题，另一个入口单独锚到容器尾端。

## 例外与边界

- 源为 spread 或 spread_inside、bias 不为 0、或子项按权重分配宽度时，照源端链的分布、偏置或权重布局。
- 紧邻项按源状态隐藏且链外末端入口仍贴边时，按该状态省略紧邻项及其专用边距，标题仍按原可见/截断规则占槽。

## 原因

起始 packed 链把成员和声明的 margin 紧排在起始端，目标给标题正 layoutWeight 会把链外空白分给标题，紧邻按钮被挪到尾端。

## 做法

1. 源端是起始 packed 链且另有独立尾端约束时，用定宽 Row 依次放按内容定宽的标题、紧邻入口、Blank() 和末端入口。链内两项之间保留源 margin。
2. 让长标题在确定宽度的 Row 中以 flexShrink(1) 收缩，约束标题最大可用宽为 Row 内容宽扣掉可见操作占位和源边距，保留源的折行或截断。标题和间隔避免正 layoutWeight，以免抢走空白或禁用收缩。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 ConstraintLayout 1.1.0 与 2.2.2，constraintlayout-core 1.1.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 例外与边界 / 原因 / 做法第 1 步〕ConstraintLayout 的 packed 样式压紧链成员并保留声明的边距，组在锚定跨度中的水平位置由横向 bias 决定，bias=0 将组置于起始端。
- 〔适用情境 / 做法第 1、2 步〕ConstraintLayout 支持用 layout_constraintWidth_default=wrap 表达受约束的内容宽，2.2.2 源码将该附加属性为 wrap 的宽度写法引导到 wrap_content 和 layout_constrainedWidth=true。
- 〔做法第 1 步〕Row 的主轴尺寸已确定、Blank 没设主轴尺寸或最小值时，Blank 在主轴上自动填充空余部分。
- 〔做法第 2 步〕Row 有明确主轴尺寸且没有启用正 layoutWeight 时，flexShrink(1) 让该子项参与不足空间的缩减，constraintSize 可限制它的最大尺寸。若存在有效正 layoutWeight，该容器跳过 flexShrink 与 flexGrow 分配。
