# 源 LazyColumn 的 stickyHeader 置顶后仍属于列表时，用 List 分组头保留拖动、点击和测量

ID：`lesson-b687382c7eed8fbb1b10` · 版本：1

[本主题](index.md)

## 何时使用

源 LazyColumn 用 stickyHeader，或按开关在 stickyHeader 与普通 item 间切换。目标规格或实现把头放到 List 外固定、单独偏移覆盖，或把吸顶写成只需视觉一致。

## 适用情境

用于 ArkUI List 里随对应列表滚动、到达边缘才固定的标题或交互内容，及按内容是否超出视口控制折叠的布局。

## 例外与边界

- 源标题本来就固定在滚动容器之外时，让它继续独立布局。源头部的子控件有自己的拖动或点击策略时，保持该策略。
- 未达到 List.sticky 所需 API 9 时，只有等效的滚动、命中与测量已确认，才可采用替代。

## 原因

吸顶属于滚动容器的布局与手势。移到外层时，画面仍能置顶，从头部起拖却无法滚动，按内容总高判断折叠也会漏算头部。

## 做法

1. 在源 stickyHeader 或切换分支定位头部、所属条目和滚动轴。目标把头写在 List 之外或漏掉吸顶开关时，按 API 9 起的 List.sticky 和 ListItemGroup 声明落规格及实现，即使本轮没有编译步骤也可定结构。
2. 纵向吸顶用 List { ListItemGroup({ header: 头部 Builder }) { ListItem() { 内容 } } }.sticky(StickyStyle.Header)。动态关闭吸顶时在同一个 List 里把该内容写回普通 ListItem，并令该分支无吸顶；源确有同组吸底时用 footer Builder 和 StickyStyle.Footer，两端都固定用 StickyStyle.Header | StickyStyle.Footer 或 API 20 起的 StickyStyle.BOTH。
3. 存在内容未满不折叠的判断时，把 onAreaChange 等测量挂到包含头和内容的实际 ListItemGroup 或等效测量容器，以完整内容主轴尺寸和视口比较。列表还有组外条目时把这些参与滚动的条目计入同一口径。

## 可选检查

- 分别从吸顶内容与普通项起拖，确认同一列表滚动且头部原点击仍命中。切换吸顶开关后核短内容与溢出内容的折叠结果。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-172936bfc4a46ffc1d0f](../../../store/cases/case-172936bfc4a46ffc1d0f/6998b12b221662b82553407a7689d7865c3ecd1e0f76966e906bb2c671b4d9ca.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`6998b12b221662b82553407a7689d7865c3ecd1e0f76966e906bb2c671b4d9ca`
