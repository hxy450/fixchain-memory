# 源端 LaunchedEffect(布尔状态) 承载关闭副作用（清查询、收键盘）时，收成一个关闭函数，每个把该状态置 false 的入口都调用它

## 何时使用

界面转换与切片接线阶段，把 Compose 中以布尔状态为键的 LaunchedEffect（关闭时清查询、收键盘）迁成 ArkUI 事件处理，为关闭按钮、顶栏返回、切换模式、系统返回等入口写处理函数时

## 适用情境

源端 LaunchedEffect(flag) { if (!flag) { … } } 统一承载关闭副作用，关闭按钮、顶栏返回（置 false 后立即离页）、切到批量操作、BackHandler(flag) 等多个入口都只把 flag 置 false；被清的状态（如全局筛选里的搜索词）存于单例或跨页面的 ViewModel，页面重进或组件常驻时仍保留；目标把 flag 写成组件 @Local，各入口各写一个点击处理。

## 例外与边界

- 被清的状态只存于本组件或页面、随其销毁一起消失时，离页入口可不清；不离页的入口（切换模式、系统返回关闭搜索）仍要调用关闭函数

## 原因

LaunchedEffect 以状态值为键，任何入口改了它都会触发副作用；迁成命令式事件后只挂在关闭按钮上，其他入口只改标志，单例里的查询就残留下来：系统返回、顶栏返回后再进、切到批量操作时，列表仍被旧查询过滤。“页面马上出栈、不必清”只在状态随页面销毁时成立。

## 做法

1. 列出源端所有改写该状态的位置（关闭按钮、顶栏返回、切换模式、BackHandler 等），把 LaunchedEffect 里对应分支的副作用收成一个关闭函数，每个入口都调用它，不只写标志。
2. 被清的状态存于单例或跨页面 ViewModel 时，置 false 后立即离页的入口也先调用关闭函数。
3. LaunchedEffect 进入组合时按当时的键值执行一次：页面新建时状态取初值（状态用 rememberSaveable 保存的，Activity 重建或在 NavHost 里从返回栈回到该页时取保存值；用 remember 的每次进入组合都取初值；放在该目的地 ViewModel 里的，条目仍在返回栈时保留当前值；不论哪种，LaunchedEffect 每次进入组合都按此刻的键值再执行一次），初值命中该分支（如初值为 false、分支是清查询）的，目标在页面进入时也执行同一清理。
4. 源端还有 BackHandler(flag) 时，flag 为真期间的系统返回也走同一关闭函数并消费这次返回；目标组件不是 NavDestination 时把这个处理交给宿主的返回分发，推迟给其他切片就登记带负责方的移交项。

## 可选检查

- 状态为真（如搜索命中）时分别走每个置 false 的入口（含顶栏返回后重进、切到其他模式、系统返回），被清的状态都已复位、列表恢复完整

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 未用平台资源和框架源码；依赖库（Google Maven 源码包）androidx.compose.runtime:runtime 1.0.0 与 runtime-android 1.13.1、runtime-saveable 1.0.0 与 runtime-saveable-android 1.13.1、androidx.activity:activity-compose 1.3.0 与 1.13.0、androidx.activity:activity 1.3.0、androidx.navigation:navigation-compose 2.4.0 与 2.10.2、navigation-runtime 2.4.0 与 navigation-runtime-android 2.10.2；Maven Central 源码包 com.google.dagger:hilt-core、hilt-android 2.35 与 2.61（hilt-core 另逐版比对到 2.57、2.57.1），javax.inject 1。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 原因 / 做法第 3 步〕Compose 的 LaunchedEffect(key1) { … }：进入组合时把 block 作为协程启动一次（在这次组合把变更应用之后由 onRemembered 启动，不在改状态的那一行同步执行）；之后以不同的 key1（按 equals 比较）重组时，先取消正在运行的协程再重新启动 block；LaunchedEffect 离开组合时取消协程
- 〔做法第 3 步〕rememberSaveable { init }：宿主的 SaveableStateRegistry 里没有这个位置的保存值时（页面新建）调用 init 取初值；有保存值时（Activity 或进程重建后恢复、被 SaveableStateHolder 恢复）取恢复的值，不调用 init；传了 inputs 参数且其值与上次组合时不同，也重新调用 init、不取保存值。remember 只在组合里保存值，不跨 Activity 或进程重建保留，可组合项重新进入组合时重新计算初值
- 〔做法第 3 步〕Navigation Compose 的 NavHost 只组合当前（和转场中）的返回栈条目，被新目的地盖住的条目离开组合；各条目的 rememberSaveable 状态按条目各自的 id 存进同一个 SaveableStateHolder，返回该条目时它重新进入组合，rememberSaveable 的值被恢复（remember 的值重新取初值），其中的 LaunchedEffect 都按此刻的键值再启动一次；条目不带 saveState 地移出返回栈（其 ViewModel 清除）时保存态被删除，此后导航到同一目的地得到的是新条目，状态取初值；以 popBackStack / popUpTo 的 saveState = true 弹出的条目不清除 ViewModel 和保存态，之后以 restoreState = true 导航回来时连同这些状态一起恢复
- 〔适用情境 / 例外与边界〕Navigation Compose 目的地内容里取得的 ViewModel 以该 NavBackStackEntry 为 ViewModelStoreOwner（LocalOwnersProvider 提供 LocalViewModelStoreOwner），条目不带 saveState 地移出返回栈时清除；页面只是被盖住、条目仍在返回栈里时不清除；以 saveState = true 弹出的条目也不清除，留待 restoreState = true 导航回来时随条目恢复
- 〔适用情境 / 例外与边界 / 做法第 2 步〕Hilt 的 SingletonComponent 以 @Singleton 为作用域（javax.inject.Singleton；2.57.1 起也认 jakarta.inject.Singleton，2.57 及以前只认 javax 的），ApplicationComponentManager 每个 Application 只创建一个该组件；标 @Singleton 的绑定在其中只实例化一次，同一进程里各页面、各 ViewModel 注入的是同一个实例，页面出栈、页面的 ViewModel 清除后它和其中的状态仍在；进程结束后不保留，进程重建时重新创建，其中的内存状态不保留
- 〔做法第 4 步〕androidx.activity.compose 的 BackHandler(enabled: Boolean = true, onBack: () -> Unit)：只在其 LocalLifecycleOwner（NavHost 里是所在的返回栈条目）至少处于 STARTED 时参与分发；enabled 为 true 时系统返回由它消费并调用 onBack，不再交给外层的返回处理（导航不出栈）；enabled 为 false 时不拦截，返回照常交给外层；同时有多个启用的 BackHandler 时由最后组合（最内层）的那个处理
- 〔做法第 4 步〕NavDestination 的 onBackPressed(callback: () => boolean)（API 10 起）：与 Navigation 绑定的路由栈里有内容时，点返回键触发；回调返回 true 表示页面自己处理返回、不回退，返回 false 表示回退到上一个页面
- 〔做法第 4 步〕自定义组件的 onBackPress?(): void | boolean 只在 router 路由页面（@Entry 装饰的组件）生效：返回 true 表示页面自己处理、不路由，返回 false 或不返回走默认的路由返回；嵌在页面里的普通子组件没有自己的返回回调（onBackPress 只对 @Entry 页面生效，onBackPressed 是 NavDestination 的属性）
- 〔做法第 4 步〕@Event（API 12 起）只能用在 @ComponentV2 组件里（用在 @Component 里编译报错），装饰组件对外输出的回调方法，类型如 () => void、(x: number) => boolean，由父组件以箭头函数传入；父组件没传时用本地默认函数，本地也没有默认值时自动生成一个空函数
- 〔做法第 4 步〕aboutToDisappear?(): void 在自定义组件析构销毁时执行；其中不允许改变状态变量（尤其 @Link 变量，可能导致应用行为不稳定），也不建议在它调用之后触发创建弹窗等依赖组件树的逻辑
- 〔做法第 1 步〕收软键盘：TextInputController.stopEditing()（API 10 起）让输入框退出编辑态，软键盘随之收起；FocusController.clearFocus()（API 12 起，用 this.getUIContext().getFocusController() 取得）把焦点移到页面根容器，焦点转到不需要软键盘的组件时软键盘收起；输入框只是失焦时软键盘不会自动收起，由下一个获焦的组件决定是否保留
- 〔做法第 3 步〕ArkUI 自定义组件的 aboutToAppear 只在创建新实例后、执行 build() 前调用一次；Navigation 里被新页面盖住的 NavDestination 留在栈中、不销毁，触发 onWillHide、onHidden 等隐藏回调，返回它时触发 onWillShow、onShown（API 10 起）等显示回调，不再调用 aboutToAppear
