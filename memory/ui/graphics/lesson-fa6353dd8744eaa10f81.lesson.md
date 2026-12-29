# ShapeableImageView 带 android:padding 时，裁剪形状和描边画在扣掉内距的矩形上

ID：`lesson-fa6353dd8744eaa10f81` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，把带内距和描边的圆形或圆角 ShapeableImageView 落成 ArkUI 节点尺寸时

## 适用情境

源 ShapeableImageView 同时设 android:padding 与 strokeWidth 或 shapeAppearance，目标准备在视图边长的节点上设 borderRadius、border。

## 原因

形状与描边路径按扣掉内距的内矩形生成，描边线宽以这条路径为中线、向内外各半（外半落在内距里，超出视图边界的部分被裁掉）；画在视图外沿再加 .padding()，描边圈比源端大出两侧内距。

## 做法

1. 图片的裁剪节点（borderRadius）边长写成视图边长 − 2×padding，留白放外层容器；有描边时（描边宽 s、内距 p），border 挂在与图片居中叠放的节点上，边长写成视图边长 − 2p + 2×min(s/2, p)、宽度写 s/2 + min(s/2, p)（p ≥ s/2 时环宽是 s；p 为 0 时直边和圆形上下左右四处只露出 s/2。p < s/2 时这个写法得到的是等宽环，而源端只在贴着视图边处变窄、圆形斜向仍露得更宽，要一致就画边长视图边长 − 2p + s、宽 s 的环，放进边长等于视图边长并设 .clip(true) 的容器里裁）；不在视图边长的节点上画 border 再加 .padding()。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-0a6af98afe0f39f8b805](../../../store/cases/case-0a6af98afe0f39f8b805/9bb200b8028cf73591d838391600e2c5200b9b40db522527fe665743681ec0f8.json) · 结论：recommendation:3
  卡片版本：`9bb200b8028cf73591d838391600e2c5200b9b40db522527fe665743681ec0f8`
