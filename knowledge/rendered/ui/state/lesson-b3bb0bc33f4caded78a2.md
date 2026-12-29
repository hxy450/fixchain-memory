# 源页面在每次可见时、或由事件订阅与结果回调触发的重新加载，要迁成可见性回调或订阅：Navigation 根页、Tab 内容或经 router 返回的 @Entry 页在子页返回时不会再走 aboutToAppear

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 android-36.1 的源码，AOSP android-13.0.0_r84、android-14.0.0_r1、android-14.0.0_r75、android-15.0.0_r36 的 NfcAdapter 源码；androidx.room:room-common 2.0.0、2.1.0、2.2.0、2.8.5，androidx.room:room-ktx 2.1.0、2.2.0，androidx.lifecycle:lifecycle-livedata-core 2.0.0、2.11.1（源码包）；2026-12-29 另核 androidx.fragment:fragment 1.0.0、1.8.9，androidx.navigation:navigation-fragment 2.10.2（源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 2 步〕aboutToAppear 在自定义组件新实例创建后、执行其 build() 之前调用；实例没有重建就不会再次调用
- 〔做法第 2 步〕onPageShow 只对 @Entry 装饰的自定义组件（router 页面）生效，页面每次显示时触发一次，包括路由跳转、应用进入前台等场景
- 〔做法第 2 步〕aboutToDisappear 在自定义组件析构销毁之前执行，不允许在其中改变状态变量；在其中用 async await 等异步操作会让组件留在闭包里，阻止垃圾回收
- 〔做法第 3 步〕NavDestination 的 onWillShow 在组件布局显示之前执行，应用切换到前台时不执行（API 12 起）
- 〔做法第 2、3 步〕NavDestination 的 onShown 在组件布局显示之后执行；回调带 VisibilityChangeReason 参数的这一版声明自 API 21 起
- 〔做法第 3 步〕NavDestination 的 onHidden 在组件隐藏后执行：所在页被新 push 进栈的页面覆盖、栈顶页面 pop 出栈或应用切换到后台时都会触发
- 〔做法第 3 步〕VisibilityChangeReason（API 21 起）：TRANSITION 表示页面跳转引起的可见性变化，CONTENT_COVER 表示全模态开启、关闭引起的，APP_STATE 表示前后台切换引起的
- 〔做法第 3 步〕NavDestination 的 onReady 在 NavDestination 即将构建子组件时调用，不随页面每次可见重新调用
- 〔适用情境 / 做法第 3 步〕安卓 Activity.onStart 在 onCreate 之后、或停止后经 onRestart 重新显示给用户时调用，不是一次性回调
- 〔适用情境 / 做法第 3 步〕安卓 NfcAdapter.enableForegroundDispatch 的说明要求只在主线程、Activity 处于前台（resumed）时调用，并在 Activity 的 onPause 完成前调用 disableForegroundDispatch；实现随版本不同：android-13.0.0_r84、android-14.0.0_r1 在 Activity 不是 resumed 时抛 IllegalStateException，并在 Activity 暂停时自动关闭前台派发，android-14.0.0_r75、android-15.0.0_r36 与 android-36.1 两样都不做，关闭只靠应用自己调 disableForegroundDispatch（Android 14 的补丁标签之间两种实现都有，没有逐个归纳）
- 〔做法第 3 步〕tag.registerForegroundDispatch 的 elementName 必须包含 bundleName 和 abilityName，前台派发按 Ability 注册，不按页面
- 〔原因〕Navigation 下常驻的 Tab 根内容被 pushPathByName 推入的登录等子页覆盖、再 pop 返回时，根内容组件的 aboutToAppear 没有再次触发（真机）
- 〔原因〕经 router.pushUrl 打开新增页、保存后 router.back 返回的 @Entry 列表页，aboutToAppear 没有再次执行，只在 aboutToAppear 里拉取的列表不更新
- 〔适用情境 / 做法第 3 步〕标签订阅放在 aboutToAppear 登记、aboutToDisappear 注销时，页面被 push 进来的新页面覆盖后仍在接收标签事件
- 〔适用情境〕NavPathStack.moveToTop(name: string, animated?: boolean): number（API 10 起；animated API 11 起，默认 true，表示带转场动画）把从栈底数第一个名为 name 的 NavDestination 移到栈顶，栈里有时返回它的当前索引，没有时返回 -1；被移动的是栈里已有的那个页面，不新建实例，它的 aboutToAppear 不会因这次移动再执行；onShown 按文档在该 NavDestination 页面显示时触发，文档没有单列 move 操作
- 〔适用情境〕LaunchMode（API 12 起，经 NavigationOptions.launchMode 传给 pushPath(info: NavPathInfo, options?: NavigationOptions) 等栈操作，默认 STANDARD）：MOVE_TO_TOP_SINGLETON 从栈底向栈顶找同名页面，找到就把它移到栈顶（replace 操作则把栈顶替换成它），找不到时同 STANDARD；POP_TO_SINGLETON 找到后移除它上方的全部页面；NEW_INSTANCE 总是新建实例，不复用栈中同名实例。已在栈里的页面经 MOVE_TO_TOP_SINGLETON 或 POP_TO_SINGLETON 回到栈顶时复用原页面、不重建，并触发 onNewParam(callback: Optional<Callback<ESObject>>)（API 19 起，入参是这次跳转传给目标页的数据；replacePath、replaceDestination 不触发）；文档没有写 moveToTop 会触发 onNewParam
- 〔适用情境 / 做法第 1 步〕Room 的 DAO 里 @Query 方法返回 Flow<T> 时，生成的 Flow 发出查询结果，并在所查表的数据每次变化时重新执行查询再发出；Flow<T> 只取结果的第一行，观察多行用 Flow<List<T>>；查空表时 Flow<T> 抛 NullPointerException、Flow<T?> 发出 null、Flow<List<T>> 发出空列表（照 androidx.room 2.8.5 的 @Query KDoc；DAO 返回 Flow 从 Room 2.2.0 起可用：room-ktx 2.2.0 有 CoroutinesRoom.createFlow，2.1.0 没有；room-common 2.0.0–2.2.0 的 @Query KDoc 还没有 Flow 一节，之后哪一版写进 KDoc 未核）
- 〔适用情境 / 做法第 1 步〕LiveData.observe(owner, observer) 的观察者只在 owner 处于 STARTED 或 RESUMED（活跃）时收到更新；owner 不活跃期间数据变了不通知，回到活跃时自动收到最后一个值（只在这个观察者还没收到最新值时才发，期间值没变就不重发）；owner 进入 DESTROYED 时自动移除这个观察者，owner 已是 DESTROYED 时这次 observe 调用被忽略（androidx.lifecycle:lifecycle-livedata-core 2.0.0 与 2.11.1 相同）
- 〔做法第 1 步〕RdbStore.on(event: 'dataChange', type: SubscribeType, observer: Callback<Array<string>> | Callback<Array<ChangeInfo>>): void（import { relationalStore } from '@kit.ArkData'）：type 取 relationalStore.SubscribeType.SUBSCRIBE_TYPE_LOCAL_DETAILS（API 12 起）时，本地数据库的数据更改后回调，参数是 Array<ChangeInfo> 更改详情；off(event: 'dataChange', type: SubscribeType, observer?: …) 取消监听，不传 observer 时取消该 type 下全部监听；经 createTransaction 返回的事务对象做的插入、删除、更新不会被 on('dataChange') 监听到
- 〔做法第 1 步〕RdbStore.createTransaction(options?: TransactionOptions): Promise<Transaction>（API 14 起，文档推荐优先于 beginTransaction）创建事务对象并开始事务，不同事务对象之间相互隔离；经事务对象做的插入、删除、更新无法被注册的 on('dataChange') 监听到；Transaction.commit(): Promise<void> 提交、Transaction.rollback(): Promise<void> 回滚（API 14 起）。经 beginTransaction() 开启的事务里写入时 dataChange 何时通知，文档没有写
- 〔做法第 1 步〕RdbStore.emit(event: string): void（API 10 起）通知用 RdbStore.on(event: string, interProcess: boolean, observer: Callback<void>): void 注册的监听，interProcess 为 false 时是本进程、true 时是进程间；事件名自定义，不能与 dataChange、autoSyncProgress、statistics 重名
- 〔做法第 1、2 步〕EventHub（import { common } from '@kit.AbilityKit'，类型 common.EventHub，取自 Context 的 eventHub 属性，API 9 起）：on(event: string, callback: Function): void 订阅；off(event: string, callback?: Function): void 传 callback 只取消这一个回调，不传取消该事件的全部回调；emit(event: string, ...args: Object[]): void 触发事件并把参数传给回调。callback 被 emit 触发时调用方是 EventHub 对象，回调里要用组件的 this 时写成箭头函数。不同 Context 的 EventHub 互不相通，不能跨进程，也不能跨 Worker、TaskPool 线程
- 〔做法第 2 步〕@Monitor（API 12 起）在 @ComponentV2 组件里监听 @Local、@Param、@Provider、@Consumer、@Computed 装饰的变量，没被这些装饰器装饰的变量变化监听不到；按严格相等（===）判断变化，不相等才回调，一次事件里多次修改只按初值和终值比较；组件里的 @Monitor 在状态变量初始化完成之后生效、组件销毁时失效，初始化赋值本身不触发回调；参数只能用字符串字面量、const 常量或 enum 值
- 〔适用情境 / 做法第 1 步〕androidx 的 Fragment 被 replace 换下并靠 addToBackStack 留在返回栈时（NavHostFragment 导航图里的 Fragment 目的地就这样切换）只退到 CREATED：视图销毁（onDestroyView，viewLifecycleOwner 随之结束），实例和字段保留；popBackStack 回来时同一实例重新走 onCreateView、onViewCreated，每个实例只建一次的对象（字段初始化、lazy、onCreate 里建的）不重建。例外：Activity 因配置变化或进程被回收而重建后是新实例；NavigationUI 的底栏、抽屉默认按 saveState、restoreState 切换，被存进保存栈的页面实例会销毁，切回来时按保存的状态新建；起始目的地在切到别处时只是被换下（这时按返回键回到它仍是同一实例），经底栏、抽屉项切回它时则因默认带 launchSingleTop 换成新实例
- 〔适用情境〕导航图的对话框目的地经 DialogFragment.show 显示、不替换容器里的 Fragment，用 FragmentTransaction.add 叠上去的 Fragment 也不把下面那个移除：下面的视图不销毁，关掉后不重跑 onViewCreated；另一个 Activity 盖上来时本页只走 onPause（完全盖住时还有 onStop），视图不因此销毁（系统回收并重建 Activity 时除外）
- 〔做法第 2、3 步〕mode 设为 NavDestinationMode.DIALOG 的 NavDestination 显示和消失都不影响下层标准页的显示和生命周期：下层页收不到 onHidden，弹窗页关掉时也就不会因此再收到 onShown
- 〔做法第 1 步〕传感器订阅 sensor.off(sensorId, callback?)（import { sensor } from '@kit.SensorServiceKit'）：传 callback 只取消这一个回调，不传则取消当前类型的所有回调函数
