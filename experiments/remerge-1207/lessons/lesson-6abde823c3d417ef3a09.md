<!-- lesson-6abde823c3d417ef3a09 · 由 lesson-ac7a2e17b8d88c3cee7b 那组卡重新归并 · 新建 -->

# 源 LinearLayout 子项按起始边或顶部摆放时，转成 Column 或 Row 要显式写同样的交叉轴对齐

## 何时使用

把 Android 的纵向 LinearLayout 转为 Column，或把不依赖基线的横向 LinearLayout 转为 Row 时。

## 适用情境

有剩余横向空间的纵排容器里，分组标题等子项沿起始边；目标 Column 留空 alignItems 或只调整文字内部对齐，子项本身仍居中。对应的横排情形是可用高度大于子项高度，而源子项贴顶。

## 例外与边界

- 源父级或子项明确居中时保留居中；目标已按源落位或子项撑满交叉轴时无需新增修饰。
- 横排子项参与源基线对齐时保留基线关系，本条贴顶写法只用于关闭基线对齐或基线不参与的子项。

## 原因

Android LinearLayout 用 gravity 和子项的 layout_gravity 决定放置位置，ArkUI Column、Row 未指定对齐时沿交叉轴居中；文本对齐只作用于字在文本盒内的位置。

## 做法

1. 源纵向 LinearLayout 的子项沿有效 START，而目标 Column 省略 alignItems 把窄子项居中时，给 Column 写 alignItems(HorizontalAlign.Start)；源父级是有效 END 时取 End，源父级居中取 Center。留原来的布局方向和子项边距。
2. 源父级与个别子项的重力不同且子项在目标作为 Column 或 Row 的直接子项时，给该子项写 alignSelf 对应的 ItemAlign，保留其他项的父级对齐。
3. 源横向 LinearLayout 的子项高小于容器且按 TOP 放置，确认没有基线位移时用 Row.alignItems(VerticalAlign.Top)；源有效的中心或底边分别取 Center 或 Bottom。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1（LinearLayout）。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 原因 / 做法第 1、2 步〕Android 纵向 LinearLayout 未另设 gravity 时父级初值为 START|TOP，未设 layout_gravity 的子项继承父级的水平重力，纵向布局按实际布局方向换算 START 和 END，并计入子项原有外边距。
- 〔适用情境 / 做法第 1 步〕ArkUI Column 未设 alignItems 且子项未另设对齐时按水平方向 Center 摆放，HorizontalAlign.Start 和 End 分别按语言方向的起始边和末端摆放。
- 〔做法第 2 步〕直接子项的 alignSelf 覆盖 Column 或 Row 的交叉轴 alignItems，未设置时 ItemAlign.Auto 继承父容器。
- 〔例外与边界 / 做法第 3 步〕Android 横向 LinearLayout 按子项自身或父级的垂直重力排布，未另设时父级重力含 TOP；顶部或底部对齐组中，基线对齐启用且子项报告有效基线时，布局还会按本组基线补偏移。
- 〔做法第 3 步〕ArkUI Row 未设 alignItems 且子项未另设对齐时，交叉轴默认为 VerticalAlign.Center，Top、Center 和 Bottom 分别指顶部、居中和底部。
