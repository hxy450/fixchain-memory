<!-- lesson-9fcf1731ea7e8c0ed5a8 · 由 lesson-92aee54a305ea0bde363 那组卡重新归并 · 改写库里的 lesson-46a0d7f239efac925d33 -->

# 源固定栏留在 Scroll 外，源端贴顶的短内容让竖向 Scroll 对齐 Top，剩余区空态按原范围居中

## 何时使用

按 Android 的 ScrollView、NestedScrollView 或剩余区列表确定固定栏、滚动内容与空态归属，或调整头部尺寸后，竖向 Scroll 内容可能短于视口时。

## 适用情境

固定标题栏是源滚动区的兄弟、RelativeLayout 中的锚点或按权重分配的剩余区前的视图。源头部也可能属于滚动内容、固定工具栏单独钉顶。目标沿用了整页 Scroll 模板、竖向 Scroll 中未对齐的短 Column，或用滚动内容节点的 height('100%') 模拟剩余区居中的空态。

## 例外与边界

- 由源布局单独声明要居中或贴底的内容按原来的范围与位置实现。已在有确定尺寸的剩余区居中的空态保留该位置。

## 原因

把固定区域混入 Scroll 会让它跟着内容移动。ArkUI Scroll 的内容在短于视口且未设内部对齐时居中，因原头部过高而被掩盖的偏差会在定高后显现。未定高的滚动内容无法给剩余区空态提供正确的百分比参照。

## 做法

1. 从源滚动容器的开闭标签及 layout_below 等锚点识别固定兄弟与滚动子项，只将原滚动范围内的节点放进 Scroll/List。固定栏放外面，剩余区用 layoutWeight(1) 或锚约束占据，去掉把固定栏一起卷入的 Blank 占位。
2. 源端 layout_height=0dp 加 layout_weight=1 的列表区，用定高父 Column 的 layoutWeight(1) 剩余区承载。match_parent 加 gravity=center 的空态，放在该区内用 Stack 或条件分支加 justifyContent(FlexAlign.Center) 居中。
3. 源 ScrollView 或 NestedScrollView 的子内容从顶部开始，且目标竖向 Scroll 的内容可能短于视口时，在 Scroll 本身设 .align(Alignment.Top)。源头部属于滚动区时保留在其内，有 pin 的栏仍单独锚在源对应容器顶部。给源本来铺满宽的内容框保留满宽。
4. 复用相邻页骨架前按本页原布局和规格核对滚动范围，在转换规格写明固定区、距顶位置和随滚区。
5. 顶部内容发生偏差时先校正节点归属，归属正确且短内容下沉时应用第 3 步，不以 padding 补偏移。

## 可选检查

- 已有短内容快照或布局树时，可同时对照固定区位置、内容起点与空态参照框。

来源支持：4 张卡 · 4 次迁移 · 4 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 框架源码 android-36.1，androidx.core:core 1.0.0/1.19.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1、3 步〕ScrollView 布局自身子节点，外部兄弟在它的滚动内容范围之外。未为子项另设 layout_gravity 时，继承的 FrameLayout 布局从父内容区顶部和起始边放置子项。
- 〔适用情境 / 做法第 1、3 步〕NestedScrollView 继承 FrameLayout，onLayout 先调用父实现布局内容，子项没另设竖向 layout_gravity 时从内容区顶部开始。
- 〔做法第 1、2 步〕定高 Column 中不设权重的固定兄弟优先占位，layoutWeight(1) 让唯一有权重的列表区占主轴剩余空间。Column 的 justifyContent 设置主轴方向的子项位置。
- 〔例外与边界 / 做法第 2 步〕Stack 的 alignContent 按容器给出的尺寸对齐子项，未设其它对齐时取 Center。百分比高度依赖最近有固定高度的祖先。
- 〔标题 / 原因 / 做法第 3、5 步〕Scroll 支持父组件内部的 .align()。未设时内部对齐值为 Alignment.Center，Alignment.Top 将内容置于顶部且横向居中。Scroll 只接收一个直接子组件。竖向 Scroll 的内容高超过视口时，该子树随视口滚动。
- 〔做法第 3、5 步〕竖向 Scroll 内的 Column 矮于视口且 Scroll 未设内部对齐时，设备上会出现整列下沉，首个滚动头部与固定顶栏之间出现空隙。
