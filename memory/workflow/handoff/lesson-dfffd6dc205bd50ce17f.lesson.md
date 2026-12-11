# 重排工具栏或复用有旧回调的入口时，按控件身份重接实际动作、参数和热区

ID：`lesson-dfffd6dc205bd50ce17f` · 版本：8

[本主题](index.md)

## 何时使用

源或契约列出按钮各自的面板、页、初始选项或回填。目标替换工具栏文字或图标后仍沿用槽位回调，补了目的页内部逻辑却漏掉原入口，或出现两个按钮同跳、旧分支没有入口。也适用于遮罩无人打开、只画列表行、点击扩大到父级或接活空处理器。

## 适用情境

用于写入、消费前向引用并实现对应触发。实际控件、回调及 ViewModel 副作用消费方共同决定触发条件、参数、页面或弹层去向。重用已有 builder 时，按每个控件的实际身份和可见状态确定它的处理器，写到具体入口和结果接收点。

## 例外与边界

- 输入随安装包、用户状态或服务结果变化时交接提供方、参数与读取时机。
- 源缺测量边界或设备数据时登记缺项、负责人和闭合时机。已有等效接线时直接验收。
- 已获明确产品批准的改动按批准行为与热区执行。只有目标注释或规格集成点、而无行为变更批准时，以完整源回调为准。框架还会从控件默认逻辑处理点击时一并保留其结果。

## 原因

快照只能说明已经绘制的内容，可见状态也只控制是否出现，实际监听和下游消费者决定点击热区、参数、结果及跳转。重排后沿用槽位回调会跳错页或留下无入口的面板，扩大子控件热区、接活空回调或跳过源数据变换也会改变用户可点、可见的内容。

## 做法

1. 工具栏换图、重排、插项或沿用旧 builder 时，按按钮身份逐项重接独立目的页、同面板不同初始项或直接动作，核实际参数，回填列表还要从 adapter 点击及 RecyclerView.addOnItemTouchListener 取得条目值和接收字段。沿规格导航边和源的 Modifier.clickable、android:onClick、DataBinding、setOnClickListener 读完整回调、委托和框架默认行为，登记独立子按钮和父盒各自的热区，卡片开层与内部关闭分别接线，空回调且无默认动作时记为无业务动作。
2. 合成清单缺项时补齐点击和导航关系，目标未明时标未知，只看到目录、摘要或压缩记录时回读本页规格和实际源调用。固定值及变换写入对应标记，已确定且本阶段能做的计算直接实现，包括先前因整页置信度推迟的已知规则。
3. 宿主操作待接时写字段来源、变换和成功后去向。源复制草稿时交接实际草稿字段及排序后的子项，持久名称按实际读取及本地化格式处理，需新记录时交接父子 ID 重置、插入后关联与成功后栈重建。
4. 接手外链、固定值和宿主操作时，从标记回到实际控件、回调体、原调用或验收，闭合参数、变换及去向。材料缺失或矛盾交归口方，依赖宿主或后续渲染的计算在同一标记写消费点、剩余工作和应显示的错误态。
5. 把 onClick 留在真正持有动作的节点，保留源条件和非导航动作，误接到父行的监听移回子控件，仅由空或注释处理器推出的接线移除，页内层由实际触发写 @Local 等显隐和初始选项，关闭时复位，ForEach 回填写该项业务值到真实输入状态。独立页用已登记 url 的 Router.pushUrl 和 params，或宿主 NavPathStack.pushPathByName(registeredRoute, param)，实际 NavDestination 在 onReady 取栈，直嵌内容用宿主传栈或回调，按契约传实体、选中项和入口类型并取回选中结果。
6. 处理器本阶段无法完成时，在实际触发控件的 `.onClick` 使用点按项目 `FWD-REF` 登记触发源、去向、参数和 `resolve_by`，由接手方接到可见状态写入、打开弹层的方法或真实路由。对照规格逐边闭合，缺控件、只有关闭回调、空回调或只有注释时登记未接通。
7. 源条目数据只从本地种子调用 shuffled() 时，在当前组件初始化或原触发发生时复制种子，用 Fisher–Yates 生成随机顺序后渲染，重复渲染沿用这一轮结果。确实依赖尚未可用的跨页或网络状态时才按第 6 步移交。

## 可选检查

- 自己写脚本对照本次规格导航边、源处理器和目标点击入口，只看缺控件、空回调、可见状态只有关闭没有开启路径、或既无导航调用又无前向引用的项。逐个点父容器与内嵌按钮，并核固定参数、计算结果、新数据和返回位置。
- 列表走真实点击，核回填项就是所点条目的内容。源要求打乱时核数据无丢项且不改原种子，交付核对过滤纯注释命中。
- 同一行分别点实际子热区、其余区域与相邻行。源中无业务动作的入口按原结果核验。
- 自己写脚本列本次工具栏每个资源或标签的 onClick 去向、初始选项与参数，只看意外同跳、无入口的分支和契约差异。点每个受影响按钮并核返回后的选中项。

来源支持：14 张卡 · 7 次迁移 · 7 个应用

## 来源（按需复核）

- [case-2f11f734c53d33bee770](../../../store/cases/case-2f11f734c53d33bee770/df8821d7d8f96d34ab58ab850b2ead61a6460456ffb80a548e22d0421a5c0f15.json) · 结论：diagnosis, recommendation:3
  卡片版本：`df8821d7d8f96d34ab58ab850b2ead61a6460456ffb80a548e22d0421a5c0f15`
- [case-37a2c6aacb67d1fc0aee](../../../store/cases/case-37a2c6aacb67d1fc0aee/528d09b041c06639c78c05521087576cda7b79594f84cb4fcc278d8c2c62a75b.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`528d09b041c06639c78c05521087576cda7b79594f84cb4fcc278d8c2c62a75b`
- [case-470d704a6ec794b4c3c9](../../../store/cases/case-470d704a6ec794b4c3c9/e7b22c984628feae31f593f0a2b3ecb03c60fc956620aa16dc545800bc3c3def.json) · 结论：diagnosis, recommendation:1, recommendation:4
  卡片版本：`e7b22c984628feae31f593f0a2b3ecb03c60fc956620aa16dc545800bc3c3def`
- [case-50cc2b614e68dc07e36c](../../../store/cases/case-50cc2b614e68dc07e36c/d571d2c8bfdce5b56765827803c7351a7294deb20c95a198e96a93c60e366631.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`d571d2c8bfdce5b56765827803c7351a7294deb20c95a198e96a93c60e366631`
- [case-66f3c1649b7b5c4f38b5](../../../store/cases/case-66f3c1649b7b5c4f38b5/686410a72e498ff1fb1d9233686e5ebc690a444c3056d62bc78d50dbcb257140.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`686410a72e498ff1fb1d9233686e5ebc690a444c3056d62bc78d50dbcb257140`
- [case-77e4e8b4e16c3fc8e030](../../../store/cases/case-77e4e8b4e16c3fc8e030/de5d2060d2228797992daa36c3c487459c5ec7e968bdca7f1d06ed589e393635.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`de5d2060d2228797992daa36c3c487459c5ec7e968bdca7f1d06ed589e393635`
- [case-784ba4ab52f98f7156b6](../../../store/cases/case-784ba4ab52f98f7156b6/4dadc2a29166ec34c2d95e895727d71c2b35c547fb4a45b745dabb5e89d47ed5.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`4dadc2a29166ec34c2d95e895727d71c2b35c547fb4a45b745dabb5e89d47ed5`
- [case-8128c57ee5fb2e4f49d1](../../../store/cases/case-8128c57ee5fb2e4f49d1/d0184e877064d037eceb8bc968cb0949b5d0bffb239f02ec1d1a93bf7a391713.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`d0184e877064d037eceb8bc968cb0949b5d0bffb239f02ec1d1a93bf7a391713`
- [case-8f78074db5808aa23638](../../../store/cases/case-8f78074db5808aa23638/b3b6cde3990bb317b9ab43ba04abccd05baf1f5541c2c9e770a36df00b18dd13.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`b3b6cde3990bb317b9ab43ba04abccd05baf1f5541c2c9e770a36df00b18dd13`
- [case-a732e742bcad3963e050](../../../store/cases/case-a732e742bcad3963e050/ec506907aefacd595d06e1f947d31b7d11fe5e9de5d1de7a789a6e2e9ff9296f.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`ec506907aefacd595d06e1f947d31b7d11fe5e9de5d1de7a789a6e2e9ff9296f`
- [case-be539ffd7751410d8ad6](../../../store/cases/case-be539ffd7751410d8ad6/3a857fbf25d8cfb92ac87bc78117796295be5d80f42d7b01f077b06692c136e0.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`3a857fbf25d8cfb92ac87bc78117796295be5d80f42d7b01f077b06692c136e0`
- [case-db22477c416cef2ebedd](../../../store/cases/case-db22477c416cef2ebedd/00f2a9ff0b5ac11afc37e53f0f2376f464653a81d0174b2e9cb14c8824817fec.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`00f2a9ff0b5ac11afc37e53f0f2376f464653a81d0174b2e9cb14c8824817fec`
- [case-e364fc4ed310fa72992c](../../../store/cases/case-e364fc4ed310fa72992c/2b4a4e92f4bcdcd4672326d483f8ad02c9f7ab2e80432ffdf3280f4ed19f2cbb.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`2b4a4e92f4bcdcd4672326d483f8ad02c9f7ab2e80432ffdf3280f4ed19f2cbb`
- [case-ef4b9ae3acaea9323135](../../../store/cases/case-ef4b9ae3acaea9323135/224b39c5df19751e0b18f8c6328b47d00202ad917de1149b4faf5dde5c73fe9d.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`224b39c5df19751e0b18f8c6328b47d00202ad917de1149b4faf5dde5c73fe9d`
