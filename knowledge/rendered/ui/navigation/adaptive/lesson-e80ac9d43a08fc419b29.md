# 列表-详情双栏中源列表 pane 随当前详情滚动定位（LaunchedEffect 观察当前文章或选中项）时，列表组件定义当前详情 ID 入参并按 ID 定位

## 何时使用

界面转换与接线阶段，转换列表-详情双栏的列表 pane、定义宿主到列表组件的入参，并决定随当前详情变化的副作用由本组件实现还是移交时

## 适用情境

源端列表 pane 在双栏（isTwoPane）时用 LaunchedEffect(readerState) 一类副作用观察共享的当前详情 ID，变化时在列表快照里按 ID 找到条目并 animateScrollToItem；目标列表组件被宿主页嵌入，当前详情 ID 由宿主或单例服务持有，宿主到列表的入参由转换者定义。

## 原因

这类联动写在列表 pane 内部的副作用里，宿主契约和页面规格常常不列；列表组件的入参只有显隐、返回与打开详情的回调时，组件拿不到当前详情 ID，联动就无处实现：正文连续切到后面的条目后，左栏仍停在原处，当前条目不在可见范围。

## 做法

1. 转换列表 pane 时逐条列出随共享状态（当前详情、选中项）触发的副作用，在本组件实现；确需后续切片补的，按 lesson-4f81eeea17b94190c2de 登记带负责方的移交项。
2. 给列表组件定义当前详情 ID 入参（或订阅持有它的单例服务），宿主只在双栏且列表可见时传入、其余时候传空；组件用 @Monitor 监听它，变化且非空时在当前渲染的数据里按 ID 找下标，找不到就不滚动，不用详情侧带来的列表下标。列表重新显示时入参由空变为当前 ID，会再定位一次。
3. 平铺列表用 Scroller 的 scrollToIndex；带吸顶分组头的 List 用 ListScroller 的 scrollToItemInGroup(组下标, 组内下标, …)。对齐方式和同一副作用里的其他动作（如折叠顶栏）照源端滚动调用迁移（见 lesson-f0a40d990c62738fc04e），不按观感改成居中：源端 animateScrollToItem(index, scrollOffset) 让条目停在视口起点、再按 scrollOffset 像素偏移（负值时停在起点下方，前面的条目不够填这段距离时——含 index 为 0——列表到顶即停，下移量小于 |scrollOffset|），平铺列表写成 scrollToIndex(index, true, ScrollAlign.START, { extraOffset: LengthMetrics.px(scrollOffset) })（extraOffset 自 API 12 起，正值向底部、负值向顶部额外偏移，LengthMetrics 从 '@kit.ArkUI' 导入）；scrollToItemInGroup 只有 smooth、align 两个可选参数，没有额外偏移，吸顶分组下源端的非零 scrollOffset 照搬不了，在交付说明里写明所选对齐与源端的差异。

## 可选检查

- 双栏下在正文里连续切到下一篇若干次，左栏应始终能看到当前条目；吸顶分组头开启与关闭两种列表形态各试一次。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 未用平台资源和框架源码；依赖库 androidx.compose.foundation、androidx.compose.ui、androidx.compose.runtime 取官方参考文档与 androidx-main 源码（应用所用版本未核，无 Gradle 缓存）；复核另取 foundation 1.0.0、foundation-android 1.13.1 源码包（Google Maven）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 2 步〕Compose 的 LaunchedEffect(key1) { … } 在进入组合时把块作为协程启动；以不同的 key1 重组时取消并重新启动；离开组合时取消；列表 pane 离开组合、又重新进入组合时，块重新启动执行
- 〔适用情境 / 做法第 3 步〕Compose 的 LazyListState.animateScrollToItem(index, scrollOffset = 0)（foundation 1.0.0 起）带动画滚到 index 条目，滚完后条目位于视口起点并按 scrollOffset 像素偏移；scrollOffset 为正表示向前滚（自上而下的列表里条目再往上移、部分出屏），为负时按同一约定反向，条目停在视口起点下方 |scrollOffset| 处——前提是它前面的条目够填这段距离；前面的条目不够（含 index 为 0）时列表滚到顶端就停，条目下移量小于 |scrollOffset|，index 为 0 时条目停在列表起点、不下移（foundation 1.0.0 与 1.13.1 的 LazyListMeasure 相同）；该条目之后的内容不足以填满视口时，测量会把前面的条目补进来、停在列表末端，条目到不了视口起点（foundation 1.13.1 源码 LazyListMeasure）
- 〔做法第 2 步〕@Monitor（API 12 起）只能用在 @ComponentV2 组件和 @ObservedV2 类里，组件里只能监听 @Local、@Param、@Provider、@Consumer、@Computed 装饰的变量；被监听的值按 === 判断变化，不相等时调用回调，一次事件里多次修改只比较初值和终值；@Monitor 在状态变量初始化完成之后才生效，组件创建时 @Param 拿到的初始值不触发回调，组件销毁时失效
- 〔做法第 2 步〕V1 的 @Component 组件里对应的是 @Watch：第一次初始化时 @Watch 方法不被调用，只在之后状态变量改变时调用，并在属性变更之后同步执行
- 〔做法第 2 步〕Scroller 控制器与滚动组件的绑定发生在组件创建阶段，绑定后才能正常调用 Scroller 的方法，否则按接口不同不生效或抛异常；在外层自定义组件的 aboutToAppear 里内部滚动组件还没创建、不能调用，到滚动组件的 onAppear 回调时已绑定、可以调用
- 〔做法第 3 步〕List 的直接子组件是 ListItemGroup 时，scrollToIndex 的 value 是容器子组件、即该 ListItemGroup 的索引，onScrollIndex 也把每个 ListItemGroup 整体计为一个索引；要滚到组内某个 ListItem 用 ListScroller.scrollToItemInGroup
- 〔做法第 3 步〕Scroller.scrollToIndex(value: number, smooth?: boolean, align?: ScrollAlign, options?: ScrollToIndexOptions)（API 7 起，options 自 API 12 起）：smooth 不传时为 false（无动画）；align 不传时 List 为 ScrollAlign.START（Grid 为 ScrollAlign.AUTO、WaterFlow 为 ScrollAlign.START）；options 不传时没有额外偏移；value 为负或大于容器子组件最大索引时本次跳转不生效
- 〔做法第 3 步〕在 LazyForEach、ForEach、Repeat 刷新数据源时，scrollToIndex 须在数据刷新完成之后调用
- 〔做法第 3 步〕ScrollAlign（API 10 起）：START = 0 指定条目首部与容器首部对齐，CENTER = 1 条目在主轴方向居中，END = 2 尾部对齐，AUTO = 3 条目已完全在显示区内时不调整、否则按滑动距离最短把首部或尾部对齐使它完全显示；List 设了 contentStartOffset 时 START 对齐到 contentStartOffset 处，设了 contentEndOffset 时 END 对齐到 contentEndOffset 处
- 〔做法第 3 步〕ScrollToIndexOptions.extraOffset?: LengthMetrics（API 12 起）是滑到指定索引后的额外偏移：正值向底部、负值向顶部额外偏移；LengthMetrics.px(value)、LengthMetrics.vp(value)（API 12 起，从 '@kit.ArkUI' 导入）分别按 px、vp 给值，取值可为负
- 〔做法第 3 步〕ListScroller（API 11 起，声明在 component 里、不用 import）继承 Scroller、具有它的全部方法，只能一对一绑定到一个 List，用 List({ scroller: listScroller }) 绑定（ListOptions.scroller 的类型是 Scroller）
- 〔做法第 3 步〕ListScroller.scrollToItemInGroup(index: number, indexInGroup: number, smooth?: boolean, align?: ScrollAlign): void（API 11 起）滑到第 index 个 ListItemGroup 里第 indexInGroup 个 ListItem：smooth 不传时为 false，align 不传时为 ScrollAlign.START，没有额外偏移参数；index 或 indexInGroup 为负或超出最大索引时本次跳转不生效；控制器没有绑定组件时报错误码 100004
