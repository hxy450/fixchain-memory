# 源页面在每次可见时、或由事件订阅与结果回调触发的重新加载，要迁成可见性回调或订阅：Navigation 根页、Tab 内容或经 router 返回的 @Entry 页在子页返回时不会再走 aboutToAppear

ID：`lesson-b3bb0bc33f4caded78a2` · 版本：12

[本主题](index.md)

## 何时使用

ViewModel 与页面接线阶段，决定目标页由哪些入口触发数据重新加载时；流程闭环阶段从该页新增 push 子流程时；把 Activity 的 onStart/onResume 初始化与只在页面可见时接收的监听映射到 NavDestination 生命周期时；把 Fragment 的 onViewCreated 初始化分配到 NavDestination 生命周期时

## 适用情境

源 Fragment 用 EventBus @Subscribe（登录成功、记录变化等）和 ActivityResult 回调重拉数据；目标页是 Navigation 下常驻的根内容或 Tab 页，登录、详情等子页用 pushPathByName 覆盖后 pop 返回；工程已有会话状态与应用事件总线。 也包括列表页经 router.pushUrl 打开新增/编辑页，对方保存后 router.back 返回，列表数据只在 aboutToAppear 拉取。也包括源 Activity 在 onStart/onResume 每次可见时重读 Intent、重建列表或校验目录，目标挂在一次性的 onReady/aboutToAppear；以及只应在页面可见时接收的监听（如 NFC 标签监听）挂在 aboutToAppear/aboutToDisappear，被覆盖的页面仍在接收。 也包括源 ViewModel 把 Room DAO 的 Flow/LiveData（经 combine、stateIn、asLiveData）交给 Fragment 持续观察，子页改了同一份数据、返回即反映，目标改成 aboutToAppear 一次读取或只订阅本页操作。也包括页签宿主首访时压栈、回访时用 moveToTop 把已入栈的页签页移回栈顶（页面实例复用、不重建），进页加载只写在 aboutToAppear。也包括源页面由 NavHostFragment 导航图或 replace + addToBackStack 承载：被另一个 Fragment 页换下时视图销毁、返回时重跑 onViewCreated（盖上来的是对话框目的地、DialogFragment、Activity 或用 add 叠加的 Fragment 时，视图不销毁、不重跑），里面按偏好决定按钮、图层、传感器来源的语句等于每次返回重读一次；目标 NavPathStack 常驻页面实例，返回不再执行。

## 例外与边界

- 每次进入都重新 push 创建的页面（不是返回到栈里已有的实例），aboutToAppear 每次都会执行，首次加载放在里面即可，不在这条的改动范围内。
- 按 Ability 注册的能力（如 NFC 前台派发 registerForegroundDispatch）不随单个页面开关：注册放在 Ability 的前后台回调里，页面只在 onShown/onHidden 登记、注销自己的接收；不要让某个页面的 onHidden 注销整个应用的派发。

## 原因

aboutToAppear 只在组件创建时执行；子页 pop 返回时根页组件没有重建，只在 aboutToAppear 或 activate 里拉数据，等于只加载一次。来源中验收条目写明“源：登录/记录事件 → 标：刷新函数”，实现者却只把它落实成丢弃迟到响应的 token；后续扩展入口的实现者又假设“返回首页会重新刷新”，保存、删除记录也不发刷新事件。真机登录后记录页已有数据，首页统计仍为 0。另一应用中，个人中心是常驻 Tab，接线者没打开源 Fragment、只在 aboutToAppear 加载，规格“登录成功后重载任务数据”的条款没有落实；工程里登录成功事件已有发布方，却没有任何消费者，登录后返回仍显示未登录。 另一应用的地址列表沿用占位版只在 aboutToAppear 加载的写法，新增地址保存返回后列表不变，补 onPageShow 重载后才显示。

## 做法

1. 把源页面所有重新加载的入口列成清单（生命周期回调、事件订阅、结果回调，以及对 DAO 返回的 Flow/LiveData 的持续观察），在目标 ViewModel 为每项写对应订阅（如会话状态订阅、应用事件总线订阅），并确认发布方存在：保存、删除等成功处发布刷新事件。导入、恢复备份等批量写入在事务成功提交后发一次刷新通知（含绕过逐条 DAO 通知、直接写表的路径），回滚不发，不以事务中途单条 DAO 写入发出的通知代替；工程以 RdbStore 的 on('dataChange') 作刷新信号时，提交成功后另发一次工程自己的刷新事件（应用事件总线，或 RdbStore.emit 的自定义事件），不以 dataChange 代替：经 createTransaction 返回的事务对象写入的数据不会被 dataChange 监听到，beginTransaction 事务里的通知时机文档没写。 源页面是视图随返回重建的 Fragment 目的地时，onViewCreated 及以视图为生命周期的副作用里读设置的语句也逐条列入（不只带 resetOnResume 之类标记的那几条）：返回可见时比较设置后重绑按钮、重建图层或按设置创建的传感器，不重复叠加监听。
2. 需要“返回后刷新”时用订阅或 NavDestination 的 onShown 等可见性回调，不依赖 aboutToAppear；页面是 Navigation 首页内容（不是 NavDestination）时没有 onShown，用订阅；订阅在销毁时注销，不因页面暂时不可见的标志而丢弃事件；经 router 返回的 @Entry 页用 onPageShow 重载，并区分首次加载与返回刷新的 loading 状态。重写占位页时不沿用占位版的生命周期写法。
3. onStart/onResume 中的初始化按每次可见映射到 onWillShow/onShown，从后台回前台另由 onShown 的 APP_STATE 原因处理，用“进入子页再返回”“切后台再回前台”两条路径自查；只在可见时应接收的监听在 onShown 登记、onHidden 注销。

## 可选检查

- 登录后返回该页、保存或删除记录后返回该页，数据无需重进即更新。

来源支持：12 张卡 · 9 次迁移 · 9 个应用

## 来源（按需复核）

- [case-03947f1730e7f74c490f](../../../store/cases/case-03947f1730e7f74c490f/013e153f461dd6f6ca880cff38ee0e70fd8e133d56d712ae146e00bfa5969369.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`013e153f461dd6f6ca880cff38ee0e70fd8e133d56d712ae146e00bfa5969369`
- [case-0e229c599f6f35164021](../../../store/cases/case-0e229c599f6f35164021/75ee43d08cd1fd32e5c06378f92030bebe5a8f3ad4f662d9b12c2ee0f0a057f4.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`75ee43d08cd1fd32e5c06378f92030bebe5a8f3ad4f662d9b12c2ee0f0a057f4`
- [case-13ee5eccd78a0abe318e](../../../store/cases/case-13ee5eccd78a0abe318e/324294bc6ef5946e055773f3023f626acd00950719eff0da67d224a276b59b21.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`324294bc6ef5946e055773f3023f626acd00950719eff0da67d224a276b59b21`
- [case-3735da03c6e544339df6](../../../store/cases/case-3735da03c6e544339df6/2a9fda829b6b06297fdce6ae9bc5e6f53b97afdb88ea3e68425d92ffd589ee5d.json) · 结论：diagnosis
  卡片版本：`2a9fda829b6b06297fdce6ae9bc5e6f53b97afdb88ea3e68425d92ffd589ee5d`
- [case-3b622fa53201cb445670](../../../store/cases/case-3b622fa53201cb445670/ffe3ebbe11388b27eedfca0d0ac7b4e91ce5ad4086efd0171d33b9e24b5f657c.json) · 结论：diagnosis, recommendation:2
  卡片版本：`ffe3ebbe11388b27eedfca0d0ac7b4e91ce5ad4086efd0171d33b9e24b5f657c`
- [case-46ac36102451125de693](../../../store/cases/case-46ac36102451125de693/a3c5b176f0e9a38537e62ae32a6f131d6cd2c6a5308645327b44659e5a2a503d.json) · 结论：diagnosis, recommendation:2
  卡片版本：`a3c5b176f0e9a38537e62ae32a6f131d6cd2c6a5308645327b44659e5a2a503d`
- [case-5022ab1cf4491bd94c65](../../../store/cases/case-5022ab1cf4491bd94c65/b44d4d40c8a8c5e1aff06a55c9b0e81054247bd7c0033de0c512a91a43eff4d4.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`b44d4d40c8a8c5e1aff06a55c9b0e81054247bd7c0033de0c512a91a43eff4d4`
- [case-6077d9f3d384e0cb140f](../../../store/cases/case-6077d9f3d384e0cb140f/3e87bef6dcb357155483981859fb809c1ea247f1360b4cf25f29afe6e003b014.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`3e87bef6dcb357155483981859fb809c1ea247f1360b4cf25f29afe6e003b014`
- [case-7c052560691489fc39ba](../../../store/cases/case-7c052560691489fc39ba/6004acb5394125005f7ed5b036f8f3663edcad6b3050b87f87af29a308670922.json) · 结论：diagnosis, recommendation:2
  卡片版本：`6004acb5394125005f7ed5b036f8f3663edcad6b3050b87f87af29a308670922`
- [case-7d097177e497ea9e202c](../../../store/cases/case-7d097177e497ea9e202c/4c1c58eb90b7bf0c34cf68a6cdb69183bce6aabe6439081b00f48268049bf4d1.json) · 结论：diagnosis, recommendation:2
  卡片版本：`4c1c58eb90b7bf0c34cf68a6cdb69183bce6aabe6439081b00f48268049bf4d1`
- [case-8bc353990319429fee52](../../../store/cases/case-8bc353990319429fee52/459e53e138e98f08efae8a2f312ba04423c940094bc2ddc399c5b53c6cc1feab.json) · 结论：recommendation:2
  卡片版本：`459e53e138e98f08efae8a2f312ba04423c940094bc2ddc399c5b53c6cc1feab`
- [case-d604aa2fe892fa500ed3](../../../store/cases/case-d604aa2fe892fa500ed3/2fca6f3183f34505d34de0a6c8963724f57679fefa5e56dbd09cfef2ca5b2b24.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`2fca6f3183f34505d34de0a6c8963724f57679fefa5e56dbd09cfef2ca5b2b24`
