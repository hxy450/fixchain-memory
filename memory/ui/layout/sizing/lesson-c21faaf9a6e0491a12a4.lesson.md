# TextView 只写了 drawablePadding、没有复合图标时它不产生间距：不写成图标与文字的 margin

ID：`lesson-c21faaf9a6e0491a12a4` · 版本：1

[本主题](index.md)

## 何时使用

规格提取与界面实现阶段，为独立 ImageView 图标与文字的并排行确定间距时

## 适用情境

图标是独立的 ImageView，与 TextView 并排或组成链；TextView 带 android:drawablePadding，但没有 drawableStart/End/Top/Bottom 一类复合图标。

## 原因

drawablePadding 只隔开 TextView 的文字与它自己的复合图标；照这个数值给独立图标和文字之间加 margin，会比源端多出一段空白。

## 做法

1. 先看这个 TextView 有没有复合图标（布局与 style 里的 drawableStart/Left/Top/End/Right/Bottom、drawableStartCompat，代码里的 setCompoundDrawables*）；都没有就忽略 drawablePadding，图标与文字的间距只按两者的 margin、padding 和约束写。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-a1c1a979a288884c8809](../../../../store/cases/case-a1c1a979a288884c8809/363fa44c3c72243b0924f53e6bd93552e77e37f68a1215129a559366b5c58fcc.json) · 结论：diagnosis, recommendation:1
  卡片版本：`363fa44c3c72243b0924f53e6bd93552e77e37f68a1215129a559366b5c58fcc`
