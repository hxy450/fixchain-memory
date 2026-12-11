# 列表重排跨异步快照或复用行时，用稳定身份定位现表并传可观察条目

ID：`lesson-e4a130af5f6adde85825` · 版本：12

[本主题](index.md)

## 何时使用

源列表重绑、整表重建或 Compose 换快照、重排行、移动无键尾项。目标在同键条目闭包用 indexOf(row) 或生成时 index，或同键行接了旧实例，常驻尾项保留输入，或 Repeat 只拆传 ri.item、ri.index。稳定 Swiper 复合键、LazyForEach 换 Repeat、@Monitor 漏数组写入以及源清空逐行 addView、目标嵌套 ForEach 用显示文本或变化内容作键时也适用。 源连续拖动每次取两行的当前适配器位置，目标按异步发布的页面快照算下标、模型已可重排时也适用。

## 适用情境

用于 ArkUI V2（API 12 起）的列表、网格、分页和数组监听。确定源项身份、该行是否应重建和当前渲染依赖。 同时用于连续手势从页面向模型送移动命令和 Repeat 虚拟滚动的行渲染。

## 例外与边界

- 同键下同一可观察实例或现有传递已送入最新数据、索引与动作时沿用。 位置命令的两端始终来自模型即将修改的同一现表时沿用。
- 数组监听已覆盖实际变化时沿用，例如只消费条数并监听 length。

## 原因

键决定节点身份，观察链决定同键节点收到的值。ForEach 同键复用时，条目生成器和事件闭包会持有旧实例或下标。同一 ID 换成新对象后按引用定位会失配，取负索引会让点按出错。Repeat 包装能更新 item 和 index，拆成普通值后可能失去观察。源按位置销毁的局部输入若迁成常驻节点，保存后会残留。@Monitor 比较监听路径的值，原地修改可保留数组引用。 模型先修改顺序而页面还用旧快照时，下一条位置命令会命中另一行。

## 做法

1. 沿源写入到渲染，给每处选择身份。换实例或整体替换且允许重建用变化键，需要保留项状态用稳定键和观察。看到无键项随位置重建、同键闭包捕获旧实例或初始下标、Repeat 拆值时分别接第 3、4、5 步。 页面跨异步快照发送连续移动的两个下标时走第 4 步。
2. 允许重建的 Repeat、ForEach 以稳定 ID 加实例序号、完整渲染及事件所需字段或递增行版本形成唯一键，WeakMap 可给同一实例稳定编号。源 removeAllViews 后逐项 addView 时按成功结果递增整批代次，父键含组位置、子键再含项位置且本轮稳定。LazyForEach 由 IDataSource 的 listener 发 onDataChange(index) 或 onDataReloaded()，短列表且无需懒加载可用 ForEach。
3. Compose 无 key 的 LazyColumn 或 LazyRow 项以位置为身份，源移动后应丢弃普通 remember 时，在 ArkUI 给这一独立项加随其槽位变化的键，例如尾部输入项按前置条数生成单项 ForEach 键。源显式稳定键且应保留输入时保持行身份。
4. 重载会换实例或重排时，在规格注明当前行定位。稳定键 ForEach 的点击、长按等闭包捕获稳定唯一标识，执行时用当前数组 findIndex，命中后以当前行和位置分发，缺项按源失效分支结束。渲染位置标志、形状和文案也从可观察现表按标识求位置；只需不变的行字段时直接使用它，仅在同一对象实例始终存活且只出现一次时可用 indexOf 并守卫未命中。 连续移动命令传被移动项和目标项的稳定 ID。模型每次在当前分组数组重定位两端，两端仍合法才执行移动及原有持久化规则。
5. Repeat.each 通过 @Builder 或 V2 @Param 转交时传完整 RepeatItem，在实际渲染和交互读取 ri.item、ri.index。已用 API 20 起的 Binding 通道时在 Builder 读 value。父侧构建表达式也可直接读取包装字段以建立观察。 List、WaterFlow 的虚拟行同样在 Builder 内解包。
6. 要保留行或页实例时，以稳定键复用同一个 @ObservedV2 实例，原地改实际渲染读取的 @Trace，@Param 可传该实例或从父侧构建表达式传可观察字段。@Monitor 需收到整表快照时，出入队和等长替换赋新引用，只消费数量时监听可观察数组的 length。

## 可选检查

- 用同 ID 新实例、一次换位、尾项保存、重复文本和两轮整组重算核相应行为。对当前改动用脚本列静态位置或 Repeat 拆值、只看命中，再核虚拟滚动两个非空数据段和稳定分页。
- 同 ID 全表重建后，从子页返回分别点需要位置、只用稳定字段及没有外部文件名的行，核唯一标识能区分各类行并走正确分支。
- 用父项、两子项和末行连发两次移动，发布回执前核只移动该 ID、两子项仍归原父项，再读持久顺序。

来源支持：13 张卡 · 12 次迁移 · 12 个应用

## 来源（按需复核）

- [case-0f6a415a98c875e01440](../../../store/cases/case-0f6a415a98c875e01440/8aa1cd7c8698eae3a44805f047c5c331bc35c4e910ed583dd82877129d9f8a2f.json) · 结论：diagnosis, recommendation:1
  卡片版本：`8aa1cd7c8698eae3a44805f047c5c331bc35c4e910ed583dd82877129d9f8a2f`
- [case-111938fe29ef60a85353](../../../store/cases/case-111938fe29ef60a85353/99b55b1e114ddf6a601e7bd8db1638148e85285e29826ff74cc457f50739b5e0.json) · 结论：diagnosis, recommendation:2
  卡片版本：`99b55b1e114ddf6a601e7bd8db1638148e85285e29826ff74cc457f50739b5e0`
- [case-3045f4019d7d543e18ca](../../../store/cases/case-3045f4019d7d543e18ca/c70e115876997fe84358e56664eb1d94839a3eaa89da89d4b73b2c4e1a132451.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`c70e115876997fe84358e56664eb1d94839a3eaa89da89d4b73b2c4e1a132451`
- [case-36f0b5f441f81e98f6c6](../../../store/cases/case-36f0b5f441f81e98f6c6/6e2b86cc0863dd4232f59587c36db65173759de237ec7ebf70bc99eac7b8cc1f.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`6e2b86cc0863dd4232f59587c36db65173759de237ec7ebf70bc99eac7b8cc1f`
- [case-5184da257133ebcc7073](../../../store/cases/case-5184da257133ebcc7073/fed0f7aa28d6ee296719c0490ea8a5ff6c8212ba348c192ba1d653410ad7b9a9.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`fed0f7aa28d6ee296719c0490ea8a5ff6c8212ba348c192ba1d653410ad7b9a9`
- [case-69d294e4afbc31f4ab87](../../../store/cases/case-69d294e4afbc31f4ab87/482f975670aa8a524ba4731d49a54edcd885b84ce6161a9413dadfa75baff5db.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`482f975670aa8a524ba4731d49a54edcd885b84ce6161a9413dadfa75baff5db`
- [case-746bb8fab046be7fe43e](../../../store/cases/case-746bb8fab046be7fe43e/ed7f4051e6d4742dbfd6f6dcd6a8047e202656c3a05d028ba230fc3217dffea4.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`ed7f4051e6d4742dbfd6f6dcd6a8047e202656c3a05d028ba230fc3217dffea4`
- [case-74bcab538b062ee7cac8](../../../store/cases/case-74bcab538b062ee7cac8/b08ad9aa1c7b953bf8cb52b98ed3769cfb39ff95071e66a7245cfb7b0e47101f.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`b08ad9aa1c7b953bf8cb52b98ed3769cfb39ff95071e66a7245cfb7b0e47101f`
- [case-abb7e83c7f51d899353f](../../../store/cases/case-abb7e83c7f51d899353f/a48b08d962ec14a6e5c7f2c0e9c2aa18d06596259f13d989875ff2f404f33214.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`a48b08d962ec14a6e5c7f2c0e9c2aa18d06596259f13d989875ff2f404f33214`
- [case-b0c0f14a07fefbd87d63](../../../store/cases/case-b0c0f14a07fefbd87d63/062128bbb9142f6226678dcce11c36b96b76244588e2d4a2080c8a72c4036043.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`062128bbb9142f6226678dcce11c36b96b76244588e2d4a2080c8a72c4036043`
- [case-c1c7d598a9076a276e6a](../../../store/cases/case-c1c7d598a9076a276e6a/e08fcecfcb0ba66ded65b06bfca4e2fae61130f9835525a62f6e684c11cec824.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`e08fcecfcb0ba66ded65b06bfca4e2fae61130f9835525a62f6e684c11cec824`
- [case-ef3f002672e7158de02c](../../../store/cases/case-ef3f002672e7158de02c/fe8d555431fa5932bbbfd1d854c43b4e78ac0454237c0c0486b8e3bfb317c2c2.json) · 结论：diagnosis, recommendation:3
  卡片版本：`fe8d555431fa5932bbbfd1d854c43b4e78ac0454237c0c0486b8e3bfb317c2c2`
- [case-f0d54908359aa5c3113a](../../../store/cases/case-f0d54908359aa5c3113a/1cd9ebda48acd79e9b4f722e8473c6560b97331e7a8acb44e8b50d903ef4afe8.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`1cd9ebda48acd79e9b4f722e8473c6560b97331e7a8acb44e8b50d903ef4afe8`
