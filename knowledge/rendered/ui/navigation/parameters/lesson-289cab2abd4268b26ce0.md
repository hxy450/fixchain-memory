# 源页面从 arguments、Intent extras 或缓存接收的实体键与数据，在目标以显式入参承接并由宿主真实传入

## 何时使用

界面转换与接线阶段，为 Tab 子组件、多实例子页或详情页定义入参，并在宿主或调用方挂载、跳转时；生成按名字构造目的地的 Navigation 路由表（pageMap、navDestination 分发函数）时；撤回或调整宿主传给子页面的参数时

## 适用情境

源 Fragment 经 newInstance/arguments 或宿主 setCurrentCity 获得城市、ID 等实体键，详情 Activity 经 Intent Serializable 或首页缓存拿到首页数据；目标子组件以 @Param 或路由参数接收，宿主可能新增无参 Builder 挂载，或子组件改读全局选中状态。也包括子页面声明带默认值的状态参数（如当前分组类型），源端据此切换新增按钮与条目元信息，宿主在接线中写了该参数又删掉。

## 例外与边界

- 「不让子组件改读全局选中状态」针对源端由宿主或启动方逐个传入实体键的子页；源端子页本来就从与宿主共享的状态读取（同一 Activity 级的共享 ViewModel、全局单例），且同一时刻只有一个实例时，目标照源端读共享状态，不强行改成入参。多实例子页仍按各自的入参承接。

## 原因

入参没有真实来源时，子组件只能用默认值：城市为空就在请求前进入错误态，多实例子页读全局选中城市导致串城，详情页的列表只剩静态占位。来源为同一应用三处：宿主新增吞掉参数的无参 Builder 挂载 15 日 Tab；天气页组件不声明城市入参、多实例容器丢弃插槽参数；空气质量与天气趋势详情页的入参只有城市与坐标，首页 15 日数据没有任何交接来源。另一应用的宿主接线删掉了当前空间类型的传参，子页面永远取默认值 0：新增按钮被隐藏或拦截，具体空间下仍显示条目空间信息；删除后既没有改用其他派生，也没有在回执中列为未决。

## 做法

1. 列出源页面全部入参来源（arguments、Intent extras、宿主注入、读取的缓存），目标以 @Param 或路由参数一一承接；列表类状态要有等价数据来源，不只留静态占位。
2. 宿主接线时逐项对照子组件的 @Param/@Event 声明，默认值为空或 0 且组件会据此报错的参数，在宿主找到真实来源再传入；不新增吞参数的无参 Builder，也不让子组件改读全局选中状态。按名字构造目的地的路由表就是这些页面的宿主：从 param 解出调用方传入的实体键、模式与开关逐项传给目标页，页面暴露的动作回调接到导航栈跳转，不只透传导航栈与返回回调。
3. 撤回某个传参时同时给出替代派生（如按当前选中项是否为空判断）或在交接中列为未决，不让子页面静默落回默认值。

## 可选检查

- 从宿主进入该页时，组件收到的实体键有效（如 cityCode > 0），事件回调已绑定到导航。

来源支持：6 张卡 · 已知 3 次迁移（部分未记录） · 已知 3 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔何时使用 / 做法第 2 步〕Navigation 的 navDestination(builder: (name: string, param: unknown) => void): NavigationAttribute（API 10 起）用 builder 按 name 和 param 构造 NavDestination 页面：param 是调用方入栈时设置的页面参数（类型 unknown，可以是自定义类型）；builder 下只能有一个根节点，允许在 NavDestination 外包一层自定义组件，但这层自定义组件不能设置属性和事件，否则只显示空白
- 〔何时使用 / 做法第 2 步〕系统路由表（API 12 起）：在模块的 resources/base/profile/router_map.json 里按 name 登记 pageSourceFile 和 buildFunction，module.json5 的 module 字段写 "routerMap": "$profile:router_map"；buildFunction 是目标页文件里导出的 @Builder 入口函数，名字和配置不一致时编译报错；文档示例的入口函数有的声明 (name: string, param) 两个参数并把 param 传给页面组件，有的不带参数、在 NavDestination 的 onReady 里取导航栈
- 〔原因 / 做法第 2 步〕@Param 允许本地初始化；同时有本地初始值和外部传入值时优先用外部传入值，宿主不传时子组件一直用本地初始值；数据源是 @Local 或 @Param 时，其变化会同步给子组件的 @Param
- 〔做法第 2 步〕@Event 没有初始化时会自动生成一个空函数作为默认回调，宿主不传回调时子组件里调用它不报错也没有效果；未被外部初始化但本地有默认值时用本地默认函数
- 〔做法第 2 步〕@Builder 按引用传递只在传入一个参数且直接传对象字面量时支持函数内 UI 刷新；按引用传递有多个参数时不支持刷新。API 20 起另有按回调传递：参数用 UIUtils.makeBinding()（从 @kit.ArkUI 导入）包装成 Binding、MutableBinding 传入时，也支持函数内 UI 刷新
- 〔做法第 2 步〕NavPathStack.pushPathByName(name: string, param: unknown, animated?: boolean)（API 10 起）把 name 指定的页面入栈并把 param 交给它，animated 不传时为 true；API 11 起的重载 pushPathByName(name: string, param: Object, onPop: Callback<PopInfo>, animated?: boolean) 另带 onPop，只在 pop、popToName、popToIndex 设了 result 时回调；pushPath(info: NavPathInfo, animated?: boolean)（API 10 起）的 NavPathInfo 构造为 (name: string, param: unknown, onPop?: Callback<PopInfo>, isEntry?: boolean)
- 〔做法第 2 步〕目标页也可以自己取参数：NavDestination 的 onReady(callback: Callback<NavDestinationContext>)（API 11 起）在即将构建子组件前触发，context.pathInfo.param 是跳转到这一页时指定的参数，context.pathStack 是它所在的导航控制器（NavPathStack 和 Navigation 一一对应，不可复用）；NavPathStack.getParamByName(name: string) 返回栈里同名各页的参数数组 Array<unknown>
- 〔做法第 2 步〕@Param 不在本地初始化时必须和 @Require 一起用，两样都没有时编译报错；@Require 装饰的 @Param 在构造组件时必须传参（自 API 12 起校验 @Param），不传编译报错；有本地初始值的 @Param 在构造时不传（如构造参数写成空对象 {}）照样编译通过，子组件用本地初始值
