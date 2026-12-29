# 列表行随条目字段变化的显示：以 id 为键换新对象时先让新值到达行，不在 aboutToAppear 缓存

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 不涉及平台资源和框架源码；依赖库 androidx.compose.runtime:runtime 1.0.0、androidx.compose.runtime:runtime-android 1.13.1（Google Maven 源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔何时使用 / 例外与边界 / 原因〕Repeat<T>(arr) 的 .each(itemGenerator: (repeatItem: RepeatItem<T>) => void)、.key(keyGenerator: (item: T, index: number) => string)、.virtualScroll(virtualScrollOptions?: VirtualScrollOptions)（都 API 12 起）；没写 .key() 时 Repeat 生成随机键值，键值重复时递归生成新键；设了 .virtualScroll() 是懒加载模式，要放在 List、ListItemGroup、Grid、Swiper、WaterFlow 里并配合状态管理 V2；不设是全量加载模式
- 〔适用情境 / 做法第 2 步〕Compose remember(key1) { calculation }：这个调用点首次进入组合时计算一次并缓存；之后每次重组只在 key1 与上一次组合时的值不相等（==）时重新计算，相等时直接返回缓存值；不带 key 的 remember { } 只在进入组合时计算；调用点离开组合又重新进入（如 LazyColumn 的列表项滚出又滚回）时缓存不保留、重新计算；Compose runtime 1.0.0 与 1.13.1 相同
- 〔例外与边界 / 原因〕aboutToAppear?(): void 在创建自定义组件的新实例之后、执行它的 build() 之前调用；在其中改状态变量，改动在随后执行的 build() 里生效；@Reusable / @ReusableV2 组件从复用缓存重新加入节点树时触发的是 aboutToReuse，不是 aboutToAppear
- 〔例外与边界 / 原因〕ForEach 非首次渲染时按键值比对：新键在上次渲染里不存在就创建新组件，已存在就直接用原来的组件；键不变而数组项换成了新对象时，ForEach 不把新数据同步给已有子组件，子组件仍绑定旧对象，新对象上的属性变化它感知不到
- 〔例外与边界 / 原因〕Repeat 懒加载模式（设了 virtualScroll）：键值变化或数据变化都会触发刷新，数据更新时按当前索引处节点的 item 是否变化决定刷新，只改键值不改 item 不刷新；键不变而 item 换成新对象时，这一项照样刷新，节点不销毁、按新 item 更新属性；节点离开显示区和预加载区后进空闲缓存池，之后可被别的数据项（别的键）取出复用，只更新 item 和 index
- 〔例外与边界 / 原因〕Repeat 全量加载模式（没设 virtualScroll）：页面刷新取决于键值变化，更新前后键值相同时即使数据改变也不刷新；数组变化后，新旧数组都有的键直接用原节点、只更新索引，新出现的键先按先进后出接手被删键的节点并更新数据，没有可接手的节点才新建
- 〔例外与边界〕Repeat 子组件的节点复用（默认开启；API 18 起懒加载模式可用 VirtualScrollOptions 的 reusable 关掉）：旧节点不销毁、放进空闲节点缓存池，需要新节点时从池里取出旧节点做属性更新，不新建节点，也不触发子组件的 aboutToRecycle、aboutToReuse
- 〔例外与边界 / 原因〕Repeat 文档的「使用限制」写：Repeat 与自定义组件或 @Builder 函数混用时，要把 RepeatItem 整体传参，组件才能监听到数据变化（详细说明只举了 @Builder 只传 RepeatItem.item 或 index 时不刷新的例子）；同一文档全量加载模式的示例把 obj.item 直接传给子组件的 @Param @Require item，数组项变化时直接用旧节点、仅刷新数据
- 〔原因 / 做法第 2 步〕@Param（API 12 起，用于 @ComponentV2）由父到子单向同步：父组件传入的数据源是状态变量（@Local、@Param 等）时，数据源变化同步给子组件的 @Param；组件内不能直接给 @Param 赋值；类对象按引用传入，@Param 自身只观测变量本身的整体赋值；@ObservedV2 类里 @Trace 属性变化时只通知读了这个属性的组件刷新，没加 @Trace 的属性变化不刷新
- 〔做法第 1 步〕组件内的私有 @Builder 可以用 this 访问组件的状态变量，文档建议这样访问而不是通过参数传递；@Builder 默认按值传参，传入的状态变量（如 string、number）变化不会刷新 @Builder 内的 UI；在 @ComponentV2 组件里按值传入 @ObservedV2 对象时，改它的 @Trace 属性会刷新；只传一个对象字面量参数的按引用传递、API 20 起用 UIUtils.makeBinding 的按回调传参也会刷新
- 〔做法第 2 步〕@Monitor（API 12 起）装饰 @ComponentV2 组件或 @ObservedV2 类的成员方法；本机 SDK 的签名是 MonitorDecorator = (value: string, ...args: string[]) => MethodDecorator，一次可给几个路径（如 @Monitor('item', 'item.field')）；回调参数 IMonitor 有 dirty: Array<string>（这次变化的路径）和 value<T>(path?: string): IMonitorValue<T> | undefined（变化前后的值）；在组件里能监听 @Local、@Param、@Provider、@Consumer、@Computed 装饰的变量，以及 @ObservedV2 类 @Trace 属性的深层路径；监听的变量是类对象时只能感知对象整体替换；路径要写字符串字面量、const 常量或 enum 值；文档里的 MonitorDecoratorOptions 配置项和通配符是 API 版本 26.0.0 起，超出本机 SDK 的 API 23
- 〔做法第 2 步〕@Monitor 用严格相等（===）判断变化：一次事件里同一属性改多次时按初值与终值比较，前后相同不回调；同一个 @Monitor 的几个路径在一次事件里一起变时只回调一次；对象整体替换、但被监听的深层属性值前后相同时，监听这条深层路径的不回调，监听对象本身那条路径的会回调；监听整个数组时改其中某一项不触发
- 〔做法第 2 步〕@ComponentV2 组件里的 @Monitor 在组件的状态变量初始化完成之后才生效、组件销毁时失效：@Param 的初始值不会触发回调；组件先初始化 @Param 和 @Monitor、再调 aboutToAppear，在 aboutToAppear 里改被监听的属性会触发回调
- 〔做法第 2、3 步〕@Local（API 12 起）是组件内部状态，必须本地初始化、不能从外部传入；@Local 变量变化时刷新使用它的组件；组件里没加状态装饰器的常规成员变量重新赋值不会被观测，读它的 UI 不刷新
- 〔做法第 3 步 / 例外与边界〕if/else 条件里用到的状态变量变化、分支结果变了时，先移除此前分支构建的全部子组件，再执行新分支的构建函数添加新组件；条件为假又没有 else 时不创建任何内容；分支结果没变时不做这些步骤
- 〔做法第 1 步〕V1 @Component 的行组件同样受 ForEach 键值约束：键不变而数组项换成新对象时，ForEach 不重跑该项的子组件生成函数、不把新数据同步给子组件，子组件用 @Prop 或 @ObjectLink 接收的仍是旧对象
