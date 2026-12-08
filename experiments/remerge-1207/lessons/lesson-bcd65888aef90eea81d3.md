<!-- lesson-bcd65888aef90eea81d3 · 由 lesson-bc5b8558ab086168b462 那组卡重新归并 · 新建 -->

# 源 XML 的逐实例边距随 Builder 入参保留，有明确起点的顺序组按原轴排列

## 何时使用

源 XML 同类控件有不同的逐实例间距，或源顺序组明确从顶部摆放、只在某侧留白，而目标共用同一 Builder 修饰链、改成底部对齐或把留白对称摊开。

## 适用情境

输入区与结果区可由一个内容定高的垂直组承载。工具栏两个相邻图标可能只有前一个带右外距。表单的重复标题、按钮和下方装饰可以各自有不同外距。

## 例外与边界

- 源端如果是锚住另一控件或父边的约束，按实际锚点保留相对几何。仅当 Row 的所有相邻子项都需要等距且使用受支持的固定间距布局时，才把单侧间距归并成 Row.space。

## 原因

Android 把 margin 记录在每个实例的布局参数里，父级内距和排列方向独立生效。目标 Builder 固定修饰符或在父容器重新分配自由空间，会丢掉逐实例位置与边缘留白。

## 做法

1. 识别源 XML 已明确逐实例 margin 或从起始侧布局，而目标复用无间距参数的 Builder、统一改成对称 margin 或把一组内容压到尾部。按实例记录源端有值的边，未直接声明的边沿用样式或布局参数的有效默认值。
2. 复用静态标题、按钮或装饰时，把每个实例不同的 margin 作为 @Builder 的入参，传原值并将 .margin 设在原层级等效的节点。不同实例有各自上外距时分别传入，装饰上下外距给各自原边。
3. 源垂直组按内容定高、子项由上至下时用 Column 沿源顺序放置，保留实际顶部及其他 padding，用 .justifyContent(FlexAlign.Start)。页面另需分配剩余高度时由外层槽位承担，槽内内容仍从顶部起排。
4. 源固定宽图标组只在前一项有右外距时，把该右外距留在前项，父容器左右 padding 各按源值。只有两个相邻项且唯一间距恰为此前一项外距时可用 Row({ space: 间距 })，维持末项贴父内边缘。

## 可选检查

- 自己写脚本按控件或 Builder 调用点对比 XML 展开后的边距，只看报出的差值。对顺序组另用布局 bounds 对照顶部偏移和最后一个图标到父内容边的距离。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 原因 / 做法第 1、2、4 步〕Android ViewGroup.MarginLayoutParams 为每个 View 保存四边 margin，并分别处理 layout_margin、layout_marginHorizontal、layout_marginVertical 与单侧属性；LinearLayout 布局会按方向纳入子项边距和父 padding。
- 〔做法第 2 步〕@Builder 可以按值接收调用点的普通参数，同一构建函数可由不同调用传入不同常量；按值传入的状态变量变化不触发 Builder 内 UI 刷新。
- 〔做法第 2、3、4 步〕CommonMethod.margin(value: Margin | Length | LocalizedMargin): T 与 padding(value: Padding | Length | LocalizedPadding): T 自 API 7 起提供；margin 参与外部占位，padding 占内部内容区域，两者都支持分别给四边传值。
- 〔做法第 3 步〕Column 未设高度时竖向随子组件自适应；ColumnAttribute.justifyContent(value: FlexAlign): ColumnAttribute 从 API 8 起设置竖向排列，FlexAlign.Start 把有剩余空间的组排在主轴开始处。CommonMethod.layoutWeight(value: number | string): T 从 API 7 起按权重分配父主轴空间。
- 〔例外与边界 / 做法第 4 步〕Row 的 space?: string | number 自 API 7 起设置相邻项之间的间隔，不为首末项追加外距；API 9 起，FlexAlign.SpaceBetween、SpaceAround 或 SpaceEvenly 下此值不生效。API 18 起的 RowOptionsV2 还接收资源间距。
