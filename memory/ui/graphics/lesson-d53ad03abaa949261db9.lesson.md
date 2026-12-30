# Material 圆形进度指示器被布局拉大时线宽随尺寸放大：strokeWidth 按比例换算，不照抄 trackThickness

ID：`lesson-d53ad03abaa949261db9` · 版本：2

[本主题](index.md)

## 何时使用

界面实现与规格提取阶段，把 Material CircularProgressIndicator 换成 ArkUI 环形 Progress、确定直径与线宽时

## 适用情境

源布局的 CircularProgressIndicator 在 ConstraintLayout 里用 0dp 约束（可加比例）或 match_parent（ConstraintLayout 自身该方向不是 wrap_content 时）、或在 RelativeLayout 里用两侧对齐规则撑到远大于默认 indicatorSize（40dp），布局里常只写很小的 trackThickness、没写 indicatorSize；目标用 Progress 的 ProgressType.Ring。

## 例外与边界

- 控件该方向没有被 RelativeLayout 两侧对齐规则定长，且是 wrap_content，或在 FrameLayout、LinearLayout、RelativeLayout 里写 match_parent、固定 dp、layout_weight，或在 ConstraintLayout 里写固定 dp 时，实际边长仍是 indicatorSize + 2×indicatorInset（另加 padding），比例为 1，各尺寸按原值使用，不按布局里写的边长放大

## 原因

Material 圆形指示器以 indicatorSize + 2×indicatorInset 为基准尺寸绘制，再把画布缩放到实际边长，线宽和内缩一起放大（material 1.12.0 的 CircularDrawingDelegate.adjustCanvas）；把 trackThickness 原值写成 strokeWidth，大环只剩一圈细线。

## 做法

1. 从布局和生效样式取 trackThickness、indicatorSize、indicatorInset（布局没写就取样式；MaterialComponents 与 Material3 的默认圆形样式 indicatorSize 40dp、indicatorInset 4dp，material 1.12.0、1.14.0 的 res/values），按 k = 实际边长 / (indicatorSize + 2×indicatorInset) 换算：strokeWidth = trackThickness × k，环外径 = indicatorSize × k，四周各留 indicatorInset × k 空白。
2. 边长由 ConstraintLayout 的约束（0dp、含链内权重，或 match_parent）或 RelativeLayout 两侧对齐规则决定时用目标实际布局出的边长代入同一式子（LinearLayout 的 layout_weight 不放大圆环），不按某台设备的截图值写死线宽。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-ef286a7edb5ed7a58557](../../../store/cases/case-ef286a7edb5ed7a58557/8df37efa9b09f6ccc83a5550885e6f24149d15ba41a714d3a67fc709f16a9586.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`8df37efa9b09f6ccc83a5550885e6f24149d15ba41a714d3a67fc709f16a9586`
