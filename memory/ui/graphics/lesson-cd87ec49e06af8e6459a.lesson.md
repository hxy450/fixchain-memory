# 源端 Adapter 中被注释掉的数据绑定视为未启用行为：按 XML 的静态属性实现，不据注释代码或 ViewModel 重建动态效果

ID：`lesson-cd87ec49e06af8e6459a` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，转换 item 布局中的自定义绘制 View（曲线、进度、图表）、且源 Adapter 对它的数据绑定被注释掉时，决定其数据绑定时

## 适用情境

源 Adapter 对自定义 View 的数据绑定整段被注释，只剩 XML 中的静态属性（颜色、点色、尺寸）；ViewModel 仍计算着可能用于绑定的值（如 maxTop/minTop）；决策账本规定注释和死代码不迁移。

## 例外与边界

- 只在 Adapter 里被注释不等于整个 View 没有数据：同一 View 在 ViewHolder 其他方法、Fragment 或 View 自身初始化里仍有未注释的设置的，那部分照常迁移；静态外观按该 View 在没收到数据时 onDraw 实际画出的样子（各字段的初始值）实现，不只看 XML 属性名猜

## 原因

按注释掉的逻辑或 ViewModel 的中间值重建动态效果，会画出源端从未显示的内容（如随温度起伏的彩色折线），颜色和位置也与源端静态外观不符。来源中生成者读到绑定被注释、XML 给出黄色水平线与点色，仍用逐小时温度画了另一颜色的动态折线，报告称“使用真实温度动态计算坐标”。

## 做法

1. Adapter 中被注释的数据绑定按未启用处理，只按 XML 静态属性实现该 View（颜色、点色、固定位置）；需要启用时作为新需求或决策差异登记。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-04bf2dcacf8602ede15e](../../../store/cases/case-04bf2dcacf8602ede15e/736e0e9be1068bbca9cf4b12468b0d3297f1cc304cd3bf59828da252819cdfdc.json) · 结论：diagnosis, recommendation:1
  卡片版本：`736e0e9be1068bbca9cf4b12468b0d3297f1cc304cd3bf59828da252819cdfdc`
