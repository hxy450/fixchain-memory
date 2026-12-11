# RecyclerView 迁成 ArkUI 懒列表时，把取数接口和滑动操作挂到各自的宿主

ID：`lesson-c381abd07301d9b86d3b` · 版本：1

[本主题](index.md)

## 何时使用

Android 用 RecyclerView.Adapter 给行供数，或以 ItemTouchHelper 给行加滑动，目标已选 List、ListItem 与 LazyForEach。数据源写了 `getTotalCount()`，或 `.swipeAction(...)` 落在行内 Row 的 Builder。

## 适用情境

用于实现同一列表的取数、行承载及行滑动。适用于直接写 ListItem 或将行内布局抽为 Builder，滑动分支也适用于普通非懒渲染的 ListItem。

## 例外与边界

- 没有滑动操作的行只接数据源。未使用 LazyForEach 时无需引入 IDataSource。已有相同条目宿主与数据更新契约时沿用。

## 原因

LazyForEach 调 `IDataSource` 的具体成员。可滑出的行部件属于 ListItem，内容 Row 既不实现数据接口也不拥有行的滑出属性。

## 做法

1. 在实际 List 树里分别定位 `LazyForEach` 的数据源和生成的 `ListItem`。看到 getTotalCount 或 swipeAction 挂在行内容根节点时，把名字和宿主改到对应分支。
2. 从 API 7 起 `IDataSource` 用 `totalCount(): number`、`getData(index)`、`registerDataChangeListener` 和 `unregisterDataChangeListener`给 LazyForEach 提供数据。把总数和数据读取接到同一集合，保留现有数据变化通知。
3. API 9 起把 `swipeAction(options)` 接在 `ListItem() { this.rowContent(item) }` 的外层属性链。让滑动项取该行的数据及原操作回调。ListItem 由 List 或 ListItemGroup 承载，Builder 只画行内布局。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-a3c9f45c1b4dd1fb77b8](../../../store/cases/case-a3c9f45c1b4dd1fb77b8/baccd8870a27e2b183adcd2fcefc445409da768dc8e1cc4220dcadd5779dd454.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`baccd8870a27e2b183adcd2fcefc445409da768dc8e1cc4220dcadd5779dd454`
- [case-de8de9ff9274ca3ce884](../../../store/cases/case-de8de9ff9274ca3ce884/d059c48a9b93c30e4e67d4f95f146b58539dcd29ad987d6d6a4b1dcdd3f6e3f8.json) · 结论：diagnosis, recommendation:3
  卡片版本：`d059c48a9b93c30e4e67d4f95f146b58539dcd29ad987d6d6a4b1dcdd3f6e3f8`
