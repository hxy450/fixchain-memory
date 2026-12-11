# 侧栏按可见分组选中且点击能定位时，用一列完整分组并隔离程序滚动回写

ID：`lesson-a3637bfaa120c0c0ee9e` · 版本：1

[本主题](index.md)

## 何时使用

源侧栏点击会定位内容列表里的分组，同时主列表按可见项反推侧栏选中。目标只渲染 selectedIndex 对应的一组，或已渲染全组但点击只改高亮，或动画中高亮跟着中间组跳。

## 适用情境

用于同页索引栏和连续分组内容的双向联动。源可通过 Compose LazyListState 按位置跳转并读可见项，目标按实际分组顺序建立可见项和侧栏的映射。

## 例外与边界

- 源点击只切换独立内容面板时保留单组。源只做单向定位时保留该方向。现有结构和点击、手势、到尾时的选中效果等效时沿用。

## 原因

连续分组需要同一滚动坐标系。程序定位也会产生可见索引变化，直接回写会把用户刚点的目标覆盖成动画途经项。

## 做法

1. 读取侧栏点击、右侧列表体和可见项回写，截断时补读实际引用的内容组件。源确有双向联动时，在规格明确右侧全组可滚，在实现中用绑定 Scroller 的同一个 List，每组一个顶层 ListItem 或 ListItemGroup。
2. 列表挂载且数据更新后，点击侧栏调用 scrollToIndex(index, true)，源要求即时跳转时传 false。源按首个可见组回写时，用 onScrollIndex 的 start 更新高亮，回写高亮时不再次定位。
3. 动画前记录本次目标并立即选中，忽略途经索引，等首个可见组命中目标或本次超时释放。末组无法到首位时也用超时释放，连续点击使旧目标及旧定时器失效。

## 可选检查

- 按本次分组顺序分别走远距离点击、手势滚动、点尾部和快速连点，核对侧栏选中与右侧可见组及程序滚动结束后的手势回写。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-455133ba2c8a862f7ce2](../../../store/cases/case-455133ba2c8a862f7ce2/65ec70eb162ce73abe1c6474a77d04a1cdfcca2bcdaab8e05508a5e0c46c895f.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`65ec70eb162ce73abe1c6474a77d04a1cdfcca2bcdaab8e05508a5e0c46c895f`
- [case-722d7aa5f8d4f236bd6f](../../../store/cases/case-722d7aa5f8d4f236bd6f/ca1b299d3c590c17ee12ade9fdba4955cb8066dd9e2fde60755cd3f8f6f2067a.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`ca1b299d3c590c17ee12ade9fdba4955cb8066dd9e2fde60755cd3f8f6f2067a`
