# 源端下拉刷新只经子滚动节点的嵌套滚动起手时，ArkUI Refresh 按真实内容矩形限制起手区域：内容外空白与留白处下拉不刷新

ID：`lesson-c7dbb283627f40cd065a` · 版本：2

[本主题](index.md)

## 何时使用

规格提取与界面实现阶段，把 Accompanist SwipeRefresh 等依赖嵌套滚动的下拉刷新映射为 ArkUI Refresh，确定下拉可从哪里起手时

## 适用情境

源端刷新容器包着随内容收高的 LazyColumn 或 Column.verticalScroll，滚动节点外还有内容下方空白、外层 padding 留白或标题；目标 Refresh 包住宽高铺满的 List/Scroll（layoutWeight(1)、height('100%')），且刷新会用远端或模拟数据覆盖本地状态。

## 例外与边界

- 源端滚动节点本就铺满刷新区域、没有滚动节点外的空白与留白，或当前任务明确要求整页可下拉时，保持 Refresh 默认的整帧起手

## 原因

Accompanist SwipeRefresh 只从子滚动节点的 nested-scroll 收到下拉，滚动节点之外的位置不触发；ArkUI Refresh 组件内部已绑定下拉手势，整帧任一处下拉都会刷新。映射只写组件对应时，内容不满屏的页面会在空白、留白处误触发刷新并覆盖本地数据。

## 做法

1. 规格提取时为每个下拉刷新页写出起手区域：源端滚动节点是谁、是否随内容收高、padding 与标题是否在滚动节点之外，附源码依据（如 LazyColumn 无 fill/weight 修饰、padding 写在 verticalScroll 之前）。
2. 实现时让共享刷新组件暴露起手判定回调，由页面按真实内容矩形判断（getRectangleById 取各行或内容容器的窗口矩形，按需扣除源端 padding）；在 Refresh 的 onTouchIntercept 中于 TouchType.Down 判定，区域外返回 HitTestMode.BLOCK_DESCENDANTS（API 20 起才有；这次按下时 Refresh 自身和其中全部子组件都不参与命中，既不能下拉，也不能从这一点滚动或点中子组件，祖先组件不受影响；API 20 之前就有的其余成员没有一个能同时挡住 Refresh 自身和子组件，工程 compatibleSdkVersion 低于 20 时要另定做法），区域内返回 HitTestMode.Default。
3. 不用 HitTestMode.None 代替：它不排除子节点，子 Scroll 仍会把下拉交给父 Refresh；也不靠估算行数或去掉铺满布局来缩小起手区域。

## 可选检查

- 内容不满屏时分别从最后一行下方空白、外层留白和内容内下拉，确认只有内容内下拉触发刷新

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-ed4b443268c3668be5dd](../../../../store/cases/case-ed4b443268c3668be5dd/414631b3f68db47b5fc234a8075f906d65bb0d837b15ae4db297754be2bdab9e.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`414631b3f68db47b5fc234a8075f906d65bb0d837b15ae4db297754be2bdab9e`
