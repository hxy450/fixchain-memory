# 转换滚动区时只把源滚动容器内的子节点放进 Scroll/List，固定头部留在外面；weight 剩余区里与列表叠放的空态放在有确定高度的区域内居中

ID：`lesson-46a0d7f239efac925d33` · 版本：5

[本主题](index.md)

## 何时使用

界面实现阶段，把 Android 页面转成 ArkUI 时确定固定区域与 Scroll/List 的包含范围，或借用相邻页面的页面骨架时；以及规格提取阶段书写滚动容器的转换决策时

## 适用情境

源布局根为纵向 LinearLayout 或 RelativeLayout，顶部用户栏、工具栏或横幅位于 NestedScrollView 之前（RelativeLayout 中滚动容器以 layout_below 排在其下），滚动容器承载地图、主按钮、卡片、宫格等主体；目标用 ArkUI Scroll 实现。 也包括源根为纵向 LinearLayout：固定高度标题栏与 layout_height=0dp、layout_weight=1 的列表容器同级，容器内 RecyclerView 与 match_parent、gravity=center 的空态 TextView 叠放、按数据显隐；同工程相邻页面按其自身源码采用整页单一 Scroll，可能被当作骨架照搬。

## 原因

固定头部进了 Scroll 就会随内容滚动；内容不足一屏时 Scroll 还会把整组内容纵向居中，头部被整体下推。视觉修复若只调 padding 偏移，会掩盖层级错误。来源中执行者写首页前的批量读取恰好截掉了源布局的头部与滚动容器开标签，没有补读就把头部与地图、按钮、统计卡一起放进 Scroll；规格只写了“NestedScrollView → Scroll + Column”，没写哪些区域固定；之后的视觉轮只改顶部偏移，直到用户两次反馈顶部栏太靠下才改层级。另一应用首页的横幅是 NestedScrollView 的兄弟、滚动区 layout_below 横幅，生成者读到该层级后仍用 Blank(200) 与横幅一起放进 Scroll，横幅随内容滚动，直到用户要求“火车订票是固定的”才移出。 Scroll 的内容在纵向无界，空态写 height('100%') 没有可解析的基准，源端空态在剩余区居中的语义随之丢失；第三个应用的规格已给出标题栏与 weight=1 列表区同级，生成者仍把标题、列表和空态一起包进单个 Scroll，生成前它读过的相邻页面正好是整页 Scroll。

## 做法

1. 转换前按源布局确认滚动容器开、闭标签之间包含哪些子节点；在它之前的兄弟（RelativeLayout 中被 layout_below 锚定的视图、与 weight 列表区同级的固定标题栏）放在 Scroll/List 外，滚动区用 layoutWeight(1) 或定位占剩余区域，只包裹原滚动区内容；不用 Blank 占位把固定区一起塞进 Scroll。
2. 源端 layout_height=0dp + layout_weight=1 的列表容器映射为 layoutWeight(1) 区域；与列表叠放的 match_parent、gravity=center 空态放在这个有确定高度的区域内（Stack 叠放，或按数据条件渲染并 justifyContent(Center)），不在 Scroll 内容里依赖 height('100%') 居中。
3. 借用相邻页面的骨架（如整页单一 Scroll）前，先核对本页规格的结构描述与属性表是否也是整页滚动。
4. 规格写滚动容器的转换决策时写明滚动范围：哪些区域固定、距顶多少，哪些随滚动；不只写组件映射。
5. 视觉校验发现顶部区块位置偏差时，先查它是否处在滚动容器内（内容不足一屏时最明显），层级错误就改层级，不用 padding 偏移补偿。

来源支持：4 张卡 · 4 次迁移 · 4 个应用

## 来源（按需复核）

- [case-1afb71d7d28eee931ed4](../../../../store/cases/case-1afb71d7d28eee931ed4/aa9837fc846528c96f08a3e11eacf007f7a4347061cfbbea4648ca8f91f6aa62.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`aa9837fc846528c96f08a3e11eacf007f7a4347061cfbbea4648ca8f91f6aa62`
- [case-25f05bb6ccf6238a63a1](../../../../store/cases/case-25f05bb6ccf6238a63a1/50987a7873f6384682d971b93d6d8b5b72bfb9df63177f678f9870771ad36b26.json) · 结论：diagnosis, recommendation:2
  卡片版本：`50987a7873f6384682d971b93d6d8b5b72bfb9df63177f678f9870771ad36b26`
- [case-6147579e732da7b69f07](../../../../store/cases/case-6147579e732da7b69f07/5c88e1ba7338069ce218e7cc81f8a414889ea98bcd04e0f4b8d5e02e69e2125b.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4
  卡片版本：`5c88e1ba7338069ce218e7cc81f8a414889ea98bcd04e0f4b8d5e02e69e2125b`
- [case-960e1257c15395bfda38](../../../../store/cases/case-960e1257c15395bfda38/c9b2b3c7a570be9ce4c18d278e23cc2f75b17f478111921f5731c600763e974c.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`c9b2b3c7a570be9ce4c18d278e23cc2f75b17f478111921f5731c600763e974c`
