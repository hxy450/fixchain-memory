<!-- lesson-941b6b4ea1dba04ffeed · 由 lesson-fde79829831c2269e925 那组卡重新归并 · 新建 -->

# 固定槽位的 Compose LazyRow 迁 ArkUI：横向 Scroll 保住溢出滚动，均分留白，隐藏内容的槽位仍在

## 何时使用

把 LazyRow 用作少量固定摘要槽位，目标准备用普通 Row 与条件子项时。

## 适用情境

源 LazyRow 以 SpaceEvenly 排列固定 item，在 item 内用 AnimatedVisibility 或条件内容处理缺值；内容短时铺满视口的可用宽度，内容长时可横滑。目标 Row 定宽、删除空槽，窄屏或大字时末项不可达。

## 例外与边界

- 条件语句在源 LazyRow 的 item 声明外、实际删除整个 item 时，目标也随条件增删槽，不保留空槽。
- 源大量可变项仍用横向 Lazy List 的独立条目与数据驱动；此处的固定槽 Scroll 只用于有限的静态槽组合。

## 原因

普通 Row 只负责排布，拿掉横向视口会丢失到达末项的手势；把槽内显隐移成槽本身有无会改变 SpaceEvenly 用于分配空白的子项数量。

## 做法

1. 源 LazyRow 要求横滑而目标只有 Row 时，改成宽度受父级约束的 Scroll().scrollable(ScrollDirection.Horizontal)，内部 Row 的 minWidth 取可用视口宽并允许随内容变宽；已知父级百分比基准时写 constraintSize({ minWidth: '100%' })，基准不明确时给实测宽。
2. 按源 SpaceEvenly 在内层 Row 写 justifyContent(FlexAlign.SpaceEvenly)，保留源逻辑起止侧的留白；不压缩应保持固有宽度的槽。内联页面和共享实现采用同一结构。
3. 源 item 恒在时各槽容器恒在，显隐只作用于槽内内容；隐藏完成时槽零宽且无最小宽、内距或占位，显隐本身有尺寸动画时只在槽内保留该过渡。用窄视口或大字号滑至最后一槽核对。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Compose foundation-android 1.7.0、1.8.1、1.9.0；animation-android 1.8.3、1.9.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 做法第 1、2 步〕Compose LazyRow 使用横向滚动与 horizontalArrangement，LazyListMeasure 在内容还留有剩余主轴空间时按传入的 Arrangement 分配位置，内容超过视口时走滚动的累计偏移分支。
- 〔例外与边界 / 做法第 3 步〕Compose Lazy DSL 中 item 声明决定进入列表的槽位，AnimatedVisibility 放在 item 内容里只控制该子树，退出过渡结束才从组合移除其内容；item 声明仍在时槽位条目仍在。
- 〔做法第 1 步 / 例外与边界〕ArkUI ScrollAttribute.scrollable(value: ScrollDirection): ScrollAttribute 自 API 7 起指定滚动方向，默认 Vertical；Horizontal 允许横向滚动内容。ListAttribute.listDirection(value: Axis): ListAttribute 自 API 7 起选择方向，Axis.Horizontal 可承载横向 ListItem。
- 〔做法第 1、2 步〕通用 constraintSize(value: ConstraintSizeOptions): T 自 API 7 起设置最小、最大宽高，未定最大宽时 maxWidth 默认为 Infinity；带百分比的最小宽相对父约束。RowAttribute.justifyContent(value: FlexAlign): RowAttribute 自 API 8 起可指定 SpaceEvenly，使首尾和子项之间的剩余留白均分，子项未设 flexShrink 时默认不压缩。
