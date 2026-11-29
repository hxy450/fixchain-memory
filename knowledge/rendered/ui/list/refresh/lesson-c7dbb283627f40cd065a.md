# 源端下拉刷新只经子滚动节点的嵌套滚动起手时，ArkUI Refresh 按真实内容矩形限制起手区域：内容外空白与留白处下拉不刷新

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 依赖库 com.google.accompanist:accompanist-swiperefresh 0.8.0、0.36.0（Maven Central 源码包）；androidx.compose.foundation:foundation-android 1.10.0、1.12.0（Google Maven 源码包）；未用平台资源和框架源码。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕Accompanist SwipeRefresh（accompanist-swiperefresh 0.8.0 与 0.36.0 这段源码相同）只在外层 Box 上挂 Modifier.nestedScroll(…)，自己不处理触摸和拖动：下拉只能经子滚动节点分发的嵌套滚动收到（拖动产生、向下且子节点没有消耗完的那部分），触点落在子滚动节点之外（滚动节点外的 padding、标题、滚动节点下方的空白）时不会下拉，也不会调用 onRefresh；swipeEnabled 为 false 或正在刷新时也不接收下拉
- 〔做法第 1 步〕Compose LazyColumn（foundation 1.10.0 与 1.12.0 相同）测出的高度是已摆放各项的总高（含 Arrangement 的项间距）加上下 contentPadding，再经父约束 constrainHeight 限到父约束内，contentPadding 那一段属于 LazyColumn 自身：没有 fillMaxSize、fillMaxHeight、weight、固定高度这类修饰、父约束最小高度为 0 时，项不满一屏的 LazyColumn 只有各项加 contentPadding 那么高，下方空白不属于它；项超出时取父约束的最大高度；没有任何项时取「父约束最小高度」和「上下 contentPadding 之和」中较大的一个（不超过父约束最大高度）
- 〔做法第 1 步〕Compose Modifier.verticalScroll（foundation 1.10.0 与 1.12.0 相同）用无限最大高度测量内容（最小高度沿用父约束），自身高度取内容高度和父约束最大高度的较小者：Column 只设 fillMaxWidth 再接 verticalScroll、父约束最小高度为 0 时，内容不满一屏的滚动节点随内容收高，下方空白不属于它；父约束最小高度大于内容时，内容被撑到这个最小高度，滚动节点也就这么高
- 〔原因〕Refresh（API 8 起，只支持单个子组件，API 11 起子组件跟随手势下移）组件内部已绑定手势实现跟手下拉等功能，增加自定义手势要按「手势拦截增强」处理；不能用鼠标按下拖动来下拉刷新
- 〔原因〕Refresh 包着宽高铺满（layoutWeight(1) 或 height('100%')）的 List、Scroll，中间的容器没有绑定手势时，内容不满一屏也能从 Refresh 内任一处起手下拉刷新：最后一行下方的空白、短内容下方、容器内边距留白处下拉都进入刷新
- 〔原因 / 例外与边界〕Refresh 和内容小于自身的 List 嵌套、中间还有其他组件时，手势可能被中间组件响应而不产生下拉刷新（文档示例里中间的 Column 绑了纵向 PanGesture）；把 List 的 edgeEffect 第二个参数里 alwaysEnabled 设为 true 时，List 在不满一屏时也响应手势，并经嵌套滚动带动 Refresh 下拉
- 〔做法第 2 步〕onTouchIntercept(callback: Callback<TouchEvent, HitTestMode>): T（API 12 起，通用属性，只能在 Stage 模型用）在用户按下、系统做触摸测试收集响应组件时回调，按返回的 HitTestMode 决定这次交互里自身和子节点、兄弟节点是否参与命中；回调里用 TouchEvent.touches 前要先判空
- 〔做法第 2 步〕HitTestMode（API 9 起）：Default 自身和子节点响应、阻塞兄弟节点、不影响祖先；Block 自身响应，阻塞子节点、兄弟节点和祖先；Transparent 自身和子节点响应，不阻塞兄弟节点和祖先；None 自身不响应，不阻塞子节点、兄弟节点和祖先；BLOCK_HIERARCHY（API 20 起）自身和子节点响应，阻止优先级更低的兄弟节点和父节点；BLOCK_DESCENDANTS（API 20 起）自身和全部后代都不响应，不影响祖先
- 〔做法第 2 步〕Refresh 的 onTouchIntercept 对某次按下返回 HitTestMode.BLOCK_DESCENDANTS 时，这次交互里 Refresh 自身的下拉手势和它里面的全部子组件都不参与命中：既不能从这一点下拉刷新，也不能从这一点滚动列表或点中子组件，Refresh 的祖先组件不受影响；返回 HitTestMode.Default 时 Refresh 和子组件照常响应
- 〔做法第 2 步〕onTouchIntercept 收到的 TouchEvent 里，type 是 TouchType（Down、Up、Move、Cancel 等），touches 是全部触点（用前要判空）；TouchObject.windowX、windowY（API 10 起）是触点在应用窗口坐标系里的坐标，x、y 是相对事件响应组件的坐标，单位都是 vp
- 〔做法第 2 步〕getRectangleById(id: string): componentUtils.ComponentInfo 由 this.getUIContext().getComponentUtils() 取到的 ComponentUtils 调用（API 10 起；@ohos.arkui.componentUtils 里直接调的同名接口 API 18 起废弃）：按组件 .id() 取大小和位置，size、windowOffset（相对窗口）、screenOffset、localOffset 单位都是 px；要在目标组件挂上组件树并完成布局后取；返回的是布局位置，offset、markAnchor、Edges 类 position 和 rotate、translate、scale、transform 都不计入；拿不到 UI 上下文时抛错误码 100001
- 〔做法第 2 步〕UIContext.px2vp(value: number): number（API 12 起）把 px 值按当前 UI 上下文换成 vp
- 〔做法第 2 步〕Refresh 没设 builder、refreshingContent 时，下拉位移是改子组件的 translate 实现的：下拉过程中子组件的 onAreaChange 不触发，子组件自己设的 translate 不生效；设了 builder 或 refreshingContent 时改的是子组件相对 Refresh 的位置，onAreaChange 会触发
- 〔做法第 3 步〕Refresh 的 onTouchIntercept 返回 HitTestMode.None 时，Refresh 自身不参与命中但子节点照常参与：触点落在子 Scroll 上时，Scroll 响应下拉并经嵌套滚动带动父 Refresh，设备上仍会进入刷新
