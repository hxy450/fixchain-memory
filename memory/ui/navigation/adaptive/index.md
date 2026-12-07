# ui/navigation/adaptive

宽窗自适应导航结构：列表-详情分栏的进入条件、各目的地的 pane 角色（列表、详情、全宽 push）与无详情时的占位，分栏宽度阈值的来源

[上一级](../index.md)

## 本级经验

- [列表-详情双栏中源列表 pane 随当前详情滚动定位（LaunchedEffect 观察当前文章或选中项）时，列表组件定义当前详情 ID 入参并按 ID 定位](lesson-e80ac9d43a08fc419b29.lesson.md)
  - 时机：界面转换与接线阶段，转换列表-详情双栏的列表 pane、定义宿主到列表组件的入参，并决定随当前详情变化的副作用由本组件实现还是移交时
  - 情境：源端列表 pane 在双栏（isTwoPane）时用 LaunchedEffect(readerState) 一类副作用观察共享的当前详情 ID，变化时在列表快照里按 ID 找到条目并 animateScrollToItem；目标列表组件被宿主页嵌入，当前详情 ID 由宿主或单例服务持有，宿主到列表的入参由转换者定义。
- [列表-详情容器窄屏单栏打开详情时，列表子树保持挂载（叠放隐藏或压栈），不用 if/else 把列表换成详情](lesson-7185c9606f06e687bdab.lesson.md)
  - 时机：界面实现阶段，把源端列表-详情自适应容器（ListDetailPaneScaffold 一类）的窄屏单栏切换翻成 ArkUI 结构、决定详情显示期间列表怎样承载时；规格写“窄屏退化为栈式”时同样适用
  - 情境：源端列表 pane 与详情 pane 同属一个 scaffold，窄屏只显示其一（AnimatedPane 进出场），列表页用 rememberSaveable(LazyListState.Saver) 或保存状态的导航条目装饰器保住滚动位置，返回时还可能按当前阅读项重新定位；规格写“窄屏退化为栈式/列表页与详情页”；目标列表组件每个实例新建 Scroller、在组件内持有已加载分页，写者准备按是否有选中详情用 if/else 二选一渲染。
  - 例外：列表的滚动索引与偏移、已加载分页已由组件外的页面或共享模型持有，列表重建时按保存值恢复（源端返回时另有定位规则的照源端定位）：此时条件替换不丢状态
- [宽窗列表-详情分栏按当前目的地的 pane 角色进入：只有详情目的地进右侧 pane，同一顶层下 push 的其他页面保持全宽](lesson-b0992775b0a4c114e04b.lesson.md)
  - 时机：应用壳与导航实现阶段，用 Navigation 的 Split/Stack 模式或自绘双栏模拟源端按目的地 pane 元数据（listPane、detailPane）决定分栏的宽窗列表-详情布局，确定何时进入分栏、哪些页面进入详情 pane 时
  - 情境：源端用 ListDetailSceneStrategy、ListDetailPaneScaffold 等列表-详情布局，各目的地带 pane 元数据（listPane、detailPane 或没有元数据）；目标在单个 Navigation 中按宽度断点切 NavigationMode.Split，列表所在顶层下还能 push 搜索、设置等非详情页。
  - 例外：Navigation 不设 mode 时默认 NavigationMode.Auto：宽度不小于 600vp 就自动分栏，push 的页面都显示在右侧内容区。要让栈顶为非详情目的地时全宽显示，得按栈顶角色显式切到 NavigationMode.Stack，不能靠默认值。
