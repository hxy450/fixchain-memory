<!-- lesson-ac6fd431e4842ee1d9f0 · 由 lesson-caa043fb95ff63e321e2 那组卡重新归并 · 新建 -->

# Lazy 条目写了 animateItem 时，分别迁移增删淡入淡出、稳定键和相邻项位移

## 何时使用

规格提取、列表或网格实现阶段，将带 Modifier.animateItem() 的条目落成 ArkUI List、ListItem 时。

## 适用情境

源端条目调用 animateItem，数据刷新、单项删除或页头退出时其余条目移位。目标只改数组或布尔值，没有条目转场，也可能按固定列数先把数据切成 Row，导致条目的身份随分行改变。

## 例外与边界

- 源显式把某个动画 spec 置为 null 时，关闭对应淡入、淡出或位置动画。
- 虚拟化容器重新创建的节点、未挂载项及仅换序时的动效按实际渲染路径确认。

## 原因

源端动画分别依赖新项、移除项和有稳定身份的存活项。单纯更新数据没有声明出入场过渡，按行切组又会让跨行条目失去原节点。

## 做法

1. 源 Lazy 列表或网格的条目用 Modifier.animateItem()，目标仅同步改状态时，在规格记录淡入、淡出、重排三路和源端显式关闭的分支，并按数据项的稳定标识渲染 ListItem。
2. 源布局只有等宽单列或多列时，保持同一列表的扁平条目，用竖向 List.lanes(列数) 承载，已有整行头部按需放入独占一行的 ListItemGroup。
3. 对已渲染的 ForEach 条目，在 ListItem 配 transition(TransitionEffect.OPACITY) 表达双向淡变，只启用一侧时用 TransitionEffect.asymmetric 配 OPACITY 和 IDENTITY。添加、移除以及需动画的邻项位置状态更新通过 this.getUIContext().animateTo 的同步闭包提交，按源规格选择两路动画的参数。仅重排的存活项保留稳定键并走位置动画。
4. 删除由持久化回推决定时，先完成持久化，再用 animateTo 提交回推的可见数据或显隐状态。写入失败沿用源端的失败分支。

## 可选检查

- 用既有测试或设备观察可见项增删和换序，分别核对出入场、相邻项位置及写入完成前后的可见状态。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 foundation-android 1.7.0、1.8.1、1.13.1（Google Maven 源码包）。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 原因 / 例外与边界 / 做法第 1、3 步〕Compose LazyItemScope、LazyGridItemScope、LazyStaggeredGridItemScope 的 animateItem 分别接收 fadeInSpec、placementSpec、fadeOutSpec，未另设时三者为 spring，传 null 关闭对应动画。稳定的项标识使重排后的节点可以和旧位置匹配。
- 〔原因 / 做法第 1、3 步〕ForEach 用键标识条目，数据顺序变了但键相同的条目可沿用对应组件。键随位置改动时数据项不能继续用原键匹配。
- 〔做法第 2 步〕全局 ListAttribute.lanes(value: number | LengthConstrain, gutter?: Dimension): ListAttribute 从 API 9 支持控制竖向列表列数或横向列表行数，gutter 从 API 10 支持。API 22 重载额外接受 ItemFillPolicy。竖向多列 List 中，ListItemGroup 独占一行。
- 〔例外与边界 / 做法第 3 步〕全局通用属性 transition(value: TransitionOptions | TransitionEffect): T 自 API 7 支持组件插入和删除过渡，ForEach 新增或删除可触发。自 API 10 可用 TransitionEffect.OPACITY 表示淡入淡出，TransitionEffect.IDENTITY 表示空效果，TransitionEffect.asymmetric(appear: TransitionEffect, disappear: TransitionEffect): TransitionEffect 可分别配置出入场。
- 〔例外与边界 / 做法第 3、4 步〕通过自定义组件 getUIContext() 取得的 UIContext.animateTo(value: AnimateParam, event: () => void): void 自 API 10 支持，动画作用于同步闭包内可观察状态引起的界面变化，适用位置等可动画布局属性。状态管理 V2 的文档示例中，闭包前刚写入的额外状态值可能未进入本次动画的起始帧。
