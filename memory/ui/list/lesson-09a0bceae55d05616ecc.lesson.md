# 会换位或增删的列表，位置相关值（首尾标记、序号、上移/下移可用态、首尾圆角）在渲染时按当前位置计算，不取 ForEach/Repeat 生成时的闭包 index

ID：`lesson-09a0bceae55d05616ecc` · 版本：6

[本主题](index.md)

## 何时使用

界面实现阶段，把 Compose itemsIndexed 一类按当前 index 计算行参数的列表迁成 ForEach/Repeat，且列表会换位（上移、下移、拖动）、插入或删除条目时（前提：键不含位置；用默认键或自动拼 index 的不用改）

## 适用情境

源端每次重组把当前 index 传给条目（isFirst/isLast、序号、首尾行形状、移动按钮可用态）；目标 ForEach/Repeat 以实例 id 或内容为键（不含位置），在 itemGenerator 中用闭包 index 计算这些值并作为子组件的构造参数。也包括源端点击或长按回调按适配器当前位置取数据（bindingAdapterPosition），目标行组件要反查自己位置的情形。

## 例外与边界

- ForEach 的键里本来就含位置时（没写 keyGenerator 用默认键 index + '__' + JSON.stringify(item)，或 itemGenerator 声明了 index 而 keyGenerator 没声明、框架会自动拼上 index），换位或增删会让位置变了的项重新生成，闭包 index 就是当前位置，已有写法不用按这条改。

## 原因

键不含位置时，换位或增删后同键的项被复用、不重跑生成函数，闭包 index 和由它传入的 @Param 都停在旧位置；Compose 重组总按当前 index 重算，源端没有这个问题。来源中写者已读到“同键复用旧子组件、不重派 @Param”的说明，仍认为换位后闭包会随新 index 重建；修复期改用 Repeat 的 index 后上移仍然无效，按当前位置求值后才正确。 按对象身份 indexOf 求当前位置不可靠：列表整表重建为新对象而键不变时，复用行闭包里的 item 已不在新数组中；行数据是状态管理观察的对象时（如 @Observed 实例经 @ObjectLink 传给行组件），数组元素没有重建或替换，indexOf(this.row) 实测也得 -1。

## 做法

1. 位置相关值由依赖当前数组的表达式在渲染时求出：按唯一 id 在当前数组 findIndex(x => x.id === item.id)（不用对象身份 indexOf），或在赋数组时把位置写进行模型（条数大时用后者，不让每行扫整表；键不含位置时，ForEach 和没开 virtualScroll 的 Repeat 里同键子组件仍绑定旧对象，位置要原地写在行对象的被观察字段上，如 @Observed 配 @ObjectLink 或 @ObservedV2 配 @Trace，只换入带新位置的新对象传不到子组件）；不把生成函数参数里的 index 固化进子组件参数或行样式。

## 可选检查

- 换位、插入或删除后，核对首尾两项的上移/下移可用态与首尾圆角

来源支持：3 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-36f0b5f441f81e98f6c6](../../../store/cases/case-36f0b5f441f81e98f6c6/1ab0ca4b9b7e51e745ba91f994906a3aad3c5358a974c55ccc29e71771415978.json) · 结论：diagnosis, recommendation:3
  卡片版本：`1ab0ca4b9b7e51e745ba91f994906a3aad3c5358a974c55ccc29e71771415978`
- [case-746bb8fab046be7fe43e](../../../store/cases/case-746bb8fab046be7fe43e/115340fc89316b52b644718565080eb28d5c51ff60289a26a2792f743e8746bb.json) · 结论：recommendation:5
  卡片版本：`115340fc89316b52b644718565080eb28d5c51ff60289a26a2792f743e8746bb`
- [case-c335d5335fc865e1818e](../../../store/cases/case-c335d5335fc865e1818e/b796fb3d7fa41203bf65e5a4f43edbd310ddbc79a9c1a067a77010f3f86ed553.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`b796fb3d7fa41203bf65e5a4f43edbd310ddbc79a9c1a067a77010f3f86ed553`
