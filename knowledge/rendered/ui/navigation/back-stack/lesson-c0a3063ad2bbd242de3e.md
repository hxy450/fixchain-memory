# popUpTo(起始页) 非 inclusive 加 launchSingleTop：保留起始页、弹掉其上页面，栈顶已是目标不增层，Fragment 页换新实例（底栏默认写法切回起始页、navigation 2.4.0–2.5.1 除外：保留原实例）

## 何时使用

导航实现与返修阶段，把底部导航（NavigationUI）、深链、桌面快捷方式或通知入口里带 popUpTo(startDestination) 与 launchSingleTop 的跳转映射到 NavPathStack 时

## 适用情境

源端入口先处理优先级更高的分支（如带有效 ID 时直接进详情并返回），其余情况 navigate 到某目的地，带非 inclusive 的 popUpTo(startDestination) 与 launchSingleTop；目标起始页已在栈底，可能是欢迎页或某个 Tab，上面可能还压着详情页。也包括 XML 导航图加 FragmentNavigator 目的地，底栏经 NavigationUI.setupWithNavController 切回起始页、或再点已选中的起始页标签。

## 例外与边界

- popUpTo 带 inclusive = true 时起始页也一起弹出，按重建返回栈处理，不适用本条

## 原因

非 inclusive 的 popUpTo 保留起始页、只弹它上面的页面；launchSingleTop 在弹栈后的栈顶已是同一目的地时不再叠加。只写 push 会把它叠在现有的详情页或同名页上，按返回先回到旧页；弹到一层再替换栈底会丢掉起始页，起始页是欢迎页时按返回回不到它。“不叠加”说的是返回栈不增加条目，不等于页面实例保留：Fragment 目的地的单顶命中保留条目，页面实例则看走不走单顶分支和 navigation-fragment 版本：单顶命中时 2.3.5 及以前和 2.5.2 起用新建的 Fragment 替换旧页，页内缓存、创建时读的设置和挑选的传感器来源都重来，目标原样保留旧页实例时，改完设置或定位开关后切回仍是旧值；2.4.0–2.5.1 不做 Fragment 事务，源端自己就保留原实例。NavigationUI 2.4.0 起默认的存取状态写法切回起始页签不走单顶分支，源端沿用原起始页实例、只重建视图，目标保留原页时要在页面可见时重做原来视图创建和恢复回调里的读取。

## 做法

1. 先按源端目的地的导航器类型决定栈顶同名时用哪个实例：XML 导航图里的 Fragment 目的地以同名新页替换栈顶（起始页、不带参数的跳转也一样），不保留旧页实例，前提是源端这一跳走单顶分支且 navigation-fragment 为 2.3.5 及以前或 2.5.2 起。不换实例的几种，目标保留原页：2.4.0–2.5.1 的单顶命中；NavigationUI 2.4.0 起的默认底栏写法（没传 saveState=false）切回起始页签（源端只重建视图，目标在页面可见时重读原视图回调里读的设置和来源）或停在起始页再点它（什么也不做）；应用给底栏另设了 reselected 监听时再点已选项（只走该监听）；Compose NavHost 目的地保留原页（带新参数时按换参数处理）；其他类型按其导航器实现核对。然后弹出起始页之上的全部页面（保留起始页这一层），再看栈顶：已是目标目的地时层数不变，否则 push；不用别的目的地顶掉起始页。用实际路由走一遍：起始页上方有详情页时，打开后按一次返回回到起始页；起始页就是该目的地时栈保持一层。

来源支持：3 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 androidx.navigation:navigation-runtime 2.0.0、2.4.0、navigation-runtime-android 2.10.2；navigation-common 2.4.0、navigation-common-android 2.10.2（均为 Google Maven 上的源码包）；2026-12-29 另核 androidx.navigation:navigation-fragment 2.0.0、2.1.0、2.2.0、2.3.5、2.4.0、2.4.1、2.4.2、2.5.0、2.5.1、2.5.2、2.5.3、2.6.0、2.7.0、2.7.7、2.8.0、2.10.2，navigation-runtime 2.1.0、2.2.0、2.3.5、2.4.0、2.4.2、2.5.0、2.5.1，navigation-common 2.4.0、2.4.2、2.5.0，navigation-ui 2.3.5、2.4.0、2.10.2，navigation-compose-android 2.10.2，com.google.android.material:material 1.5.0、1.14.0（均为 Google Maven 源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕androidx.navigation 的 NavController.navigate(…, navOptions) 先执行 popUpTo、再处理 launchSingleTop（navigation-runtime 2.4.0、2.10.2 相同）：popUpTo 从栈顶往下逐个弹出，直到遇到离栈顶最近的那个 popUpTo 目的地为止；调用方没写 inclusive（PopUpToBuilder 里它默认 false）或写 false 时这个目的地本身留在栈里，写 true 时连它一起弹出；popUpTo 的目的地不在返回栈里时一个也不弹（只打一行 Ignoring popBackStack 日志），导航照常往下走
- 〔原因 / 做法第 1 步〕androidx.navigation 的 launchSingleTop 只比较 popUpTo 弹完之后的栈顶（navigation-runtime 2.4.0、2.10.2），而且只在不走恢复状态分支时比较：navOptions 设了 restoreState、并且这个目的地已被记过已存返回栈时，不做栈顶比较，改为恢复记下的那段（记录来自此前带 saveState 的 popUpTo 或 popBackStack，也来自本次调用里非 inclusive、带 saveState 的 popUpTo 给它指向的目的地记的一笔：当时没东西可弹就记为空，恢复时什么也不放回）；其余情况下，栈顶条目的目的地 id 与要去的目的地相同时，不新增返回栈条目，栈顶这一条换成带新参数的同一条目（条目 id 和保存的状态不变，经 Navigator.onLaunchSingleTop 交给 Navigator），页面不重复；栈顶不是它时照常压入新条目，栈里更下面有同一目的地也不复用；2.10.2 对目标是导航图（NavGraph）的另按整段子层级比对。navigation-compose 第一个正式版是 2.4.0；2.0.0 的 NavController 自己不判断单栈顶，把 navOptions 交给各 Navigator.navigate 处理
- 〔适用情境 / 做法第 1 步〕ArkUI Navigation 的内容区在路由栈（NavPathStack）里没有 NavDestination 时显示 Navigation 首页（Navigation 自己的子组件），有 NavDestination 时显示栈顶那一页；栈里的 NavDestination 按索引从 0（栈底）往上排：NavPathStack.getAllPathName(): Array<string> 按这个顺序返回各页名称，size(): number 返回页数，都自 API 10
- 〔做法第 1 步〕NavPathStack.popToIndex(index: number, animated?: boolean): void（自 API 10，animated 自 API 11、默认 true）回退路由栈到 index 指定的那一页（索引从 0 开始，这一页成为栈顶，它上面的页面出栈）；popToIndex(index: number, result: Object, animated?: boolean): void（自 API 11）另外触发 onPop 回调传入 result（不支持 boolean）；popToName(name: string, animated?: boolean): number（自 API 10）回退到从栈底数第一个名为 name 的页并返回它的索引，栈里没有时返回 -1；clear(animated?: boolean): void（自 API 10）清除栈中所有页面，内容区回到 Navigation 首页
- 〔原因 / 做法第 1 步〕NavPathStack.pushPath(info: NavPathInfo, animated?: boolean)、pushPathByName(name: string, param: unknown, animated?: boolean)（都自 API 10，animated 默认 true）按默认的 LaunchMode.STANDARD 把页面压到栈顶，栈里已有同名页也再压一层；replacePath(info: NavPathInfo, animated?: boolean)（自 API 11）把当前栈顶页出栈并销毁、再把 info 指定的页入栈，栈里只剩一页时被换掉的就是栈底那一页；pushPath、replacePath 自 API 12 另有 (info, options?: NavigationOptions) 重载，按 options.launchMode 处理
- 〔原因 / 做法第 1 步〕LaunchMode（自 API 12；NavigationOptions.launchMode 默认 LaunchMode.STANDARD）：MOVE_TO_TOP_SINGLETON 从栈底向栈顶找同名页，找到就把它移到栈顶；POP_TO_SINGLETON 同样查找，找到就把它上面的页全部移除；两者找不到时和 STANDARD 一样，replace 操作找到时把最后的栈顶换成指定页；NEW_INSTANCE 不复用栈中同名实例、新建一页。这几种都按全栈同名查找，和只比较栈顶的 androidx.navigation launchSingleTop 不同
- 〔做法第 1 步〕连续调用多个 NavPathStack 栈操作方法时，中间过程被忽略，只显示最终的栈操作结果（文档的例子：在 Page1 上先 pop 再 push 一个 Page1，系统认为操作前和操作后的结果相同，不做任何操作；要强制再压一个 Page1 实例得设 LaunchMode.NEW_INSTANCE）；应用在后台时调用的栈操作，回到前台时才刷新
- 〔原因 / 做法第 1 步〕navigation-fragment 2.0.0–2.3.5 和 2.5.2 起（到 2.10.2），单顶命中 Fragment 目的地时 FragmentNavigator 新建一个 Fragment（2.0.0 用 Fragment.instantiate 按类名创建，2.1.0 起经 FragmentManager 的 FragmentFactory 创建）、replace 掉旧的（返回栈里有下层时先弹掉旧事务再把新事务入栈），起始页、不带参数都一样：旧实例的字段、它自己的 ViewModel 和视图状态不带到新实例；返回栈条目保留（有条目 id、SavedStateHandle、条目级 ViewModel 的版本里它们不变，2.0.0 的条目没有这些）。FragmentManager 状态已保存时这次调用被忽略（2.0.0–2.3.5 的 navigate 和 2.5.2 起的 onLaunchSingleTop 都是）
- 〔原因 / 做法第 1 步〕navigation 2.4.0–2.5.1 上，NavController 单顶命中只把栈顶返回栈条目换成带新参数的副本，再调 Navigator.onLaunchSingleTop；Navigator 基类里它只去调单目的地的 navigate（基类实现直接返回原目的地），这些版本的 FragmentNavigator 两个方法都不覆写：不提交任何 Fragment 事务，栈顶仍是原来的 Fragment 实例，新参数也不进它的 arguments
- 〔适用情境 / 做法第 1 步〕NavigationUI.onNavDestinationSelected（setupWithNavController 的底栏走它）自 navigation 2.4.0 起默认用 launchSingleTop=true、restoreState=true，菜单项没标 menuCategory="secondary" 时另带 popUpTo(导航图起始目的地, inclusive=false, saveState=true)；带 saveState=false 参数的重载不设 restoreState、不存状态；2.3.5 是 launchSingleTop 加非 inclusive 的 popUpTo 起始目的地，不存取状态。setupWithNavController 只设选中监听：NavigationBarView 没设 reselected 监听时，再点已选中项也会回调选中监听、再导航一次。默认写法下这类菜单项走不到单顶分支：非 inclusive、带 saveState 的 popUpTo 会把起始目的地自己记进已存返回栈（上方没东西可弹时记为空），恢复分支随即命中。所以切回起始页签只弹掉其上页面，起始页沿用原条目和原 Fragment 实例（视图重建），停在起始页时再点它什么也不做；其他页签切走时存起、切回时恢复（Fragment 按保存的状态新建实例），再点已选中的非起始页签是存起后立即恢复。起始页上方是应用自己压入、之前没这样记过时，点起始页签会把它们弹出又原样恢复。saveState=false 和 2.3.5 的写法下，切回或再点起始页签走单顶分支
- 〔做法第 1 步〕navigation-compose 2.10.2 的 NavHost 按返回栈条目 id 区分内容（AnimatedContent 的 contentKey 和状态保存都用它），ComposeNavigator 不覆写单顶回调：单顶命中后条目 id 不变，页面组合保留，只拿到带新参数的条目
- 〔做法第 1 步〕navigation-fragment 2.10.2 的对话框目的地单顶命中时，DialogFragmentNavigator 关掉旧的 DialogFragment，再新建一个显示
- 〔做法第 1 步〕ArkUI 里 NavPathStack.pop() 后接着 pushPath、pushPathByName 同名页，实现会把刚弹出那一页的 navDestinationId 接给新压入的项，文档也写明连续操作结果相同时不做任何操作：旧页实例保留。要换成新实例用 replacePath(info: NavPathInfo, animated?: boolean)（自 API 11；不从弹出过的页里找同名项），或 pushPath 时传 { launchMode: LaunchMode.NEW_INSTANCE }（自 API 12）
