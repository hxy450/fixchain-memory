# 列表条目以新对象替换或整表重建时，ForEach/Repeat 键要包含会变且需要显示的字段；要稳定键就改为可观察实例原位更新

ID：`lesson-2e636699fa65aefd63f0` · 版本：18

[本主题](index.md)

## 何时使用

功能实现与页面接线阶段，为可编辑或会重新拉取的列表选定条目更新方式与 ForEach 键时；为消除重建抖动而稳定 ForEach/Repeat 的键时

## 适用情境

列表条目编辑（如改名）后以保留 id 的新对象替换，或操作成功后重新请求列表并整表 setList（id 不变、计数等字段变化）；ArkUI 用 ForEach 渲染，并把条目字段作为子组件的 @Param 传入；源端是 Compose 不设 key 的 forEach 加不可变 copy，或 RecyclerView 整表刷新。也包括分页或 Swiper 的页模型是普通 interface，键原先拼入请求状态与数据导致每次加载都销毁重建（抖动），修复者准备把键缩成只含页标识。也包括 RecyclerView 的 remove+add+notifyItemChanged 被迁成 arr[pos] = 新实例、splice 或整表赋值，行内显示取自条目可变字段（下载态、播放态），注释以“@Trace 字段级刷新”代替键检查。也包括源端 removeAllViews 后逐项 inflate 的结果区改成嵌套 ForEach，键只用显示内容拼接（内容可能完全相同，如多个全零数据块），条目是普通 class，每次计算整体重建。也包括源端 DiffUtil 的 areContentsTheSame 或 equals 忽略一部分字段（收藏、备注、下次日期等），点击和长按回调经 getItem(position) 取当前对象，目标用只含 id 的键复用行对象、只在相等判断为假时写入新数据。

## 例外与边界

- 更新方式是对 @ObservedV2 条目的 @Trace 字段原地赋值，子组件绑定的仍是同一对象，此时可保留只含 id 的键；已有代码是这种写法时，不为套用本条把原位写入改成不可变替换，也不删掉原位 @Trace 写法而不在键里补可变字段
- 行组件里有自己的 @Local 状态（展开、输入中的文字、动画进度）或重建会抖动时，不把高频变化的字段并入键：用 ForEach 时，键一变整行按新组件重建，这些行内状态回到初值；用 Repeat 时，全量模式下同一次更新里有被删的键，新键就按先进后出接手被删键的旧节点（不新建，只更新 item 和 index），这些行内状态不重新初始化、留着那个旧节点上的值（可能是别的行留下的），没有可接手的旧节点时才新建、回到初值，懒加载模式默认也从空闲节点缓存池取旧节点复用、同样留着旧值；这类列表改用做法第 4 步的原位更新

## 原因

ForEach 键值不变时复用已有子组件、不再执行条目构建，子组件拿不到替换后的新对象，界面停在旧值；Compose 不设 key 的 forEach 与 RecyclerView 整表刷新每次都拿到新值，所以源端没有这个问题。来源两例：改名后反馈与持久化都已更新，卡片仍显示旧名，只含 id 的键由早期页面写入、重建时被沿用，写码者读到的状态参考只讲“替换实例会触发刷新”；另一应用里弹层列表的键只含下标、id 与类型标志，写者认为“整表重载”即会重渲染，添加成功后计数停在旧值，而它读到的陷阱清单已写明同 id 新值重建时键须含可变字段。另一应用为消除翻页抖动把键缩成只含查询键，页模型仍是普通对象、异步结果以新对象替换，已创建的页节点再也收不到数据，各视图都显示为空；改成 @ObservedV2/@Trace 并原位更新才显示，后来又被改回不可变替换而再次无数据。@Trace 只追踪同一实例上的属性写入，不能代替键变化。只由显示内容拼出的键在内容重复时互相冲突，ForEach 只渲染其中一个；整体重建时内容相同的旧行又会被复用。同键复用时，条目生成函数里的事件闭包（onClick 等）捕获的行对象同样停在旧实例：整表重建为新对象后，闭包里按对象身份 indexOf 当前数组得 -1。键只含下标与分类属性、不含条目身份时，显示子集随宽度或方向变化会复用错位的子节点。 源端相等判断忽略某些字段只表示画面不重绑，getItem 返回的仍是新对象；目标拿它决定要不要换数据，点击与长按就读到旧值，还可能随保存写回。

## 做法

1. 先定更新方式：替换对象或整表重建就把会变且显示的字段并入键，如 `${item.id}:${item.name}:${item.count}`；改为给 @Trace 字段原地赋值则可保留 id 键。原位更新无条件把新条目的全部字段写进旧实例，含不显示、只被点击或长按读取的字段；源端的 equals、areContentsTheSame 只用来决定播不播变化动画。用 Repeat 时键变化不一定新建节点：全量模式下同一次更新里有被删的键时，新键按先进后出复用这些被删键的旧节点并换上新 item，没有可复用的才新建；懒加载模式默认从空闲节点缓存池取节点复用（API 18 起可用 VirtualScrollOptions 的 reusable: false 关掉）。不论哪种模式，each 里交给 @Builder 的都要是完整 RepeatItem；按值传 ri.item 时，被复用的节点换了键也不刷新。
2. 写键前列出条目内所有展示字段，并查源端的刷新方式（替换对象、重新请求后 setList），不把“整表重载”当作会重渲染的依据；嵌套 ForEach 时，外层条目的展示字段包括内层子项显示的可变字段（子项名称、图标、计数）：外层项按旧键复用时不再执行该项构建，内层 ForEach 拿不到新数组，内层键含该字段也不起作用。
3. 对每个修改动作核一遍：动作 → 数组元素是否换成新对象 → ForEach 键是否变化 → 子组件 @Param 与条目事件闭包（onClick 等）捕获的是哪个对象，确认新值能到达条目界面；闭包里要定位当前行时，按行内唯一字段在当前数组里 findIndex，不用对象身份 indexOf，也不用生成时的 index；键至少包含条目身份（id、资源 id 或命令标识），不只用下标加分类属性；页面交付自检对每个 ForEach 都做这一核对。
4. 为消除抖动稳定键时，同步把条目或页模型改为 @ObservedV2 类、需要显示的字段标 @Trace 并原位赋值，@Builder 与子组件 @Param 链传可观察实例或完整 RepeatItem；在测试断言或注释中写明该实例禁止整体替换。
5. 键要随新实例变化时也可追加实例分量（如按 WeakMap 记录的实例序号）：新实例得到新键而重建该行，同实例 @Trace 原地变更时键不变；接线时把数组元素替换写成新实例的同时核对该列表的键。
6. 条目内容可能重复时，键包含本次结果中的位置标识（如分组号加序号），再按需加内容字段；结果每次整体重建且条目是普通 class 时，给每次计算分配代次前缀写入键，确保旧行不被复用。

## 可选检查

- 行内状态（如下载完成后的按钮）在设备上不刷新时，检索写入新对象而键不含实例分量的列表

来源支持：19 张卡 · 16 次迁移 · 16 个应用

## 来源（按需复核）

- [case-111938fe29ef60a85353](../../../store/cases/case-111938fe29ef60a85353/3ff34e1754f30d26971bd991cc76922f38b19d6c008f7538df8e92c174d0f2d9.json) · 结论：recommendation:2
  卡片版本：`3ff34e1754f30d26971bd991cc76922f38b19d6c008f7538df8e92c174d0f2d9`
- [case-1929f268f532b0b9653e](../../../store/cases/case-1929f268f532b0b9653e/9523e9d22a43c457ed47feadfdf2668681e6d8708ac448d38642820bf691562b.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`9523e9d22a43c457ed47feadfdf2668681e6d8708ac448d38642820bf691562b`
- [case-3045f4019d7d543e18ca](../../../store/cases/case-3045f4019d7d543e18ca/2d96e8e412fe7051eadf2b0ba2655ebed61ff4e00228f5b46ae371d6f3dbc89c.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`2d96e8e412fe7051eadf2b0ba2655ebed61ff4e00228f5b46ae371d6f3dbc89c`
- [case-46750276928d375cf178](../../../store/cases/case-46750276928d375cf178/a7765a890548a14e63417488e2de046a7184835160f5756d207fa393ecde38e8.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`a7765a890548a14e63417488e2de046a7184835160f5756d207fa393ecde38e8`
- [case-5184da257133ebcc7073](../../../store/cases/case-5184da257133ebcc7073/20baa2487caa323220016f369a11da37593027c3a2e17ce4b261ee9af384c9de.json) · 结论：diagnosis, recommendation:2
  卡片版本：`20baa2487caa323220016f369a11da37593027c3a2e17ce4b261ee9af384c9de`
- [case-6418f6a96737d8a1ecd5](../../../store/cases/case-6418f6a96737d8a1ecd5/9aa7824d2564e01aaefe6b496c6319fef0980a2202a2b1b9b121a61d970379bf.json) · 结论：diagnosis, recommendation:1
  卡片版本：`9aa7824d2564e01aaefe6b496c6319fef0980a2202a2b1b9b121a61d970379bf`
- [case-6433641424658e7834fe](../../../store/cases/case-6433641424658e7834fe/0fe610cf07ec7435d0412ef3e4bc90af6804fa37d9af534ac2368a156a84d3dd.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`0fe610cf07ec7435d0412ef3e4bc90af6804fa37d9af534ac2368a156a84d3dd`
- [case-64e08dc7b17774a33dd4](../../../store/cases/case-64e08dc7b17774a33dd4/6e610b2eb35617faa0140338ed6290d0635a7df6bad5e45211635f856ddcac42.json) · 结论：diagnosis, recommendation:1
  卡片版本：`6e610b2eb35617faa0140338ed6290d0635a7df6bad5e45211635f856ddcac42`
- [case-69d294e4afbc31f4ab87](../../../store/cases/case-69d294e4afbc31f4ab87/b426bf289b3ab29edf8e3b1bbd9bbceff3b4226f8ffc9a32916a25b48a9e31c3.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`b426bf289b3ab29edf8e3b1bbd9bbceff3b4226f8ffc9a32916a25b48a9e31c3`
- [case-746bb8fab046be7fe43e](../../../store/cases/case-746bb8fab046be7fe43e/115340fc89316b52b644718565080eb28d5c51ff60289a26a2792f743e8746bb.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`115340fc89316b52b644718565080eb28d5c51ff60289a26a2792f743e8746bb`
- [case-74bcab538b062ee7cac8](../../../store/cases/case-74bcab538b062ee7cac8/d7d05a91de07d20bd578b3660b24a1bb63550c903f045058d9f06bbfa5c8f253.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`d7d05a91de07d20bd578b3660b24a1bb63550c903f045058d9f06bbfa5c8f253`
- [case-77299b75ecf51c51d679](../../../store/cases/case-77299b75ecf51c51d679/3088e745d9ac16495581074218bd68a4e99a785bba6c38f5311d595dfe39b3d5.json) · 结论：diagnosis, recommendation:1
  卡片版本：`3088e745d9ac16495581074218bd68a4e99a785bba6c38f5311d595dfe39b3d5`
- [case-83070f20021bd22506a1](../../../store/cases/case-83070f20021bd22506a1/7c1663f93b857c4752dc1178fdf643e395ca82a49ea230002d3d2efa8509b489.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`7c1663f93b857c4752dc1178fdf643e395ca82a49ea230002d3d2efa8509b489`
- [case-9adfb3721aa4cd0a2409](../../../store/cases/case-9adfb3721aa4cd0a2409/f22911cb4b171eba34da08fee8e845bf76ca9bfc4b8dba058b0616fc6f486492.json) · 结论：diagnosis, recommendation:2
  卡片版本：`f22911cb4b171eba34da08fee8e845bf76ca9bfc4b8dba058b0616fc6f486492`
- [case-b0c0f14a07fefbd87d63](../../../store/cases/case-b0c0f14a07fefbd87d63/935e29eb5a5f968ed0a52a8342835ef263d331f795e6b75b0b0de26d626da27a.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`935e29eb5a5f968ed0a52a8342835ef263d331f795e6b75b0b0de26d626da27a`
- [case-c1c7d598a9076a276e6a](../../../store/cases/case-c1c7d598a9076a276e6a/4c06692967d5857f34aed40d4832377ac1b401fc6009b9a306a1bcdcddc13dfd.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`4c06692967d5857f34aed40d4832377ac1b401fc6009b9a306a1bcdcddc13dfd`
- [case-db3da49c14f06085f3b8](../../../store/cases/case-db3da49c14f06085f3b8/9afba6e1951c3a25c91ed01b6e3b22db167ff9be7e39ff87e19f54ec07fa554f.json) · 结论：recommendation:4
  卡片版本：`9afba6e1951c3a25c91ed01b6e3b22db167ff9be7e39ff87e19f54ec07fa554f`
- [case-ef3f002672e7158de02c](../../../store/cases/case-ef3f002672e7158de02c/ea401aa44e90bd13ccf081ab4ef1b77835d723c1516013938794bd0d9fcbeaee.json) · 结论：recommendation:3
  卡片版本：`ea401aa44e90bd13ccf081ab4ef1b77835d723c1516013938794bd0d9fcbeaee`
- [case-f0d54908359aa5c3113a](../../../store/cases/case-f0d54908359aa5c3113a/4429df77e37b199b0cd9c46929fd4b8a169bf1c2e455c82053c0c0ac38aa4fd5.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`4429df77e37b199b0cd9c46929fd4b8a169bf1c2e455c82053c0c0ac38aa4fd5`
