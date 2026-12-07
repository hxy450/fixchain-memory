# 源端“滚到边界再拉才切换”（嵌套滚动只取正文消费后的剩余位移）迁移时，按正文滚动器是否已在边界判定，不用屏幕固定触摸带

## 何时使用

界面实现阶段，在阅读页、详情页实现上拉下一篇、下拉上一篇或拉到边界加载一类手势，并决定它与正文滚动如何分工时

## 适用情境

源端在可滚动正文上挂 nestedScroll 一类修饰（如自定义的 pullToLoad），其 NestedScrollConnection 只在 onPostScroll、onPostFling 收到正文滚动消费后剩下的量（onPostScroll 给剩余位移，onPostFling 给剩余速度）时累计拉动，正文已滚到顶或底、继续拉才触发；目标正文是 Scroll、List 或 Web，准备用 PanGesture、触摸带或覆盖层实现。

## 例外与边界

- 源端手势本就绑定在固定区域（屏幕边缘条带、独立把手、按钮），不经正文的嵌套滚动时，按源端区域实现

## 原因

源端的触发条件是“正文已到边界且手指仍在拉”，与手指落在屏幕哪一块无关；改成顶部、底部固定高度的触摸带后，从带内起手的普通滑动不再滚动正文，阅读中途就直接切到别的文章，带内的正文也滚不动。为降低手势冲突改用固定区域，等于换掉了源端的触发条件。

## 做法

1. 起手（TouchType.Down）时读正文滚动器的真实边界：到顶用 scroller.currentOffset().yOffset <= 0，到底用 scroller.isAtEnd()；Web 正文由外层 Scroll 承载时（Web 设 layoutMode(WebLayoutMode.FIT_CONTENT)；网页可能高于 7680 物理像素时还要在创建 Web 时指定 RenderMode.SYNC_RENDER，否则 Web 内部仍会出滚动条或白屏；网页里还要有 width=device-width 的 viewport meta 并让它生效（User-Agent 不含 Mobile 时 meta viewport 默认关闭，要设 metaViewport(true)），否则 Web 内部也会出滚动条）读外层滚动器，到底的判断可另在正文末尾放一个极小的标记节点，用 onVisibleAreaChange 按阈值数组（如 [0.0, 1.0]）在回调 (isExpanding, currentRatio) 里记录它是否可见；Web 不设 FIT_CONTENT、在自身内部滚动时，改用 WebviewController 的 getScrollOffset()（API 13 起）、getPageHeight() 与 Web 组件高度判边界。
2. 只有起手时已在对应边界、且纵向位移大于横向位移，才进入切换手势并累计拉动距离；否则不接管，触摸照常交给正文滚动。拉动阈值与松手判定照源端连接器的取值移植。
3. 确需改用固定区域或覆盖层时，作为与源端不同的差异登记并交决策，不以“降低手势冲突风险”为由直接交付。

## 可选检查

- 从文章开头在屏幕底部区域起手上滑，应只滚动正文；滚到页脚后再上拉才切到下一篇。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 androidx.compose.ui:ui 1.0.0 与 ui-android 1.13.1、androidx.compose.foundation:foundation 1.0.0 与 foundation-android 1.13.1（Google Maven 源码包，最旧与最新两版）；安卓平台资源和框架源码未用。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 原因〕Compose 的 NestedScrollConnection.onPostScroll(consumed: Offset, available: Offset, source: NestedScrollSource): Offset 在滚动的子节点自己消费之后调用：consumed 是下层所有嵌套滚动节点已消费的量，available 是剩给这个连接的位移；onPostFling(consumed: Velocity, available: Velocity): Velocity 在子节点 fling 结束后调用，available 是剩给父级的速度；onPreScroll、onPreFling 在子节点消费之前调用；四个方法未覆写时默认返回零（不消费）。compose ui 1.0.0 与 1.13.1 两版相同。
- 〔适用情境 / 原因〕Compose foundation 的 Modifier.scrollable（ScrollingLogic）每次拖动先 dispatchPreScroll 交祖先预消费，再按单轴自己滚动，剩下的量（拖动量 − 预消费 − 自身消费）作为 available 经 dispatchPostScroll 交给祖先的 onPostScroll：离边界还远时自身吃掉全部位移、available 为 0，滚到顶或底以后自身消费为 0、拖动量全部进 available。foundation 1.0.0 与 1.13.1 两版的分发顺序相同。子节点 fling 时动画每帧的位移也走同一路径交给 onPreScroll、onPostScroll（source 在 1.0.0 为 NestedScrollSource.Fling、1.13.1 为 SideEffect；拖动时 1.0.0 为 Drag、1.13.1 为 UserInput，1.13.1 里 Drag、Fling 已废弃，分别等于 UserInput、SideEffect），所以 fling 滚到边界后剩下的位移同样进 onPostScroll 的 available；fling 结束时剩下的速度交 onPostFling。
- 〔做法第 1 步〕Scroller.currentOffset(): OffsetResult（声明首段 @since 7；OffsetResult 类型 API 11 起）返回当前滚动总偏移量，xOffset、yOffset 分别是水平、竖直滚动总偏移，单位 vp；Scroller 没有和组件绑定时实际返回 undefined（声明里没写；API 23 起的 offset(): OffsetResult | undefined 显式带 undefined，其余与 currentOffset 一致）；Grid、List、WaterFlow 的内容没加载、布局完时总偏移是估算值，List 可用 childrenMainSize 修正。
- 〔做法第 1 步〕Scroller.isAtEnd(): boolean（API 10 起）查询组件是否已滚动到底部，true 为已到底，支持 ArcList、Scroll、List、Grid、WaterFlow；OpenHarmony 文档 Scroll 示例 4（嵌套滚动父组件向子组件传递滚动）在 onScrollFrameBegin 里就是用 scroller.isAtEnd() 判子 Scroll 已到底、用 scroller.currentOffset().yOffset <= 0 判子 Scroll 已在顶。
- 〔做法第 1 步〕Scroller 与滚动组件的绑定发生在组件创建阶段：绑定前调用 Scroller 方法按接口不同会不生效或抛异常；含滚动组件的自定义组件执行 aboutToAppear 时滚动组件还没创建，滚动组件的 onAppear 回调起已绑定、可正常调用。
- 〔做法第 1 步〕Web 组件的 layoutMode(mode: WebLayoutMode)（API 11 起；不调用时为 WebLayoutMode.NONE，网页在 Web 内部滚动）设为 WebLayoutMode.FIT_CONTENT 时，Web 高度随网页内容高度自适应、内部不出滚动条，和同层 ArkUI 组件一起由外层 Scroll 滚动；同时有这些限制：创建后不能动态切换 layoutMode，不能用 height 改组件高，只自适应高度不自适应宽度，不支持瀑布流（下拉到底加载更多）网页，不支持手势缩放网页，keyboardAvoidMode 为 RESIZE_CONTENT 时避让不生效，forceDisplayScrollBar 不支持常驻；Web 宽或高超过 7680px（物理像素）而没在创建时指定 RenderMode.SYNC_RENDER 时，文档在属性说明里写会整个白屏、在常见问题里写 Web 内仍出现滚动条；文档建议同时设 overScrollMode(OverScrollMode.NEVER)，否则滑到网页边缘时先触发 Web 自身的过界回弹，和 Scroll 的回弹冲突。
- 〔做法第 1 步〕Web 不设 FIT_CONTENT（WebLayoutMode.NONE）时网页在 Web 内部滚动，外层没有承载正文的 Scroll，网页的滚动位置要从 WebviewController 读（import { webview } from '@kit.ArkWeb'）：getScrollOffset(): ScrollOffset（API 13 起，含过滚动偏移，x、y 单位 vp）、getPageOffset(): ScrollOffset（API 20 起，不含过滚动偏移，不支持时抛 801）；网页高度用 getPageHeight(): number（单位 vp，WebviewController 没关联 Web 组件时抛 17100001）。
- 〔做法第 1 步〕onVisibleAreaChange(ratios: Array<number>, event: VisibleAreaChangeCallback): T（通用事件，API 9 起；API 22 起另有带 measureFromViewport: boolean 的重载）：ratios 是阈值数组，每个阈值是组件可见面积（只算父组件内、直到窗口边界的裁切后面积）与自身面积之比，取值 [0.0, 1.0]，小于 0 按 0.0、大于 1 按 1.0，接近 0、1 时按不超过 0.001 的误差舍入；比值变化中达到任一阈值时回调 VisibleAreaChangeCallback = (isExpanding: boolean, currentRatio: number) => void（该类型名 API 12 起），isExpanding 为比值比上一次回调变大，currentRatio 是触发时的比值。
- 〔做法第 1 步〕onVisibleAreaChange 的可见比例不计兄弟组件、祖先的兄弟节点和窗口对它的遮挡（Stack 里被上层节点盖住、Z 序在下的节点仍算可见），不计旋转；不支持未挂树的节点（预加载的节点、overlay 挂载的自定义节点）；不计 scale 变换（要用 API 22 的重载并把 measureFromViewport 设为 true）；opacity 为 0 也计入可见面积；系统每帧检测可见比例变化。
- 〔做法第 1、2 步〕onTouch(event: (event: TouchEvent) => void): T 在手指或手写笔触摸时回调，触摸事件默认冒泡、可被多个组件消费，TouchEvent.stopPropagation() 阻止冒泡；TouchEvent.type 是 TouchType（Down 按下、Up 抬起、Move 移动、Cancel 取消）；touches 是屏幕上全部触点、changedTouches 是本次变化的触点（非注入场景两者采样率不同、数据可能不同），用前要判空；TouchObject.x、y 是以事件响应组件为基准的组件坐标，windowX、windowY（API 10 起）是窗口坐标，单位都是 vp。
- 〔适用情境 / 做法第 2 步〕组件不设 hitTestBehavior 时触摸测试类型为 HitTestMode.Default：自身及子节点响应、阻塞兄弟节点的触摸测试；Stack 里多个节点触摸区重叠、最上层节点的子组件命中时，默认只对最上层节点做触摸测试，只有把上层节点设为 HitTestMode.Transparent（自身和子节点响应，不阻塞兄弟和祖先）时下层节点才参与；HitTestMode.None 自身不响应、不阻塞子节点、兄弟和祖先；HitTestMode.Block 自身响应并阻塞子节点、兄弟和祖先；触摸测试结果影响点击、触摸、拖拽、手势等事件的分发。
- 〔适用情境 / 做法第 2 步〕通过 gesture 绑定的手势默认子组件优先识别；父组件用 priorityGesture 绑定时父组件优先（绑定长按时最短触发时间较短的先响应，忽略 priorityGesture）；parallelGesture 绑定可与子组件手势同时触发的手势，父组件设了以后父子组件相同的手势都可触发；Scroll 内部已绑定实现跟手滚动的手势，文档要求另加自定义手势时按手势拦截增强处理。
- 〔原因〕滚动正文上层叠放宽满、高约 56vp、挂 PanGesture 的固定条带时，在设备上从条带区域起手做普通上滑，正文还没滚到底就触发条带的切换动作（切到相邻一篇）。
