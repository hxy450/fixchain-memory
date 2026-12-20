# 非 inclusive 的 popUpTo(起始页) 加 launchSingleTop：保留起始页、弹掉其上页面，栈顶已是目标就不再压栈

## 何时使用

导航实现与返修阶段，把深链、桌面快捷方式或通知入口里带 popUpTo(startDestination) 与 launchSingleTop 的跳转映射到 NavPathStack 时

## 适用情境

源端入口先处理优先级更高的分支（如带有效 ID 时直接进详情并返回），其余情况 navigate 到某目的地，带非 inclusive 的 popUpTo(startDestination) 与 launchSingleTop；目标起始页已在栈底，可能是欢迎页或某个 Tab，上面可能还压着详情页。

## 例外与边界

- popUpTo 带 inclusive = true 时起始页也一起弹出，按重建返回栈处理，不适用本条

## 原因

非 inclusive 的 popUpTo 保留起始页、只弹它上面的页面；launchSingleTop 在弹栈后的栈顶已是同一目的地时不再叠加。只写 push 会把它叠在现有的详情页或同名页上，按返回先回到旧页；弹到一层再替换栈底会丢掉起始页，起始页是欢迎页时按返回回不到它。

## 做法

1. 先弹出起始页之上的全部页面（保留起始页本身），再看栈顶：已是目标目的地就结束，否则 push；不替换起始页。用实际路由走一遍：起始页上方有详情页时，打开后按一次返回回到起始页；起始页就是该目的地时栈保持一层。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 androidx.navigation:navigation-runtime 2.0.0、2.4.0、navigation-runtime-android 2.10.2；navigation-common 2.4.0、navigation-common-android 2.10.2（均为 Google Maven 上的源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕androidx.navigation 的 NavController.navigate(…, navOptions) 先执行 popUpTo、再处理 launchSingleTop（navigation-runtime 2.4.0、2.10.2 相同）：popUpTo 从栈顶往下逐个弹出，直到遇到离栈顶最近的那个 popUpTo 目的地为止；调用方没写 inclusive（PopUpToBuilder 里它默认 false）或写 false 时这个目的地本身留在栈里，写 true 时连它一起弹出；popUpTo 的目的地不在返回栈里时一个也不弹（只打一行 Ignoring popBackStack 日志），导航照常往下走
- 〔原因 / 做法第 1 步〕androidx.navigation 的 launchSingleTop 只比较 popUpTo 弹完之后的栈顶（navigation-runtime 2.4.0、2.10.2），而且只在不走恢复状态分支时比较：navOptions 设了 restoreState、并且此前有带 saveState 的 popUpTo 为这个目的地存过返回栈时，不做栈顶比较，改为把存下的那段返回栈恢复上栈；其余情况下，栈顶条目的目的地 id 与要去的目的地相同时，不新增返回栈条目，栈顶这一条换成带新参数的同一条目（条目 id 和保存的状态不变，经 Navigator.onLaunchSingleTop 交给 Navigator），页面不重复；栈顶不是它时照常压入新条目，栈里更下面有同一目的地也不复用；2.10.2 对目标是导航图（NavGraph）的另按整段子层级比对。navigation-compose 第一个正式版是 2.4.0；2.0.0 的 NavController 自己不判断单栈顶，把 navOptions 交给各 Navigator.navigate 处理（各 Navigator 的做法未核）
- 〔适用情境 / 做法第 1 步〕ArkUI Navigation 的内容区在路由栈（NavPathStack）里没有 NavDestination 时显示 Navigation 首页（Navigation 自己的子组件），有 NavDestination 时显示栈顶那一页；栈里的 NavDestination 按索引从 0（栈底）往上排：NavPathStack.getAllPathName(): Array<string> 按这个顺序返回各页名称，size(): number 返回页数，都自 API 10
- 〔做法第 1 步〕NavPathStack.popToIndex(index: number, animated?: boolean): void（自 API 10，animated 自 API 11、默认 true）回退路由栈到 index 指定的那一页（索引从 0 开始，这一页成为栈顶，它上面的页面出栈）；popToIndex(index: number, result: Object, animated?: boolean): void（自 API 11）另外触发 onPop 回调传入 result（不支持 boolean）；popToName(name: string, animated?: boolean): number（自 API 10）回退到从栈底数第一个名为 name 的页并返回它的索引，栈里没有时返回 -1；clear(animated?: boolean): void（自 API 10）清除栈中所有页面，内容区回到 Navigation 首页
- 〔原因 / 做法第 1 步〕NavPathStack.pushPath(info: NavPathInfo, animated?: boolean)、pushPathByName(name: string, param: unknown, animated?: boolean)（都自 API 10，animated 默认 true）按默认的 LaunchMode.STANDARD 把页面压到栈顶，栈里已有同名页也再压一层；replacePath(info: NavPathInfo, animated?: boolean)（自 API 11）把当前栈顶页出栈并销毁、再把 info 指定的页入栈，栈里只剩一页时被换掉的就是栈底那一页；pushPath、replacePath 自 API 12 另有 (info, options?: NavigationOptions) 重载，按 options.launchMode 处理
- 〔原因 / 做法第 1 步〕LaunchMode（自 API 12；NavigationOptions.launchMode 默认 LaunchMode.STANDARD）：MOVE_TO_TOP_SINGLETON 从栈底向栈顶找同名页，找到就把它移到栈顶；POP_TO_SINGLETON 同样查找，找到就把它上面的页全部移除；两者找不到时和 STANDARD 一样，replace 操作找到时把最后的栈顶换成指定页；NEW_INSTANCE 不复用栈中同名实例、新建一页。这几种都按全栈同名查找，和只比较栈顶的 androidx.navigation launchSingleTop 不同
- 〔做法第 1 步〕连续调用多个 NavPathStack 栈操作方法时，中间过程被忽略，只显示最终的栈操作结果（文档的例子：在 Page1 上先 pop 再 push 一个 Page1，系统认为操作前和操作后的结果相同，不做任何操作；要强制再压一个 Page1 实例得设 LaunchMode.NEW_INSTANCE）；应用在后台时调用的栈操作，回到前台时才刷新
