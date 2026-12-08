<!-- lesson-ffc0122e1406dbb2b2c3 · 由 lesson-08c38f950b69e991607d 那组卡重新归并 · 新建 -->

# 源端持续观察状态或多屏共写同一模型时，ArkUI V2 用同一模型直接渲染，去掉页面内一次性快照

## 何时使用

源端 Flow/StateFlow 驱动列表或加载态，或多屏读写同一个 Compose 上层状态，目标已选用带 `@Trace` 的 V2 状态模型时。

## 适用情境

列表、状态标记、派生显示或操作条件由异步装载、服务回调或另一页改变。目标页面在 `aboutToAppear`、手动刷新、本页事件或返回回调里复制模型字段，或为本应共享的数据各自 `new` 模型。原页面在 `Navigation` 内容槽常驻时也适用。

## 例外与边界

- 源端原本只取一次值，或输入草稿、临时弹窗开关等状态由页面独立拥有时，保留页面内 `@Local`。
- 源端给了可取消的编辑缓冲时保留独立副本，按源端的重置、确认和取消时机处理。

## 原因

`@Local` 副本记录的是赋值时的标量或数组引用，模型整体替换字段时不会改写副本。不同模型实例各收各的更新。常驻页面返回时可能没有新建实例或发生可见性切换，靠生命周期补拷仍会漏掉写入。

## 做法

1. 在源端看到持续收集的显示状态或多个屏幕共用的状态，目标却把字段、派生结果拷成页面 `@Local` 或另建页面私有模型时，改接已有的共享实例。源端明确要求独立编辑缓冲时按其同步契约保留副本。
2. 沿用单例服务或共享存储的统一取值入口，使用 `AppStorageV2` 时用同类型同键 `AppStorageV2.connect(Model, modelKey, () => new Model())` 取同一实例，首次连接提供创建器并处理返回值为 `undefined` 的分支。页面用 `@Local` 持有模型引用，父组件管理时用 `@Param` 接收同一引用。
3. 在 `build` 或它当次调用的派生方法里读取模型的 `@Trace` 字段，把过滤结果、计数、选中态和反馈作为当次取值传给子组件。点击处理器也从同一模型读取当前值，删除挂载、手动刷新及本页动作后的字段重拷。
4. 只有源端需要独立副本同时要求跟随上游变化时，才在初次同步后接服务更新回调，或在 `@ComponentV2` 用 `@Monitor('model.items', 'model.loading')` 一类具体路径同步。回调覆盖异步加载结束、相关字段重新赋值和跨页写入，源端要求轮询时保留它作兜底。
5. 让展示反馈随共享状态渲染。只有实际重新显示时才执行的动作，栈内 `NavDestination` 接 `onShown`，`Navigation` 内容槽在导航栏由隐藏变可见时接 `onNavBarStateChange`，router 管理的 `@Entry` 页接 `onPageShow`。
6. 源端要求特定子页成功返回时只执行一次的动作，用 `NavPathInfo.onPop` 接收结果，子页成功时以 `NavPathStack.pop(result)` 返回结果对象。取消路径保留普通返回，结果处理不依赖页面重建或显隐变化。

## 可选检查

- 自己写脚本列出业务字段赋给页内 `@Local`、共享模型被页内 `new`、显示派生值只在刷新方法读模型的位置，只检查命中的副本和实例。
- 让异步装载与服务回调发生在页面出现之后，再让子页写模型后返回常驻原页，核对加载态、列表、选中标记、计数、按钮状态和反馈。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Compose runtime 1.0.0、1.12.0、1.13.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 做法第 1 步〕在 Compose 中，`StateFlow.collectAsState` 以当前 `value` 作为初值，普通 `Flow.collectAsState(initial)` 先使用调用方传的 `initial`，在组合期间收集到的后续值进入返回的 `State`。状态实际改变时，读取它的组合会收到重组信号。
- 〔标题 / 何时使用 / 例外与边界 / 做法第 1、3 步〕Compose 在组合中记录对 `MutableState.value` 的读取，值发生变化时调度读取该值的组合范围重组。共用同一状态的多个组合范围可以分别收到更新。
- 〔原因 / 做法第 1、2 步〕API 12 起 Stage 应用从 `@kit.ArkUI` 导入 `AppStorageV2`，签名为 `static connect<T extends object>(type: TypeConstructorWithArgs<T>, keyOrDefaultCreator?: string | StorageDefaultCreator<T>, defaultCreator?: StorageDefaultCreator<T>): T | undefined`。同一应用内存中已存在的同键同类型数据直接返回，首次使用指定键时由第三参数 `() => T` 创建。未指定键时取类型名，创建器用第二参数。同一键连接不同类型会异常。
- 〔做法第 2、3 步〕ArkUI API 12 起，用 `new` 实例化的 `@ObservedV2` 类中，`@Trace` 属性发生变化会刷新读取它的 UI。成员没有加 `@Trace` 时，成员赋值本身不会触发刷新。两个装饰器为全局声明 `declare const ObservedV2: ClassDecorator` 与 `declare const Trace: PropertyDecorator`。
- 〔原因 / 例外与边界 / 做法第 1、2、3 步〕ArkUI 自 API 12 支持 `@ComponentV2` 内的全局声明 `declare const Local: PropertyDecorator`，其值在组件本地初始化。属性初始化为另一对象的字段值时，标量值或当时的数组引用由 `@Local` 单独持有，来源字段重新赋值不会给这个 `@Local` 赋值。若持有 `@ObservedV2` 实例，读取该实例 `@Trace` 属性的 UI 能响应属性变化。
- 〔做法第 2、3 步〕ArkUI 自 API 12 支持 `@ComponentV2` 内的全局声明 `declare const Param: PropertyDecorator`。父组件传入的 `@Local` 或 `@Param` 数据源向子组件的 `@Param` 单向同步，传入 `@ObservedV2` 对象时，子组件读到的 `@Trace` 成员值变化也受观测。
- 〔适用情境 / 原因 / 做法第 1、3、4 步〕非 `@Entry` 的 `@ComponentV2` 子组件把异步装载开始时的加载标志一次拷入 `@Local`，渲染只读副本且没有后续赋值时，设备上装载结束后仍显示加载中。
- 〔适用情境 / 原因 / 做法第 1、3、5、6 步〕`Navigation` 首页内容保持挂载且渲染页内副本时，子页改写共享模型并出栈后，设备上仍可显示旧的选中态和计数，即使实现中加了 `onShown` 同步分支。
- 〔做法第 4 步〕ArkUI API 12 起 `@Monitor` 是全局 `declare const Monitor: MonitorDecorator`，其中 `MonitorDecorator = (value: string, ...args: string[]) => MethodDecorator`。在 `@ComponentV2` 监听可观察变量的明确路径时，路径上的可观察值变化会异步触发 `onChange(monitor: IMonitor)` 一类回调。监听对象属性需指明属性路径且该属性可观察，监听数组整体路径可收到数组整体重新赋值。
- 〔原因 / 做法第 3、5 步〕ArkUI 自 API 7 的 `BaseCustomComponent.aboutToAppear?(): void` 在新实例创建后、首次 `build` 前执行。`onPageShow?(): void` 只在 router 管理的 `@Entry` 页显示时触发，适用的显示包括路由跳转与切回前台。
- 〔原因 / 做法第 5 步〕Stage 的 `NavDestinationAttribute.onShown(callback: Callback<VisibilityChangeReason>): NavDestinationAttribute` 自 API 10 在栈内目的页显示时触发，API 21 起向回调提供 `VisibilityChangeReason`，更早的回调无此入参。`DIALOG` 型目的页进出栈不改变下层目的页的可见性。
- 〔适用情境 / 做法第 5 步〕API 9 起 `NavigationAttribute.onNavBarStateChange(callback: (isVisible: boolean) => void): NavigationAttribute` 在导航栏显示状态改变时回调，`true` 表示显示，`false` 表示隐藏。分栏模式中保持可见的导航栏不会因右侧子页出栈而发生此次显隐切换。
- 〔做法第 6 步〕全局 `NavPathInfo` 的构造签名为 `constructor(name: string, param: unknown, onPop?: Callback<PopInfo>, isEntry?: boolean)`，`onPop` 自 API 11 可用，`isEntry` 自 API 12 可用。`NavPathStack.pushPath(info: NavPathInfo, animated?: boolean): void` 压栈后，自 API 11 的 `pop(result: Object, animated?: boolean): NavPathInfo | undefined` 弹出栈顶并把结果对象交给 `onPop` 的 `PopInfo.result`。未带结果的 `pop(animated?: boolean)` 只做返回，省略 `animated` 时支持转场，空栈返回 `undefined`。
