# clipToPadding=false 时滚动方向内距写 contentStart/EndOffset，不写 padding、clip(false)

ID：`lesson-9af6de745f4263d7e4f7` · 版本：4

[本主题](index.md)

## 何时使用

界面实现阶段，为列表、瀑布流等滚动容器映射源布局的 clipToPadding、clipChildren，并把子页面嵌入宿主页内容区时

## 适用情境

源 RecyclerView 设 clipToPadding=false 并带内边距，内边距用来给首项留白、避让底栏与系统栏，或列表约束在搜索框、筛选栏、宿主工具栏之下；目标 List/WaterFlow 上方有同级的输入框、筛选按钮或顶栏，子页面嵌在宿主页的内容区里；映射参考里可能只有 clipToOutline 一行。

## 原因

clipToPadding=false 只让条目画进列表自己的内边距区，列表仍在自身边界内裁切（列表的父布局保持默认 clipChildren=true 时；父布局设了 clipChildren=false 时条目还能画出列表边界；不论哪种，画出列表边界的部分都接不到触摸）；ArkUI 的 .clip(false) 关掉组件边界裁切，滚动内容越过边界画到兄弟控件上，盖住顶栏、搜索框和筛选按钮，点击也落到卡片上。宿主内容区不裁切时，嵌入的子页面同样会越界。反过来把内距写进 .padding 再靠 clipContent 放开裁剪，只扩大绘制边界，整项落在内距区的条目仍不参与布局绘制。

## 做法

1. 源端滚动方向带内边距（含运行时叠加的系统栏 inset）时，该值写 contentStartOffset/contentEndOffset，不写进 .padding（List 自 API 11；Grid、WaterFlow、Scroll 自 API 22，版本更低时在内容首尾放等高占位项；只设单个方向模板的可滚动 Grid 把占位项序号写进 GridLayoutOptions.irregularIndexes 让它占满整行（横向滚动时整列），设了滚动方向的间距时占位项与内容之间还多一个间距，占位尺寸相应减去；WaterFlow 用分组布局（API 12+）在首尾各加一个 crossCount 为 1 的分组放占位项（分组后忽略 columnsTemplate/rowsTemplate、不能单独设 footer，中间分组用 crossCount 写原列数，各分组 itemsCount 之和须等于子组件数）；Scroll 把内距写在它里面那个内容容器的 padding 上）；滚动容器保持默认的边界裁切，不写 .clip(false)。clipContent 只改子组件画到哪里，不决定哪些子组件参与布局：整项落在 .padding 区里的条目静止时不绘制。交叉轴内边距照写 .padding。
2. 源布局把滚动区约束在顶栏、搜索框或筛选栏之下时，确认滚动容器或其宿主内容区至少有一层 .clip(true) 裁到该区域；把子页面嵌入宿主内容区时，也给宿主内容区加裁切。

## 可选检查

- 准备超过一屏、含高图片或长正文的列表与网格，滚动后点顶栏按钮、搜索框和筛选按钮，确认仍可见且点击不落到卡片上

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-8388be6e3ca5a0329e16](../../../store/cases/case-8388be6e3ca5a0329e16/16a8f692387131278cd545810ddac60e7a86a89869804f88bc25c386195975ba.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`16a8f692387131278cd545810ddac60e7a86a89869804f88bc25c386195975ba`
- [case-ade64c02b26b41ab3d27](../../../store/cases/case-ade64c02b26b41ab3d27/2019d3490fa88ab927fbbab897581b8d9ce965fe7243f908999e476970c1be67.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`2019d3490fa88ab927fbbab897581b8d9ce965fe7243f908999e476970c1be67`
