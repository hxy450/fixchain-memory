# 跨页传参或回传结果时，接收端用 instanceof 就共用导出类，并对齐实际字段与入口

ID：`lesson-435a6b854543a3eaa8ad` · 版本：15

[本主题](index.md)

## 何时使用

目标页的 `onReady` 用 `instanceof` 读跨页对象，发送方留着同形局部类，或路由前向项只确认注册名与字段就准备关闭时适用。 源壳转发 pathname 与 search，各目的页读取自己的 query 键，目标分发只给示例路由构造参数、其余推空对象时适用。源保存或导出成功后打开结果页，目标成功分支只写 Store。源用 extra、arguments、路径参数或宿主输入决定内容、可见动作或下一跳，目标只传 ID、字段有声明无读取、只登记深链或用无参 Builder 时适用。用未导出类的 instanceof 判来源、用默认类别或把非空编号当成固定类别、仅凭发送端布尔值增设首屏动作也适用。目标把完整对象当 ID 或预览地址、只做选择页跳转却无结果回填，或专页收到空会话时同样适用。 将 JSON 数据交给 instanceof DTO，或子页裸 pop() 而来源页只在 onPop 取共享槽时也适用。

## 适用情境

用于制定和落实真实页面的收发契约，覆盖 Router、Stage Navigation、已有路由封装、Tabs 或父容器直接构造子页，以及已加载对象、队列、专页会话和选择结果在页面之间的交接。

## 例外与边界

- 参数用于选择不同注册页时先选固定注册名再传值。固定值、可选值、空 ID 和零 ID 依入口契约处理。
- 实际参数类、字段读取、回调、队列、当前项时机、播放与可见动作都已等效时沿用。与页面输入无关的操作继续由原归属方处理。
- 既有入口明确构造目标类的子类，实例已通过该守卫且字段读取等效时，沿用原继承关系。
- 字段只在源发送端出现、接收页及其委托链均无消费者时，可兼容透传。首屏和点击沿用源已有分支。

## 原因

更新共享结果只改变数据，用户还会停在原页，页面注册和参数声明也只提供落点与字段名。接收方实际读到的当次载荷决定首屏、动作和下一跳，缺来源会丢失继续操作，错误默认值会把分类当成全局、显示旧详情或误弹提示。混用对象、编号和预览会请求错记录，漏掉真实回调或会话会使选择无法写回或专页无法进入。 `instanceof` 沿对象的原型链匹配类。登记名、同名字段和 `as` 断言都不能让两个独立定义的类匹配，页面可能进入加载错误或跳过预填，缺错误分支时还会发出无效编号。仅写共享槽不产生栈结果，来源页可能永远读不到更改。 壳收到完整 URI 后若为目的页推送空载荷，参数类型判断会跳过，页面预填会为空或出现无效值。

## 做法

1. 目的页用 `instanceof` 接参时，从 `pushPathByName`、`replacePathByName` 或 `NavPathInfo.param` 追到实际构造，再与目的页 `onReady` 的类符号和读取字段配对。碰到同形局部类或只核注册名的 `FWD-REF`，按第 5 步接通后再关闭。 源壳传 pathname 与 search 时，逐个配对实际路由名、源页读取的 query 键、目标 onReady 或 Builder 的参数类型及预填分支。用无参对象或同形类统一推送时，按第 5 步恢复每页契约。 遇到源要传参数、返回结果，或目标只写 Store、同形类不命中、裸 pop 而只在 onPop 取值时，先配对 nav_graph、实际各发起方、成功出口和目的页读值。用 instanceof 时固定唯一类导出，走栈回调时把成功结果送到 pop(result)，共享槽型在复显或订阅中消费。规格逐入口列触发、目的地、参数提供方、键、类型、可空、缺省与无效分支、消费时机和回传，跨功能边与深链单列，并区分已安装实例、保存对象及缓存恢复顺序。仅见发送时核初建和新意图，无消费者就沿用入页动作。缺源码锚点时依登记源根定位，仍缺就保留已声明字段并登记缺哪个读写点。
2. 源成功分支保存对象后开页时，先按契约提交共享对象，再用已注册的目的地和现有栈完成一次跳转，例如已采用 HMRouter 的工程用现有 `HMRouterMgr.push` 去结果页，未达成功条件时沿源分支处理。按接收契约供给稳定 ID、当次来源、媒体类型及必需路径，路由只传 ID 时，由发起方在跳转前提交接收页能按本次进入读取的来源记录。结果页按源有效域读取实际来源和媒体条件，有效的 `0`、`false` 按实值保留。源只对某入口的照片开放继续编辑时，按同一守卫控制按钮显隐和编辑去向，视频、其他来源和缺值走各自源分支。
3. 入口形状不同时，用固定页路径或注册名加具名载荷统一构造、读取和出口，保留来源、预填与回传，接收方固定值可省略或传同值。把 JSON、详情 ID 和预览源拆开，既有单字符串入口按契约解码并校验类型，分别给详情和预览供值，保留恢复所需载荷，缺值走源回退。源通过 extra 或缓存交接已加载对象或列表时用具名参数或同实体共享来源，筛选过的播放队列在入栈前提交完整筛后列表、重算的选中位置及原自动播放开关，同时传有效 ID 和类型入栈。
4. 已有 Router 用登记的 url 和 params，API 10 起有 UIContext 时用 `getRouter().pushUrl({ url, params })`，组件直接取 UIContext 自 API 11 起可用。已有 `@ohos.router` 的 `pushUrl` 从 API 9 起在明确的 UI 上下文调用。新建的 `@Entry` 在 `aboutToAppear` 从同一路由 `getParams()` 应用源缺省和有效域后再初始化或请求，返回用同一 Router 的 `back()`，下一跳转发已经校验的必需字段。
5. Stage Navigation 用所属 `NavPathStack.pushPathByName(DEST, param)`。已有 `pushPath`、`replacePath` 时从 `NavPathInfo.param` 传同一载荷，已有 `replacePathByName` 时核对其 `param`。API 10 起由 `navDestination` 的 builder 映射真实目的页，API 12 起也可用已配置的系统路由表。API 11 起用 `NavDestination.onReady` 从 `context.pathInfo.param` 取值，仅 API 10 且采用自定义 builder 时由其 param 传下去。接收端用 `instanceof` 时，对非空且按契约应为对象的参数用 `as Object` 再判型，两端须解析到同一类定义。接收页可导出该类供发送方 import，若发送方已拥有正式类则由接收页导入，有导入环时两端从无页面依赖的共享模块导入。转换时如需用同形临时类，在 `FWD-REF` 记最终导出符号和源键名，收口时替换临时类并核接收端读取及实际值再关闭。允许普通对象时按明确字段、类型、源缺省和有效域读取，或显式构造统一参数类后传。源路径键（含分号矩阵参数）按实际读取名称传，显式 `false` 保留，缺键、错误类型和域外值先走源分支。壳按已登记 pathname 选路由，传同一次 URI 的 query 及该页的缺省规则，用 `instanceof` 的页由壳导入共用类构造，无 query 消费的页沿无参契约。源登录 SDK 随页面初始化时按源时序和批准方案接入，协议按钮沿原触发条件。
6. TabContent 或父容器直接承载的子页由实际宿主传值，包装 Builder 转交当前输入与回调，API 12 起 V2 组件用 `@Param` 接当前可观察值、用 `@Event` 接真实处理函数，必需值就绪后再请求。源按当前类别控制新增或元信息时，让显隐、点击守卫和行元信息都使用真实类别。只有源只分全局与具体项且查询约定全局规范为空 ID 时才按空值判定。
7. 源专页请求创建编辑会话时，由宿主建立真实会话并向 onReady 提供非空会话 ID，或由能读取绑定节点的宿主创建会话并完成下钻。源按工厂、实际类型或节点可拖动标志区分专用编辑和直接选择时按原分支分流，直接选择交接原裁剪和抠图入参。
8. 源用 `setResult` 时，Stage Navigation 在 API 11 起用 `pushPathByName(DEST, param, onPop)` 传对象并接收回传，目的页用 `pop(result)` 交付对象。源打开下一页并结束本页时传选中对象，用 API 11 起同栈 `replacePathByName` 或效果相同的先出后入。源选择器走回调时以具名结果回调或实际 `onPop` 回填当前编辑状态和预览，取消保留旧值。FWD-REF 写明触发、参数和去向，加载、确认或回传的任一端无权补齐时记实际消费者和未接通项，真实出口接通后才关闭。 栈回调从 PopInfo.result 取载荷，所有成功出口传入消费者认的实际实例，使用 `pushPath` 的 NavPathInfo.onPop 同样需在 `pop`、`popToName` 或 `popToIndex` 提供 result 才触发。共享槽加裸 pop() 时在来源 NavDestination.onShown 或已接的通知中消费，双路径使用同一个一次性消费入口，并保留原有其他订阅的独立副作用。

## 可选检查

- 对本次路由及内嵌构造写脚本，只看未登记、少传必需值、错误默认和只更新 Store 的成功出口。分别触发受影响的成功与非成功分支及不同来源、模式和缺省入口，核实际落页、结果按钮与下一跳。核未消费布尔字段不会触发额外首屏动作，仍能从原协议入口操作。
- 用旧队列及筛后非首项核当前项、相邻项与播放开关。核全局和具体分类的显隐、点击守卫和行元信息。用真实 JSON 入口核详情 ID 和预览，分别触发专用编辑、直接选择、成功回填、关闭与取消。
- 自己写脚本批量配对本次 push、replace、onReady、成功 pop 与回传判断，只看路由未登记、参数类解析到不同定义或源字段对不上等差项。核 Tab 或菜单替代入口的载荷和当前裸返回、带结果返回、复显消费各自的结果。
- 用同一分发器打开不同的 query 消费页，核有值、缺键和空值时的首显。

来源支持：20 张卡 · 11 次迁移 · 11 个应用

## 来源（按需复核）

- [case-1786c4d4310a8d7c7db6](../../../store/cases/case-1786c4d4310a8d7c7db6/31ad14b69ba5ff4912df483ea78e361af0e29619397727824de5c7098c834e8d.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`31ad14b69ba5ff4912df483ea78e361af0e29619397727824de5c7098c834e8d`
- [case-17c8141513c5958bfbac](../../../store/cases/case-17c8141513c5958bfbac/8b27039ea07863efa8e164668754a439997c511ae5c95a3fb71425e8f3595a7f.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`8b27039ea07863efa8e164668754a439997c511ae5c95a3fb71425e8f3595a7f`
- [case-1cfad6c2eaf32070939a](../../../store/cases/case-1cfad6c2eaf32070939a/22c647b810d09efec62c8bd0f841bcc9e4f190e1a6f8e9f9a5ac20ff7e81d33d.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`22c647b810d09efec62c8bd0f841bcc9e4f190e1a6f8e9f9a5ac20ff7e81d33d`
- [case-2e5a8c9bed405f41a6ce](../../../store/cases/case-2e5a8c9bed405f41a6ce/3ed5c8eee4b7400167b2b343955257e6a051ee7cd6473f1e15ac1c056d2ce91c.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:6
  卡片版本：`3ed5c8eee4b7400167b2b343955257e6a051ee7cd6473f1e15ac1c056d2ce91c`
- [case-3094b57f19bdd601c03e](../../../store/cases/case-3094b57f19bdd601c03e/9d34746173f7a47aae89f921c5b451e93ee5312a94b4f1bd66a04f4d6df54dff.json) · 结论：diagnosis, recommendation:2
  卡片版本：`9d34746173f7a47aae89f921c5b451e93ee5312a94b4f1bd66a04f4d6df54dff`
- [case-35171ce59437beebb0ea](../../../store/cases/case-35171ce59437beebb0ea/e1713f686b8590a165e453057fb4f6b19ec40d66876b9ae7c88631b33bc7ced5.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`e1713f686b8590a165e453057fb4f6b19ec40d66876b9ae7c88631b33bc7ced5`
- [case-39f4dfac164861b33e83](../../../store/cases/case-39f4dfac164861b33e83/f394b941e2e2234695a24a73bc7c16af0718bac01008d5b7ee8fbe0c4c84db0f.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`f394b941e2e2234695a24a73bc7c16af0718bac01008d5b7ee8fbe0c4c84db0f`
- [case-41e4b1f40ee7559e1a92](../../../store/cases/case-41e4b1f40ee7559e1a92/2b366ebb8abc22054f5a25075e6b2c99e1c8e45321b90be5ce23d26488ead711.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`2b366ebb8abc22054f5a25075e6b2c99e1c8e45321b90be5ce23d26488ead711`
- [case-4bee394dacd5496ecb42](../../../store/cases/case-4bee394dacd5496ecb42/b82f0950b495e48a29fc2b0d324caaca0a3b90843a01588bc07ebf43c4414270.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`b82f0950b495e48a29fc2b0d324caaca0a3b90843a01588bc07ebf43c4414270`
- [case-60576c483fb94367a81b](../../../store/cases/case-60576c483fb94367a81b/081ec648c7e111ac67a977b77900b200191cf312dbb5b8f380dfba0054d2c5fc.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`081ec648c7e111ac67a977b77900b200191cf312dbb5b8f380dfba0054d2c5fc`
- [case-6da4fe27589af8c43f01](../../../store/cases/case-6da4fe27589af8c43f01/fe3ade914c4f8b8b878098c95803351785b90ddedcae6c88c502ab0fc8660e16.json) · 结论：diagnosis, recommendation:3
  卡片版本：`fe3ade914c4f8b8b878098c95803351785b90ddedcae6c88c502ab0fc8660e16`
- [case-72b2ae4850e7ef2a6ce2](../../../store/cases/case-72b2ae4850e7ef2a6ce2/8441610d047b07fb29c9824a757bfd5e764e36f3e8b8a4c2203b6c03a1082262.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`8441610d047b07fb29c9824a757bfd5e764e36f3e8b8a4c2203b6c03a1082262`
- [case-766f31f27e3feb426eb4](../../../store/cases/case-766f31f27e3feb426eb4/063edaee6e569759de04205fb992c40c13efa6f80b313fae8049fe972318d4c4.json) · 结论：diagnosis, recommendation:2
  卡片版本：`063edaee6e569759de04205fb992c40c13efa6f80b313fae8049fe972318d4c4`
- [case-8ffd5b5f684871fbeb3a](../../../store/cases/case-8ffd5b5f684871fbeb3a/48358a1b56ec7bb9e5a8f6f37ed576ef2bfcd0bf3547cfaff10333c86766d289.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`48358a1b56ec7bb9e5a8f6f37ed576ef2bfcd0bf3547cfaff10333c86766d289`
- [case-914a0da87d6ea90ab419](../../../store/cases/case-914a0da87d6ea90ab419/32377f0b6ac826e4ca88e8659b36b7663535434cb2cd4ff948744dd1eb2e7b37.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`32377f0b6ac826e4ca88e8659b36b7663535434cb2cd4ff948744dd1eb2e7b37`
- [case-9d077ec16cc976090144](../../../store/cases/case-9d077ec16cc976090144/dcbe11f6f55d3d8b874ed4fd8ccabf6616bde73b87fd705ae3c385a51df46ae6.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`dcbe11f6f55d3d8b874ed4fd8ccabf6616bde73b87fd705ae3c385a51df46ae6`
- [case-b3ded04b6b14f7ce8c8b](../../../store/cases/case-b3ded04b6b14f7ce8c8b/7a203020bfd067ab3209b095feb4b19b1d3f4247b999a0ecc306c5d717a706de.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`7a203020bfd067ab3209b095feb4b19b1d3f4247b999a0ecc306c5d717a706de`
- [case-c12a47945c40bc682e71](../../../store/cases/case-c12a47945c40bc682e71/5c7c4f91bd601bb5ce1d92ff0269f178e948da66b951eb6b80a49ce8569bd751.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`5c7c4f91bd601bb5ce1d92ff0269f178e948da66b951eb6b80a49ce8569bd751`
- [case-c374fb09a97a272c0a44](../../../store/cases/case-c374fb09a97a272c0a44/8048418b84ccf94f015a226c564ff4c888ca8505ca8f524f5f48d0ee0f05b13a.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`8048418b84ccf94f015a226c564ff4c888ca8505ca8f524f5f48d0ee0f05b13a`
- [case-e7af91622703010ed47f](../../../store/cases/case-e7af91622703010ed47f/ca3bef0c958a548e08983f174d26cced13cdd7ea2a57be3536b0c7ea8d2a7c32.json) · 结论：diagnosis, recommendation:3
  卡片版本：`ca3bef0c958a548e08983f174d26cced13cdd7ea2a57be3536b0c7ea8d2a7c32`
