# 列表行随条目字段变化的显示：以 id 为键换新对象时先让新值到达行，不在 aboutToAppear 缓存

ID：`lesson-ef7b463166f889a3e9fa` · 版本：3

[本主题](index.md)

## 何时使用

界面实现阶段，把源端列表行里随条目字段变化的派生文案（菜单项文字、阅读时长与词数等）迁到会被 Repeat/ForEach 按 id 保留或复用的行组件，决定在哪里求值时

## 适用情境

源端在 Composable 里直接按当前条目字段选文案（如按是否已收藏选“保存”或“取消保存”），或用 remember(条目字段) 只在该字段变化时重算，并按结果决定整行是否显示；目标列表以条目 ID 作键保留行实例，条目可能以新对象替换传入，也可能在同一 @ObservedV2 对象上改 @Trace 字段；行组件准备在 aboutToAppear 里算好存进 @Local 或普通字段。

## 例外与边界

- 用 ForEach 且键随这些字段变化（键一变整行按新组件重建），或条件渲染每次新建实例时，aboutToAppear 每次都会执行，已有写法不必按这条改；Repeat 换键时新键可能接手旧节点、不重新执行 aboutToAppear，不在此例；用 ForEach 或没设 virtualScroll 的 Repeat、键只取条目 ID 时，条目换成新对象不会同步给已有行（行仍绑定旧对象），在行里现算或用 @Monitor 都读不到新值：要么在原对象上改 @Trace 字段，要么用设了 virtualScroll 的 Repeat，要么让键随这些字段变化（ForEach 按新组件重建这一行，没设 virtualScroll 的 Repeat 由新键接手旧节点并更新数据）

## 原因

aboutToAppear 每个组件实例只执行一次。键不变时行实例被保留，不再走 aboutToAppear：同一 @ObservedV2 对象上的 @Trace 字段原地变化，只通知读这个字段的 build 与 @Monitor；条目换成新对象时，设了 virtualScroll 的 Repeat 保留这一行并按新对象刷新，ForEach 和没设 virtualScroll 的 Repeat 不把新对象同步给这一行（见例外与边界）。aboutToAppear 里缓存的文案停在首次进入时：收藏后菜单仍显示“保存”、点了却执行取消保存；词数变了读时和词数还是旧的；缓存为空时该出现的行缺失，已有文案时该消失的行残留。

## 做法

1. 先让新值能到达行：ForEach（或没设 virtualScroll 的 Repeat）只以条目 id 为键、条目换成新对象时，行仍绑旧对象，build 里现算和 @Monitor 都读不到新值（V1 @Prop 同样收不到）——把会变且显示的字段并入键、改为原位改 @Trace 字段，或用设了 virtualScroll 的 Repeat；图标、整行显隐这类由条目字段决定的显示同样适用。之后，源端每次组合都现算的表达式（没有 remember），目标写在 build 或 @Builder 里直接读 this.item 的当前字段，点击回调同样按当前字段决定动作；不先存进 aboutToAppear 算好的字段。
2. 源端用 remember(条目字段) 缓存、或计算较重要保留缓存时，保留首次计算（@Monitor 不对初始值回调），缓存放进 @Local（常规成员变量重新赋值不刷新 UI），再用 @Monitor 同时监听条目本身和该字段路径（写法如 @Monitor('item', 'item.<该字段>')），对象替换与原位改字段走同一个重算方法。
3. 重算遇到源端不显示的分支（显示开关关闭、计算结果不为正）时清空已缓存的文案，让渲染条件随之隐藏整行，不提前返回留下旧值。

来源支持：3 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-15cee0eefd89b6b32277](../../../store/cases/case-15cee0eefd89b6b32277/11a8a45a83ab24b8ae8c2ca10a87d17ff5ecf11c5393fd275c8b6c0a35d9cfd5.json) · 结论：diagnosis, recommendation:1
  卡片版本：`11a8a45a83ab24b8ae8c2ca10a87d17ff5ecf11c5393fd275c8b6c0a35d9cfd5`
- [case-8f46e47376dc2110821a](../../../store/cases/case-8f46e47376dc2110821a/272aa68fde798a5468a8c17126108ec8b3c2d8f0244e053372baeca0e81cb192.json) · 结论：diagnosis, recommendation:2
  卡片版本：`272aa68fde798a5468a8c17126108ec8b3c2d8f0244e053372baeca0e81cb192`
- [case-fbc0c6ee8b7e907689a7](../../../store/cases/case-fbc0c6ee8b7e907689a7/74e3539cca4580f801a360b0b3a0866b9b83c6da3230d728884e3bd2d70b6d06.json) · 结论：diagnosis, recommendation:1
  卡片版本：`74e3539cca4580f801a360b0b3a0866b9b83c6da3230d728884e3bd2d70b6d06`
