# 源端 RecyclerView 用无参 CarouselLayoutManager 时按多浏览轮播实现，不写固定宽横滑

ID：`lesson-6f41bce2c2add9ead102` · 版本：2

[本主题](index.md)

## 何时使用

规格提取、派工与界面实现阶段，为源端挂 Material CarouselLayoutManager 的横向 RecyclerView 决定各卡宽度和滚动布局时

## 适用情境

源端 RecyclerView 使用无参 CarouselLayoutManager()，item 根是 MaskableFrameLayout 并声明固定宽高；目标准备用 ArkUI 横向 Scroll/List 按该固定宽排卡，容器放不下下一张整卡。

## 例外与边界

- 源端给 CarouselLayoutManager 传了其他 CarouselStrategy 或改了对齐方式时，按所传策略与对齐实现

## 原因

无参构造是起始对齐的多浏览策略，卡宽由布局器按容器宽与滚动位置决定，item 声明宽只是大卡目标值；按固定宽横滑会让下一张卡在容器边缘被直接切断。

## 做法

1. 规格写成起始对齐的多浏览轮播：可见区按容器宽排大卡、中卡、小卡正好填满，item 声明宽只作大卡目标宽，卡宽随滚动位置在三档间连续变化，窄卡按 item 根上声明的圆角裁切（MaskableFrameLayout 没设 shapeAppearance 时裁切边是直角）、显示内容中段；不写成固定宽卡片居中、两侧露出。
2. 实现时按容器宽与滚动偏移计算每张卡的当前宽度（尺寸计算做成纯函数便于单测），卡内图片与文字按大卡宽布局、居中裁切；两张、三张与滑到末尾分别成排布。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-26a33a2e7aaca5d2cbd6](../../../../store/cases/case-26a33a2e7aaca5d2cbd6/9a31d6e67f201c79d2c1a79ad92b915acf3a89cad5ca0a6a2a92d5e52e9f80f0.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`9a31d6e67f201c79d2c1a79ad92b915acf3a89cad5ca0a6a2a92d5e52e9f80f0`
