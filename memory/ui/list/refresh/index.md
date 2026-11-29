# ui/list/refresh

下拉刷新 Refresh：onRefreshing 在程序置 refreshing（含初始加载态）时的触发与守卫，共享刷新组件 refreshing 的双向镜像与手势后复位，按源端嵌套滚动范围限制下拉起手区域

[上一级](../index.md)

## 本级经验

- [Refresh.onRefreshing 会在程序置 refreshing 时触发，发起刷新前先判断是否已在运行](lesson-fa79c5a6658c68b71a21.lesson.md)
  - 时机：界面转换时把 SwipeRefreshLayout 映射为 Refresh、且绑定给 refreshing 的状态还会被运行态事件或菜单刷新等程序置为 true 时，以及接线时把运行态事件接到 refreshing 绑定状态时；也包括把 Compose SwipeRefresh(rememberSwipeRefreshState(loading)) 一类由业务加载态驱动指示器的共享组件映射为 Refresh、把页面加载态直接绑给 refreshing 时
  - 情境：源 setOnRefreshListener 只响应用户下拉，另由运行态事件 setRefreshing 同步指示器；目标 Refresh({ refreshing: $$state }) 的状态会被事件或菜单刷新程序置为 true。也包括源端 Compose SwipeRefresh 的 state 只随业务 loading 显示、onRefresh 只表示用户下拉请求，而页面 loading 初值为 true；目标把这份加载态绑给 refreshing 后，页面首帧进入刷新态就会回调 onRefreshing。
- [共享下拉刷新组件用 $$ 绑定的本地镜像承载 refreshing 并在手势后回写：单向传入时不切换 loading 的调用方会一直转圈](lesson-f7193c256a5169f87ca9.lesson.md)
  - 时机：界面实现阶段，把源端共享的下拉刷新组件（由调用方加载态驱动指示器）转换为 ArkUI Refresh，确定 refreshing 的绑定与复位方式时
  - 情境：源端共享组件用 SwipeRefresh(state = rememberSwipeRefreshState(loading)) 一类受控写法，指示器只随调用方 loading 显示；多个页面共用它，其中有调用方的 refresh 只调用仓储、不切换 loading（结果靠数据流更新）；目标准备把 loading 以 @Param 单向传给 Refresh({ refreshing })。
  - 例外：组件不共享、页面自己持有一份以 $$ 绑定给 Refresh 的刷新状态，并在刷新完成路径上回写 false 时，直接用这份页面状态，不必另做镜像
- [源端下拉刷新只经子滚动节点的嵌套滚动起手时，ArkUI Refresh 按真实内容矩形限制起手区域：内容外空白与留白处下拉不刷新](lesson-c7dbb283627f40cd065a.lesson.md)
  - 时机：规格提取与界面实现阶段，把 Accompanist SwipeRefresh 等依赖嵌套滚动的下拉刷新映射为 ArkUI Refresh，确定下拉可从哪里起手时
  - 情境：源端刷新容器包着随内容收高的 LazyColumn 或 Column.verticalScroll，滚动节点外还有内容下方空白、外层 padding 留白或标题；目标 Refresh 包住宽高铺满的 List/Scroll（layoutWeight(1)、height('100%')），且刷新会用远端或模拟数据覆盖本地状态。
  - 例外：源端滚动节点本就铺满刷新区域、没有滚动节点外的空白与留白，或当前任务明确要求整页可下拉时，保持 Refresh 默认的整帧起手
