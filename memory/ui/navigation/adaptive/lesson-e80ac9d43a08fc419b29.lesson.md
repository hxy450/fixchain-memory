# 列表-详情双栏中源列表 pane 随当前详情滚动定位（LaunchedEffect 观察当前文章或选中项）时，列表组件定义当前详情 ID 入参并按 ID 定位

ID：`lesson-e80ac9d43a08fc419b29` · 版本：2

[本主题](index.md)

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

## 来源（按需复核）

- [case-b4b0c3bef2449c6ea824](../../../../store/cases/case-b4b0c3bef2449c6ea824/ece6f2ddaa4e63f48f1ad81b3a9c2532d024dd81afe02ee5c4a752db53516d11.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`ece6f2ddaa4e63f48f1ad81b3a9c2532d024dd81afe02ee5c4a752db53516d11`
