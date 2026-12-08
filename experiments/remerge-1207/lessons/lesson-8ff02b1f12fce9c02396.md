<!-- lesson-8ff02b1f12fce9c02396 · 由 lesson-7723af3766fb843a2577 那组卡重新归并 · 新建 -->

# 源端点索引滚到分组、拖列表回写选中时，用一张列表承载全部分组，隔离程序滚动的中间回调

## 何时使用

在 ArkUI Stage 应用页实现或修复索引栏、导航条与同一滚动内容区的双向联动，源端按分组定位并按可见项回写选中态时。

## 适用情境

源端 LazyColumn/LazyRow 用 LazyListState 按项定位并观察可见项，或 RecyclerView 用适配器位置定位并在 OnScrollListener 按可见位置回写。目标把连续内容做成按选中项换内容、只遍历分组却漏接控制器和回调，或让程序动画中的可见项直接改写选中态。

## 例外与边界

- 源端点击确实更换内容集（如按选中分类重新绑定数据），且滚动位置从不反向驱动选中态时，沿用单组或换源结构。
- 源端用可见比例或组内某一行决定选中时，保留其判定所需的观测量。本条按列表可见索引回写的做法适用于该索引足以决定分组的情形。
- 源端定位另带偏移或指定其他对齐边时，保留该定位条件，再接入同一套分组映射和选中回写。

## 原因

连续列表的可滚动项和两路选中事件得共用同一套分组坐标。按选中项裁掉其他组就丢了滚动目标，只恢复连续渲染也不会建立两路联动。程序滚动经过其他组时同样会改变可见索引，直接回写就会抢占点击选中态。

## 做法

1. 读到源端内容子组件、点击处理、可见项回写和滚动保护，回执截断时按函数补读。源端点击滚到分组且拖动回写选中时，目标若按选中项只渲染一组、缺少联动或被中间回调抢占选中，就补对应的锚点、联动或保护，源端点击换内容且无滚动回写时沿用换源。
2. 按源顺序在同一个 List({ scroller }) 中用 ListItem 承载每组整块内容，组头和多行分开建时用 ListItemGroup，每个列表独享 Scroller。横向内容设 .listDirection(Axis.Horizontal)，纵向用 Axis.Vertical。
3. 用分组标识与实际 List 子项索引建立双向映射，普通前置项占一个索引，ListItemGroup 整组也占一个索引。分组增删或重排时更新映射，待列表数据刷新完成再定位。
4. 点击时立即选中该组，向它映射的列表索引调用 scrollToIndex(index, smooth, align)，平滑定位传 true，直接跳转传 false。源端无额外偏移且要求对齐视口起始边时用 ScrollAlign.START（List 省略 align 也取 START），只要求目标完整可见时用 ScrollAlign.AUTO。
5. 在 List.onScrollIndex 中按源端的可见组规则回写选中，按首个可见组时用 start。拿到有效的组再更新高亮，回写入口只更新选中态，点击入口负责发起定位。
6. 源端保护点击滚动，或目标动画的中间索引会覆盖点击选中时，在调用前记下目标组并开始计时，连点以最新点击替换目标并重新计时。等待期间跳过非目标组的回写，命中目标即解锁，超时只解除对应那次点击的等待。
7. 规格写清全部分组同列还是按选中项换内容，交付前按实际代码核对全组遍历、点按定位、拖动回写和动画保护，并列出缺失行为。批量迁移时自己写脚本筛出缺少控制器、定位调用或索引回调的页面，只读报出的落点确认。

## 可选检查

- 跨组点击、手拖及动画中快速点两个不同的组，确认列表响应点按，手拖能回写，动画途中高亮保持最新点击项。再点一个无法成为首可见项或已经在目标位置的组，确认没有命中回调时也会解除等待。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Google Maven 源码包 androidx.compose.foundation:foundation 1.0.0、foundation-android 1.13.1，androidx.recyclerview:recyclerview 1.0.0、1.4.0；平台源码与资源不涉及。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔何时使用 / 适用情境 / 做法第 1、5 步〕Compose 的 LazyColumn 和 LazyRow 都使用 LazyListState 控制和观察同一个惰性列表，layoutInfo.visibleItemsInfo 随布局提供当前可见条目及其列表索引。
- 〔适用情境 / 做法第 1、4 步〕Compose 的 LazyListState.animateScrollToItem(index, scrollOffset) 平滑定位，scrollToItem(index, scrollOffset) 直接定位。未传 scrollOffset 时请求将指定项的起始边对齐到视口起始边，非零 scrollOffset 则沿主轴在该位置上加偏移。
- 〔何时使用 / 适用情境 / 做法第 1、5、6 步〕装有 LinearLayoutManager 且未禁止布局的 RecyclerView 中，smoothScrollToPosition(position) 以适配器位置为目标，动画实际消费位移的帧会分派 OnScrollListener.onScrolled。findFirstVisibleItemPosition() 返回布局所见的首个可见适配器位置，没有可见项时返回 NO_POSITION。
- 〔适用情境 / 做法第 2、7 步〕ArkUI 的 Scroller 和 List 是全局声明，应用页自 API 7 可用 List(options?: ListOptions): ListAttribute 的 scroller?: Scroller 绑定滚动控制器（ListOptions 在 API 18 命名）。不传 scroller 时没有绑定控制器，同一个 Scroller 实例仅能绑定一个滚动组件，绑定在组件创建阶段完成。
- 〔做法第 2、3 步 / 例外与边界〕List 可用 ListItem 或 ListItemGroup 作为直接子项。ListItem(value?: ListItemOptions): ListItemAttribute 的对象签名从 API 10 支持，旧版字符串签名从 API 7 支持并在 API 10 废弃。ListItemGroup(options?: ListItemGroupOptions): ListItemGroupAttribute 自 API 9 支持 header?: CustomBuilder 和多个 ListItem，整个组在 List 中只占一个索引，组内行不占外层索引。
- 〔做法第 2 步〕ListAttribute.listDirection(value: Axis): ListAttribute 自 API 7 可用，Axis.Horizontal 让条目沿横向排列，Axis.Vertical 沿纵向排列，未设置 listDirection 时取 Axis.Vertical。
- 〔做法第 3、5 步〕List 按直接子项的展开顺序计索引。普通 ListItem 和 ListItemGroup 各占一位，if/else 只计实际生成的分支，设置项 visibility 为 Hidden 或 None 仍占一位，ForEach、LazyForEach 或 Repeat 的展开结果变化时会更新索引。
- 〔做法第 3、4、7 步〕应用页从 API 7 可用 Scroller.scrollToIndex(value: number, smooth?: boolean, align?: ScrollAlign, options?: ScrollToIndexOptions)。绑定 List 后它才按有效子项索引定位，负值或越界索引时不跳转，刷新渲染数据时只在刷新完成后才保证索引对应新内容。smooth 传 true 有动画，传 false 或不传则直接跳转。普通 Scroll 不支持该接口。
- 〔做法第 4 步〕Stage 模型自 API 10 支持 ScrollAlign。在 List 中，未传 align 时为 ScrollAlign.START，令目标项首部向视口首部对齐（已设 contentStartOffset 时取该偏移处）。ScrollAlign.AUTO 在目标项已完整可见时不滚动，否则选择滚动距离较短的首部或尾部对齐；设置了内容首尾偏移时按相应偏移处对齐。
- 〔原因 / 做法第 5、6、7 步〕应用页自 API 7 有 ListAttribute.onScrollIndex(event: (start: number, end: number, center: number) => void): ListAttribute，初始化及首尾可见子项索引变化时触发，start、end 是首尾索引；Stage 模型自 API 10 还报告 center 并在可见区中间项变化时回调。回调没有滚动来源参数，弹簧边缘效果下继续拖拽越界和回弹时也不触发。
- 〔原因 / 做法第 1、2、4 步〕连续分组装在无滚动控制器的 Scroll 中且点索引只写选中态时，用户点索引，内容区没有随点击定位。
- 〔原因 / 做法第 5、6 步〕List 通过 Scroller.scrollToIndex(index, true) 跨组滚动时，设备上的 onScrollIndex 可回报动画途中经过的索引；回调无条件用 start 更新选中态会导致点击的选中项跳变。
