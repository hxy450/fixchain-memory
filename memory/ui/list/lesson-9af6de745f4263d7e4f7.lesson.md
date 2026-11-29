# clipToPadding=false 不译成 .clip(false)：滚动容器保持边界裁切，内容要进内边距区时用 clipContent

ID：`lesson-9af6de745f4263d7e4f7` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，为列表、瀑布流等滚动容器映射源布局的 clipToPadding、clipChildren，并把子页面嵌入宿主页内容区时

## 适用情境

源 RecyclerView 设 clipToPadding=false 并带内边距，约束在搜索框、筛选栏或宿主工具栏之下；目标 List/WaterFlow 上方有同级的输入框、筛选按钮或顶栏，子页面嵌在宿主页的内容区里；映射参考里可能只有 clipToOutline 一行。

## 原因

clipToPadding=false 只让条目画进列表自己的内边距区，列表仍在自身边界内裁切（列表的父布局保持默认 clipChildren=true 时；父布局设了 clipChildren=false 时条目还能画出列表边界；不论哪种，画出列表边界的部分都接不到触摸）；ArkUI 的 .clip(false) 关掉组件边界裁切，滚动内容越过边界画到兄弟控件上，盖住顶栏、搜索框和筛选按钮，点击也落到卡片上。宿主内容区不裁切时，嵌入的子页面同样会越界。

## 做法

1. 滚动容器保持默认的边界裁切，不写 .clip(false)；需要内容滚进内边距区时用内容层裁切区域（clipContent，如 ContentClipMode.BOUNDARY）表达。
2. 源布局把滚动区约束在顶栏、搜索框或筛选栏之下时，确认滚动容器或其宿主内容区至少有一层 .clip(true) 裁到该区域；把子页面嵌入宿主内容区时，也给宿主内容区加裁切。

## 可选检查

- 准备超过一屏、含高图片或长正文的列表与网格，滚动后点顶栏按钮、搜索框和筛选按钮，确认仍可见且点击不落到卡片上

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-ade64c02b26b41ab3d27](../../../store/cases/case-ade64c02b26b41ab3d27/74d3dee37e27f6ce9e9eeaec790b204cfb76595859e5da0092e51b461df1040f.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`74d3dee37e27f6ce9e9eeaec790b204cfb76595859e5da0092e51b461df1040f`
