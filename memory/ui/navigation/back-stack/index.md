# ui/navigation/back-stack

系统/页面返回（含 OnBackPressedDispatcher 后登记先问的回调分发到嵌入子页）、覆盖层关闭顺序、清栈重建与重复导航的净效果，底部 tab 的 popUpTo 返回语义与外部深链的清栈，唯一页面压在空 Navigation 首页上时根页的返回（按源端默认退到后台）；handleDeepLink 外部拉起时清栈并合成“起始页 + 目标页”；NavHost 起点在会重组的壳层里重算时的换图清栈；只带 launchSingleTop 导航到带参的同一目的地时栈顶的替换

[上一级](../index.md)

## 本级经验

- [NavHost 起点是会重组作用域里每次求值、会话内会变的表达式时，起点一变就换图清栈并以新起点重进：目标在等价时机重算起点，不冻结首压](lesson-43459cb01320674b2864.lesson.md)
  - 时机：规格提取与导航壳实现阶段，把 Compose NavHost 的 startDestination 映射成目标的首屏压栈和顶级切换回退基准，或推演会话内返回栈，且起点是在会重组的作用域里求值、没有 remember、读到的状态会话内会变的表达式时
  - 情境：源端 NavHost(startDestination = 读偏好或状态的函数) 写在会重组的壳层内容 lambda 里（抽屉、Rail、常驻抽屉），没有 remember，读到的标记在同一会话内会变（完成引导、登录）；目标用单个 Navigation + NavPathStack，首屏在空栈时压入，顶级切换以起点为 popTo 基准。
  - 例外：起点表达式被 remember 固定，或读到的状态在会话内不会变化时，一次压栈即可
- [popUpTo(起始页) 非 inclusive 加 launchSingleTop：保留起始页、弹掉其上页面，栈顶已是目标不增层，Fragment 页换新实例（底栏默认写法切回起始页、navigation 2.4.0–2.5.1 除外：保留原实例）](lesson-c0a3063ad2bbd242de3e.lesson.md)
  - 时机：导航实现与返修阶段，把底部导航（NavigationUI）、深链、桌面快捷方式或通知入口里带 popUpTo(startDestination) 与 launchSingleTop 的跳转映射到 NavPathStack 时
  - 情境：源端入口先处理优先级更高的分支（如带有效 ID 时直接进详情并返回），其余情况 navigate 到某目的地，带非 inclusive 的 popUpTo(startDestination) 与 launchSingleTop；目标起始页已在栈底，可能是欢迎页或某个 Tab，上面可能还压着详情页。也包括 XML 导航图加 FragmentNavigator 目的地，底栏经 NavigationUI.setupWithNavController 切回起始页、或再点已选中的起始页标签。
  - 例外：popUpTo 带 inclusive = true 时起始页也一起弹出，按重建返回栈处理，不适用本条
- [唯一页面被压在空的 Navigation 首页之上时，由栈底 NavDestination 自身的 onBackPressed 接管返回（不写在 @Entry 页，@Entry.onBackPress 收不到）：size()&lt;=1 时 moveAbilityToBackground 退后台、不出栈露出空白宿主；源端未覆写返回时按 Activity finish() 同时执行 onDestroy 的释放并复位页面实例态，参照设备实测为 HOT 恢复时才保留实例](lesson-efff93743d668b55b55a.lesson.md)
  - 时机：规格提取与入口装配阶段，为单 Activity 应用确定根页面的返回语义、搭建 Navigation 入口壳并决定首页放在 Navigation 内容区还是首次 push 时；页面转换阶段为首启引导页、主菜单等可能成为栈底的页面接返回时；把注入经验转成派工要求、确定栈底返回的生命周期效果时
  - 情境：安卓启动 Activity 未覆写 onBackPressed，也没有 OnBackPressedDispatcher、BackHandler 或 KEYCODE_BACK 处理（含 Compose NavHost 的起始目的地），返回键走 Activity 默认行为：默认 finish()，onDestroy 执行（如释放音乐、关闭数据源），实例态（输入框文字、所选值、播放位置）丢失，进程与静态单例保留；部分 Android 12+ 设备与启动方式下任务根 Activity 改为移到后台、onPause 存档、onResume 读档，以参照设备实测为准。目标按 Navigation + NavDestination 模板，用内容为空的 Navigation 首页在启动时 pushPathByName 压入唯一页面，或启动页已生成为 NavDestination、入口只能首次 push。也包括源端根 Activity 自己注册按状态启用的 OnBackPressedCallback（如锁屏时只提示、暂停预览时恢复、先关弹出面板），未消费时才走 Activity 默认行为，目标根页同样由入口 Navigation 首次 push。
- [底部 tab 的 popUpTo(start){saveState}、外部入口的 CLEAR_TOP，以及进程存活时从桌面图标再次拉起触发的路由跳板再分流，要拆出返回栈后果写成验收，并在 onBackPress、onNewWant 显式实现](lesson-39f137ee173e50363f79.lesson.md)
  - 时机：规格提取阶段描述底部 tab 切换和外部深链入口，或把 LAUNCHER 路由跳板 Activity（启动页按条件分流）映射为入口分流时；入口装配与实现阶段核对导航壳差异、接线 EntryAbility 与入口页时
  - 情境：源端 tab 切换用 navigate { popUpTo(startDestination){ saveState }; launchSingleTop; restoreState }，桌面卡片、通知等外部入口用带 FLAG_ACTIVITY_CLEAR_TOP/NEW_TASK 的 Intent 拉起主 Activity；目标端用单 Navigation 加下标或条件渲染切 tab，NavPathStack 承载详情页。也包括 LAUNCHER 路由跳板 Activity（未声明 launchMode 即 standard）按条件跳主页并带 CLEAR_TOP，任务根已被 TaskStackBuilder 等改写成主页：进程存活时从桌面图标再次进入，源端在任务顶新建跳板并重跑分流（首启进引导，否则清掉主页之上的页面回主页），从最近任务切回才保持原页；目标单例 UIAbility 再次拉起只回原页面栈。也包括目标宿主把各 tab（含起始 tab）都作为 NavDestination 压入 NavPathStack、用 pushPathByName/moveToTop 切换的情形。也包括通知或代理提醒的点击：源端 PendingIntent 用 FLAG_ACTIVITY_NEW_TASK|FLAG_ACTIVITY_CLEAR_TASK 回入口 Activity（应用在后台时也清掉原有页面、落在起始页），目标 wantAgent 只填包名与 abilityName，拉起默认 singleton 的 EntryAbility。
  - 例外：在 onNewWant 里再分流时，桌面图标重进以外的回前台也可能走到这里：实例已存在时，系统接口 missionManager.moveMissionToFront，以及 UIAbilityContext 的公开接口 showAbility、backToCallerAbilityWithResult（API 12 起），把 UIAbility 拉到前台都会触发 onNewWant。源端这些场景保持原页的，用 setOnNewWantSkipScenarios（API 20 起）在 onCreate 里跳过这三种场景，或在 onNewWant 里先判断是不是桌面图标拉起，再决定是否清栈回主页。
- [源端 popUpTo(根){inclusive=true} 加 navigate(根) 映射为 NavPathStack 重建，不用 pop() 代替](lesson-96c890012b26b5cb32cd.lesson.md)
  - 时机：规格提取、导航占位登记与接线阶段，映射删除、克隆、表单保存成功、抽屉选择或页内链接等带 inclusive popUpTo 的导航时
  - 情境：源端在操作完成后 navigate 到列表并 popUpTo 列表 inclusive，重建返回栈；目标用 Navigation + NavPathStack，列表是 Navigation 根内容。也包括调用点只调目的地共用的导航函数（XxxDestination.navigate 一类），popUpTo(navController.graph.id) { inclusive = true } 与 launchSingleTop 写在函数体里，去往起始目的地并带 ID、标签等参数，保存成功回调、抽屉选择、详情页里的链接等多个入口共用它；目标该页是栈里的 NavDestination，Navigation 首页为空。
- [源端只用 launchSingleTop 导航到带参的同一目的地时，栈顶是同名页用 replacePathByName 换参数，不再 push](lesson-15349dfca616a098b02f.lesson.md)
  - 时机：规格提取与接线阶段，把只带 launchSingleTop、没有 popUpTo 的 navigate 映射为 NavPathStack 操作，并写该入口的返回栈验收时
  - 情境：源端页面回调（如朗读定位到另一篇文章）在参数变化时调用目的地的 navigate 函数，NavOptions 只设 launchSingleTop = true，目的地是带 ID 参数的路由模式（detail/{id} 一类），调用常从同一目的地发起；规格或功能约定可能只写“ID 不同时跳转”，或写成一律 pushPathByName。目标用 Navigation + NavPathStack。
  - 例外：navigate 同时带 popUpTo 时，先按 popUpTo 的范围弹栈再比较栈顶：非 inclusive 的 popUpTo(起始页) 见 lesson-c0a3063ad2bbd242de3e，inclusive 的按重建返回栈处理（lesson-96c890012b26b5cb32cd）
- [源端对同一次成功有多条导航响应时，目标只保留一个导航出口，并按净效果定义返回栈](lesson-683d8f5070802c518020.lesson.md)
  - 时机：规格提取与接线阶段，把源页面对同一业务结果的多条响应（事件订阅里 finish、成功回调里 startActivity）翻译成目标 NavPathStack 操作时
  - 情境：源 Activity 对同一次成功既在全局事件订阅里关闭本页，又在回调里启动主页（可能带 FLAG_ACTIVITY_NEW_TASK）；全局管理器在回调前发布成功事件；目标由单一 NavPathStack 管理页面，Navigation 根内容可能是启动页。
  - 例外：只合并导航动作：全局成功事件的发布，以及其他订阅者对它的非导航处理（刷新登录态、更新数据等）照旧保留；去掉的只是本页订阅里对导航栈的出栈或入栈。；两条响应不是由同一次成功触发的（例如订阅的是另一个业务结果，或只在别的入口生效），各自保留，不合并。
- [源端对话框、底部弹层或下拉菜单改成页内覆盖层后，在宿主 onBackPressed 里自顶向下逐层关闭，全部关闭后才进未保存门禁或出栈](lesson-396d54479492828eeea3.lesson.md)
  - 时机：页面转换阶段，把源端 Dialog/AlertDialog/ModalBottomSheet/ExposedDropdownMenu（以及可能存在的 BackHandler）改写成 NavDestination 页内覆盖层、确定系统返回如何处理时
  - 情境：源页的对话框、底部弹层或下拉菜单以 onDismissRequest 关闭；源页可能另有 BackHandler 处理行内编辑器或未保存门禁，也可能完全没有 BackHandler。目标把这些弹层做成 NavDestination 内 Stack 条件渲染的覆盖层或由 activeDialog 一类状态驱动的组件，而不是自带返回关闭的弹窗机制，系统返回统一交给宿主。也包括源端 ContextMenu 窗口、ActionMode 多选态被改写成页面 @Local 浮层或选择态，页面是嵌入宿主的组件。也包括 View 体系 AlertDialog（默认可取消、带 setOnCancelListener）被写成自带蒙层的共享页内浮层组件，只接蒙层点击，页面的返回拦截不感知弹窗。
  - 例外：弹层改用自带返回关闭的弹窗机制（openCustomDialog、bindSheet、NavDestinationMode.DIALOG，以及 onWillDismiss 不设的 bindPopup 气泡等）时，由弹窗自身处理返回 - 源端的层不可按返回关闭（View 体系 setCancelable(false)、Compose 的 dismissOnBackPress = false）时，它可见期间按返回不关闭它、不走它的取消回调，这次返回也不传给下层页面：目标在它可见时 return true，但不调用关闭回调
- [源端用 NavController.handleDeepLink 处理外部拉起的深链时，目标清空 NavPathStack 并合成“起始页 + 目标页”返回栈，不在当前栈上 push](lesson-69229aa8c7b051229f26.lesson.md)
  - 时机：规格提取与入口接线阶段，把源端 handleDeepLink/navDeepLink 迁成 want 解析后的导航动作、决定打开深链后的返回栈时
  - 情境：源 Activity 在 onCreate、onNewIntent 或 LaunchedEffect(intent) 中调用 navController.handleDeepLink(intent)，目的地以 navDeepLink(uriPattern) 注册；外部链接经 VIEW intent 以新任务（FLAG_ACTIVITY_NEW_TASK）拉起宿主。目标由 UIAbility 的 onCreate/onNewWant 解析 want.uri 后操作 Navigation 的 NavPathStack；规格可能写成“在当前栈上 pushPathByName、目标已在栈顶则只更新参数”。
  - 例外：清栈合成只在 want 能匹配到某个注册的深链时做：匹配不到时（普通的桌面图标拉起、没注册的 uri），源端 handleDeepLink 直接返回 false，返回栈原样不动；目标端的 onCreate、onNewWant 遇到这类 want 也不 clear，保留当前页面栈。
- [源端经 TaskStackBuilder.addNextIntentWithParentStack(...).startActivities() 跳转时，按 Manifest 父链清栈重建 \[父…, 目标\]：目标 NavPathStack 先 clear 再依次 push 父页与目标，返回落到父页而非来源页](lesson-2986423250986124d039.lesson.md)
  - 时机：规格提取与基座实现阶段，把基类的父栈跳转方法（抽屉导航等）翻译成 NavPathStack 操作与返回验收时
  - 情境：源基类被多个页面继承，抽屉等跳转经 TaskStackBuilder 发起，Manifest 为目标声明 parentActivityName 或 PARENT_ACTIVITY；目标是单个 Navigation + NavPathStack，跳转可从栈底以外的任意宿主页发起；页面规格里可能有“pushPathByName（主页为根天然在栈底）”一类只在来源页是主页时成立的映射。
  - 例外：父链的根（主页）在目标端是 Navigation 自己的首页内容（Navigation 的子组件），而不是栈里的 NavDestination 时，clear 清掉栈里所有页面后显示的就是它，不再 push 主页，只依次 push 根以下的父页和目标；否则栈里会多出第二个主页。
- [源端返回按钮与 onBackPressed 执行同一逻辑时共用同一处理分支，按源端启动来源标志执行、不默认 pop；返回按钮直接调 super.onBackPressed()、finish() 时两路分开实现](lesson-f19632971e470d55c543.lesson.md)
  - 时机：页面转换阶段，把 Activity 的返回按钮点击（含 ActionBar Up 的 android.R.id.home 分支）与 onBackPressed 翻译成 NavDestination 的返回处理时；规格提取阶段为导航表写 Up 与系统返回行时
  - 情境：源 Activity 按启动来源标志（如 isFromSplash）改变返回行为：首启进入时返回会先执行补救动作（如添加默认城市）再进主页，其他来源才 finish；目标页用 NavPathStack 管理，返回按钮默认写成 pop()，系统返回未处理。 也包括源端返回按钮直接调 super.onBackPressed()、finish() 或跳转，绕过子类 onBackPressed 覆写里的分支（如先回跳上一项），与系统返回不是同一逻辑。
- [被 @Entry 页直接组合、未进入 Navigation 栈的子组件要拦截返回键时，由 @Entry.onBackPress 转调子组件登记的处理函数，多个登记方后进先出；@Entry 承载 Navigation 且栈内有 NavDestination 时，挂载点改为栈顶 NavDestination.onBackPressed](lesson-803ba029eea852122e77.lesson.md)
  - 时机：页面转换与接线阶段，为源端非根 Composable 里的 BackHandler/PredictiveBackHandler，或把 OnBackPressedDispatcher 的多级回调映射到 ArkUI 返回键钩子时
  - 情境：源端在抽屉宿主等非 Activity 根的 Composable 中按状态条件拦截返回（例如抽屉打开时先关抽屉）；目标端该组件不是 @Entry，由唯一的 @Entry 页直接组合，没有作为页面驻留在 Navigation 路由栈内。也包括源端 OnBackPressedDispatcher 按后登记先问分发（Activity 只登记壳层回调，选择模式等另登记回调），目标壳页的返回处理是封闭分支、嵌入的子页没有登记入口。
  - 例外：组件本身就是 @Entry 页、且没有承载内有页面的 Navigation 时，直接实现 onBackPress；组件位于 NavDestination 内容中（含被页面组合的 BasePage 等共享基座）时，返回先交该 NavDestination.onBackPressed，返回 false 即出栈，@Entry.onBackPress 不会被调用；由该 NavDestination 的 onBackPressed 转调基座的裁决函数，不在 @Entry 上兑现 - 要拦截返回的临时界面在目标用 CustomDialog 一类系统弹窗承载时，三键返回默认由弹窗自己关闭（注册 onWillDismiss 才会拦下），不必再登记进回调栈；只有改写成页面内状态浮层（按状态变量条件渲染）的菜单、选择模式才按做法第 3 步登记
