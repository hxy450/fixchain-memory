<!-- lesson-70c5d4a6fc60dd56732e · 由 lesson-2e636699fa65aefd63f0 那组卡重新归并 · 新建 -->

# 源列表换入同 ID 新对象或重建重复行时，按渲染机制配对键和数据更新，点击按唯一身份找当前行

## 何时使用

把 copy、局部重绑、整表重载或重算后逐行建 View 迁成 ArkUI 列表，或者给复用的条目接显示参数与点击时。

## 适用情境

源端用 Compose 的新对象更新、RecyclerView 的显式重绑、清空容器后逐项添加，或按配置重建动作菜单。目标的 ForEach、LazyForEach 或 Repeat 仍按 id、下标或部分内容复用，子组件或事件用了旧行、同内容行被吞，或重载后仍显示上一批数据。

## 例外与边界

- 只替换列表容器、元素实例与条目所读数据都没变时，保留原键。
- Repeat 继续复用节点时传完整 RepeatItem 并在接收方读 item；需要像源端清屏那样保证重建的短列表用 ForEach。

## 原因

数组变更、条目身份和字段观测是不同的信号。更新了数组并不等于重新执行条目生成函数，旧节点还可能保有旧的构造参数、位置和闭包捕获值。

## 做法

1. 对照源端是换同 ID 实例、整批重建、插删重排还是修改同一行，顺着目标的数组写入、键、条目参数和回调找到旧值。键已跟随需要重建的输入，或现有稳定实例的 @Trace 已直达视图时，沿用对应写法。
2. ForEach 保留替换语义时，以唯一身份加所有会影响该行的可变显示字段生成键，或用每个实例稳定且互异的序号区分换入的新对象（例如每对象一次的 WeakMap 编号）；重新求值的语言选项同样把显示标签纳入键。LazyForEach 采用该键策略时保留同一数据源，按点更新或整批变更发送对应通知。
3. 源端清空再逐项建行时，ForEach 每次成功重算用新代次加该批内的唯一位置身份作为键；嵌套结果在各自的循环里区分组与行，即使内容相同也各有自己的键。源菜单随配置更换子集时，让键带稳定的命令身份；同一命令的显示会变时同时接好显示更新。
4. 以稳定键保留节点时，行或页持有稳定的 @ObservedV2 实例，由显示直接读 @Trace 字段并原位更新；要保留 Kotlin copy 的普通 DTO 用同类新实例和新数组，并配合第 2 步。Repeat 保留替换与复用时让子组件或 @Builder 接完整 RepeatItem 并在内部取数据；若同时使用实例键，键也随换入的实例变。
5. 需要确定重建的短列表用 ForEach；已有 Repeat 全量列表在换键后仍出现旧行或顺序偏差时，可保留实例键切到 ForEach。规格同时写明更新方式、行键与显示参数的契约，方便后续接线按同一约定写入。
6. 源端点击按 position 取当前表时，闭包捕获稳定业务键，触发时在当前表 findIndex 或按键查对象，查无该行就结束；只用不可变业务字段的分支直接传这些字段。把当前表定位也写进规格，包含内置项等无常规 ID 时使用的唯一身份。
7. 自己写脚本批量关联数组赋值、下标换入、splice、键生成和条目闭包，查看报出的同键换实例、重复键或缓存旧对象与生成时 index 的位置。

来源支持：10 张卡 · 9 次迁移 · 9 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 框架源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1、2、3、6 步〕全局 ForEach(arr: Array<any>, itemGenerator: (item: any, index: number) => void, keyGenerator?: (item: any, index: number) => string): ForEachAttribute 自 API 7 起可用；后续渲染时同键复用已有子组件，新键才调用生成函数，同一次循环重复键会触发警告且可能渲染异常。
- 〔做法第 2 步〕全局 LazyForEach(dataSource: IDataSource, itemGenerator: (item: any, index: number) => void, keyGenerator?: (item: any, index: number) => string): LazyForEachAttribute 自 API 7 起可用；在同一数据源上调用监听器的 onDataReloaded(): void（API 7 起）时复用同键组件，按项变更的 onDataChange(index: number): void 从 API 8 起可用。
- 〔适用情境 / 做法第 3 步〕ViewGroup.removeAllViews() 调用 removeAllViewsInLayout 移除当前子 View，再请求布局并使绘制失效；清空后逐个 addView 的结果行彼此独立，即使其展示内容相同。
- 〔例外与边界 / 做法第 4 步〕API 12 起，@ObservedV2 类的 @Trace 属性变更会刷新绑定该属性的 UI；未装饰的字段没有这类 UI 观察能力，普通 DTO 的字段原位写入也没有这一观察能力。
- 〔原因 / 做法第 4、5 步〕Repeat API 12 起支持 key(keyGenerator: (item: T, index: number) => string): RepeatAttribute<T>；全量模式同键复用子节点而更新索引，旧键失效后也可能更新缓存节点；懒加载模式按索引位置比较 item 的变化，单独改变 key 无法触发该节点的数据刷新。
- 〔做法第 4 步〕Repeat 将完整 RepeatItem<T> 传进自定义组件或 @Builder 时可从接收方跟踪 item、index；单将 ri.item 或 ri.index 按值传进 @Builder，其后续变化不会刷新该构建函数内的 UI。
- 〔适用情境 / 做法第 2 步〕以同一逻辑身份替换 ForEach 项对象时，即使外层已呈现新数据，读自原对象的行文案、计数或标题仍可停在旧值。
- 〔做法第 2 步〕语言切换时，ForEach 数组重建而选项键仍只含固定值的分段控件，在设备上可继续显示上一语言的标签。
- 〔做法第 3 步〕同一结果区的嵌套 ForEach 若外层键遗漏影响内层显示的内容，即使计算提供了新的普通对象，渲染仍可能沿用旧的分组内容。
- 〔做法第 4 步〕普通页模型用同逻辑键替换对象时，拆开 RepeatItem 后按值传给渲染层的分页内容在设备上可持续为空；页组件观察同一可观察实例的字段时异步结果可显示。
- 〔做法第 5 步〕全量 Repeat 的数据整换且键已含实例编号时，真机仍观察到队列实时更新出现顺序偏差和旧按钮；其他列表以实例分量区分新对象时观察到下载态转换。
- 〔做法第 6 步〕AdapterView 的点击监听器参数 position 是当前 adapter 的行位置；getItemAtPosition(position) 读取当前 adapter 的对应项，adapter 为空或 position 小于零时返回 null。
- 〔做法第 6 步〕ForEach 同键行在从子页返回后出现数组全量重建时，点击闭包捕获的旧实例在当前数组上的 indexOf 返回 -1；以该位置直接取行并读其属性会出现 TypeError。
