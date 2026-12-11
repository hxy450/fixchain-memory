# 源高低折线共享绘图区或坐标已含偏移时，用一个视口、同一数值域和一次定位

ID：`lesson-6bb747a0a97faa5b2156` · 版本：2

[本主题](index.md)

## 何时使用

源 Canvas、RecyclerView.ItemDecoration 或无相对顺排规则的 RelativeLayout 同区域绘制多条线、节点和标签。目标把曲线上下堆、原始极值代替源显示域、折线重复加顶部偏移，或 Canvas 导入报错后退成文本。

## 适用情境

用于有实际绘制数据的图层。源有固定视口时保留总高、内容层、点与文字的相对关系，以及源滚动方式。

## 例外与边界

- 源确实分开视口或标签与点有间隔时保留各自范围和相对偏移，已有画面与滚动等效时沿用。
- 获批降级按批准范围落实，没获等价确认的可见画线继续记为缺项。

## 原因

同坐标的子 View 共享一段高度，顺排会重复计高并挤掉底部内容。局部点和图层位置各加一次同一顶部偏移会让线和标签错开。

## 做法

1. 沿生效绘制调用标出高低系列、节点、标签、源视口和滚动偏移。RelativeLayout 内两层实际有相同边距与锚点时，在一个同宽高 Stack 叠放，固定上距只给绘图区一次，外围固定条目高度仍取源布局值。
2. 把源可见数值域到绘图区的换算集中在一个函数。源按极值加减显示余量时，按源单位先算上、下限再计算所有对应点。源分别规定不同轴时保留其规则，从局部原点计算点位，文字的源偏移和滚动各只计一次。
3. CanvasRenderingContext2D 或 RenderingContextSettings 从 @kit.ArkUI 导入失败时，用 API 8 起的全局类型和 Canvas，在画布就绪后绘制源要求的线、节点与标签。
4. 拆成 Polyline 与文字节点时，共用有界绘图区和同一组点。折线层设 position 时，从传入的点扣掉该层位置，文字用同一原点或同样换算，折线层覆盖本地有效范围。

## 可选检查

- 核显示域两端的点与标签屏幕坐标、曲线区占高和底部项目是否还在源视口，滚动时检查各图层共同移动。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-55bbad53c11b2d1b95e6](../../../store/cases/case-55bbad53c11b2d1b95e6/0fc10fb1ff61028dc2a64bc1cea2a5a75c8437eb92967ddc5ada779fa4b263c7.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`0fc10fb1ff61028dc2a64bc1cea2a5a75c8437eb92967ddc5ada779fa4b263c7`
- [case-9d7fa754a567e2ecec7e](../../../store/cases/case-9d7fa754a567e2ecec7e/08068dd456a4c32cc1327c39f339215b49dab4ffc8f5a25dc8024b7112ebbd28.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`08068dd456a4c32cc1327c39f339215b49dab4ffc8f5a25dc8024b7112ebbd28`
