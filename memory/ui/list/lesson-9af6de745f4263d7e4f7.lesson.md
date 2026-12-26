# clipToPadding=false 的首尾留白写 contentStart/EndOffset，不用 .padding 或 .clip(false)

ID：`lesson-9af6de745f4263d7e4f7` · 版本：3

[本主题](index.md)

## 何时使用

规格提取与界面实现阶段，为列表、瀑布流等滚动容器映射源布局的 clipToPadding、clipChildren、决定首尾留白写在哪个属性上，并把子页面嵌入宿主页内容区时

## 适用情境

源 RecyclerView 设 clipToPadding=false 并带滚动方向内边距（含运行时按系统栏避让值追加的底部内边距），内容要能滚进并显示在留白区；或它约束在搜索框、筛选栏或宿主工具栏之下；目标 List/WaterFlow 上方有同级的输入框、筛选按钮或顶栏，子页面嵌在宿主页的内容区里；映射参考里可能只有 clipToOutline 一行。

## 原因

clipToPadding=false 只让条目画进列表自己的内边距区，列表仍在自身边界内裁切（列表的父布局保持默认 clipChildren=true 时；父布局设了 clipChildren=false 时条目还能画出列表边界；不论哪种，画出列表边界的部分都接不到触摸）；ArkUI 的 .clip(false) 关掉组件边界裁切，滚动内容越过边界画到兄弟控件上，盖住顶栏、搜索框和筛选按钮，点击也落到卡片上。宿主内容区不裁切时，嵌入的子页面同样会越界。另一头，用 List.padding 加 clipContent(ContentClipMode.BOUNDARY) 承接留白时，裁剪模式只决定内容画到哪里：HarmonyOS 6.1.0 模拟器实测，整个落在底部内边距区里的行仍不绘制，停在初始位置时该处是空白。

## 做法

1. 滚动容器保持默认的组件边界裁切，不写 .clip(false)。源容器在滚动方向带内边距时，首尾值写成 .contentStartOffset()/.contentEndOffset()（底部内边距连同系统避让值一起放进 contentEndOffset），不写成 .padding 的滚动方向两边，也不用 .padding 加 clipContent(ContentClipMode.BOUNDARY) 代替。
2. 源布局把滚动区约束在顶栏、搜索框或筛选栏之下时，确认滚动容器或其宿主内容区至少有一层 .clip(true) 裁到该区域；把子页面嵌入宿主内容区时，也给宿主内容区加裁切。
3. 交叉轴方向的内边距仍用 .padding（要让阴影等画进这段内边距时设 clipContent(ContentClipMode.BOUNDARY)）。Grid、WaterFlow、Scroll 自 API 22 起也有 contentStartOffset、contentEndOffset，要兼容更低版本时这几种在内容首尾加等高占位。

## 可选检查

- 准备超过一屏、含高图片或长正文的列表与网格，滚动后点顶栏按钮、搜索框和筛选按钮，确认仍可见且点击不落到卡片上
- 放超过一屏的数据，列表停在初始位置不滚动，对照源端同一位置看底部留白区里下一行是否画出来

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-2f53467be8333f3efb00](../../../store/cases/case-2f53467be8333f3efb00/e4dd9b3d2ef1f93615a5f390cd416223d33b30731a437fb8a5245ea86a687b81.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`e4dd9b3d2ef1f93615a5f390cd416223d33b30731a437fb8a5245ea86a687b81`
- [case-ade64c02b26b41ab3d27](../../../store/cases/case-ade64c02b26b41ab3d27/2019d3490fa88ab927fbbab897581b8d9ce965fe7243f908999e476970c1be67.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`2019d3490fa88ab927fbbab897581b8d9ce965fe7243f908999e476970c1be67`
