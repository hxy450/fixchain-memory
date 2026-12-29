# ui/navigation/hosts

Navigation/@Entry宿主与页面注册（含根 Navigation 默认标题栏与工具栏、包住导航宿主的 SideBarContainer 抽屉壳的内置控制按钮，自绘抽屉对源端默认侧滑与拖动归位的承接）、嵌入页取栈、单 Activity 壳内 loadChildFragment 子页的壳内回退栈与嵌入承载、半透明卡片式 Activity 的透明 DIALOG 路由、路由跳板和跨页面共享生命周期，外部入口（推送、快捷方式）宿主导航执行器的可用性守卫；NavHost 四向自定义转场到 customNavContentTransition 与页面绑定，导航目的地内 LocalLifecycleOwner 的 ON_STOP/ON_RESUME 接到 onHidden/onShown；Activity 切换转场（overridePendingTransition(0,0) 与未调用时的主题默认窗口动画）；单容器 Fragment 事务（replace+addToBackStack、popBackStack、finish）与 Activity/Fragment 生命周期回调到 NavPathStack、NavDestination 的映射；共享标题栏 AttributeModifier 与页面自设 menus/title 的冲突；Activity 前后台回调在非 @Entry、非 NavDestination 页面上的挂点；嵌入内容模式覆写宿主共享栏后的恢复

[上一级](../index.md)

## 本级经验

- [Activity 前后台回调迁到非 @Entry 页面时不挂 onPageShow/onPageHide，经 UIAbility 前后台事件转发](lesson-07314584ed8ed0272dde.lesson.md)
  - 时机：执行编排派工与跨文件接线阶段，把源 Activity 的 onStart/onPause/onStop（保存进度、停播、续播）映射到 ArkUI 页面挂点时
  - 情境：源端单个 Activity 在 onStart 初始化、onPause 保存、onStop 释放，返回退出与按 Home 都走这组回调；目标把该页做成 Navigation 首页内容或 @Entry 页里的普通子组件（不是 @Entry，也不是 NavDestination），派工或实现把保存与停播写在 onPageShow、onPageHide 或 aboutToDisappear 上。
  - 例外：页面本身是经 router 进入的 @Entry 页：onPageShow/onPageHide 随页面显隐与应用前后台触发，可以直接挂；页面是 NavDestination：应用内覆盖与退后台按 onShown/onHidden 处理，见 lesson-19dd006e049c3f9d7563
- [Fragment 事务与生命周期迁到 Navigation：按调用点与覆盖类型逐条映射，不压成同步 pop 与 onShown/onHidden](lesson-dedd435cae5c3c976be2.lesson.md)
  - 时机：规格提取与页面实现阶段，把单 Activity 的 FragmentTransaction（replace+addToBackStack、popBackStack(Immediate)、finish）与 onPostCreate、onResume、onPause、onStop、onActivityCreated、onDestroyView 等回调映射到 NavPathStack 与 NavDestination 时
  - 情境：源 Activity 用一个 fragment_container 承载列表与详情 Fragment：切换时 replace（每次新建 Fragment）并 addToBackStack，详情返回走 popBackStack，外部入口直达时 finish()；Fragment 依赖 onActivityCreated→init 在每次视图创建时重建界面，onResume/onPause 负责注册与挂起。目标用 pushPathByName/pop 与 NavDestination 的 onShown/onHidden/onReady，同名页面可能被栈复用。
  - 例外：源端以 hide + add 叠加子 Fragment、视图不销毁时，不套用视图重建分支；「replace 恒新实例」以源端每次 replace 都新建 Fragment 为前提；调用点传入的是缓存复用的同一个 Fragment 对象时，返回后实例字段仍在、只重建视图，按这一点映射，不改成 NEW_INSTANCE 新建页面。；用 VisibilityChangeReason 区分覆盖类型要求 API 21 及以上；工程最低 API 低于 21 时 onShown、onHidden 不带这个参数，只用 navDestinationSwitch 的目标页与窗口焦点事件区分。
- [NavDestination 套用共享标题栏 AttributeModifier 时，修饰器管的 menus、title 只经其选项传入，页面不再调同名方法](lesson-1b28b7903777ede80b7a.lesson.md)
  - 时机：界面实现阶段，在已套用共享标题栏 AttributeModifier 的 NavDestination 上接入源工具栏菜单（含溢出菜单）或改标题时
  - 情境：共享 AttributeModifier 在 applyNormalAttribute 里统一设置 NavDestination 的 title、menus（未传菜单项时设为空数组）与返回键；源页面工具栏有多项 showAsAction 菜单与溢出菜单（如加入历史、复制、导出到文件、亮屏），页面准备另用 .menus(@Builder) 自绘按钮与 bindMenu。
- [NavHost 的 enter/exit/popEnter/popExit（或 NavDisplay 的 transitionSpec）自定义转场迁到 Navigation：用 customNavContentTransition 驱动，各页把位移、透明度与缩放绑到共享转场状态](lesson-9de3322165e533d6b790.lesson.md)
  - 时机：规格提取、计划派工与界面实现阶段，把 Compose NavHost（或目的地）上的 enterTransition/exitTransition/popEnterTransition/popExitTransition 落到 ArkUI Navigation 时；把 Navigation 3 NavDisplay 的 transitionSpec/popTransitionSpec 落到 ArkUI Navigation、决定本次实现还是登记延期时
  - 情境：源端 NavHost 定义四向自定义转场（scaleIn/scaleOut、slideIn/slideOut、tween 时长与延迟等）；目标为 Navigation + NavDestination，在已观察的 API 中 customNavContentTransition 回调拿到的 NavContentInfo 不提供页面的 opacity、translate 属性；规格或派工可能写“customNavContentTransition 或默认转场”二选一，验收只核转场常量是否与源相等。也包括 NavDisplay 对 push 与 pop 都用 fadeIn(tween(时长, delayMillis, 缓动)) togetherWith fadeOut(tween(...))，参数已写进 facts、规格或验收项；写者以“需要改各目的页文件”或“辅助文件尚不存在”为由先用默认转场，再登记 deferred-work。
  - 例外：决策记录以编号批准采用系统默认转场，并写明差异
- [SideBarContainer 承接源端抽屉、源端无悬浮切换钮时显式写 showControlButton(false)：默认内置按钮会盖住左上角返回键](lesson-018324ca86305ee5c669.lesson.md)
  - 时机：界面实现阶段，把源端模态抽屉（Compose ModalNavigationDrawer、DrawerLayout）映射为 ArkUI SideBarContainer 并编写其属性链时；规格提取阶段写抽屉转换决策时
  - 情境：源端抽屉只经页内导航图标回调（openDrawer、汉堡键）或边缘手势打开，内容之上没有常驻的切换按钮；目标用 SideBarContainer（常见 Overlay 类型）包住 Navigation 等内容宿主，被包裹页面在左上角有返回键或菜单键。
  - 例外：源端确有常驻在内容之上的抽屉切换按钮时，保留内置按钮，并按源端位置与图标设置 controlButton 样式；关掉内置按钮后，源端的每个打开入口都要在目标留下对应实现：页内菜单键改写 showSideBar 绑定的状态，并用 $$ 双向绑定或 onChange 把组件自己造成的显隐变化（分割线拖拽触发 autoHide、按尺寸自适应）同步回这个状态，否则下一次点菜单键开不出侧栏；源端的边缘手势 SideBarContainer 默认不提供，showSideBarWithGesture 自 API 26 起才有（超出本机 SDK 的 API 23），默认 false。
- [main_pages.json 只登记经 router 进入或由 loadContent 按路径加载的 @Entry 页：被 Tabs/父页导入的子组件与 @CustomDialog 不登记，10905402 与 @Entry+export 警告先判定角色](lesson-c4a6eaaf6a22c0b8823f.lesson.md)
  - 时机：入口装配阶段写 main_pages.json 路由登记时；编译修复遇到“登记页面须有且仅有一个 @Entry”（10905402）或“export struct with @Entry”警告时
  - 情境：源端单 Activity 以底部导航承载多个 Fragment，另有 DialogFragment 与经导航跳转的二级页；目标主页面用 Tabs/TabContent import 并实例化页面 struct，弹窗写成 @CustomDialog，这些文件都放在 pages/ 目录；工程用 main_pages.json 登记路由页。工程改用 Navigation 路由时，经 NavPathStack 进入的 NavDestination 子页注册在 navDestination 映射或系统路由表 router_map.json 里，同样不是 main_pages 的登记对象，不为它们补 @Entry；main_pages 只留按路径加载的入口页和仍经 router 进入的页。
- [一进入就无条件跳转并 finish 的 Activity 是路由跳板：目标按同样条件直达实际页面，不把它的布局做成可见页](lesson-0b72c197ea20fbe6f277.lesson.md)
  - 时机：页面转换阶段迁移入口类 Activity、以及调用方为 Intent(X) 确定目标路由时
  - 情境：Android Activity 在 onCreate/initView 开头按条件 startActivity 到另一页并立即 finish()（如登录入口按配置转到短信登录或一键登录），它的布局文件仍含可渲染的按钮；多个调用方以 Intent 指向这个跳板 Activity。只在 onCreate/initView 的每条分支都 startActivity 并 finish()、用户在任何条件下都看不到它的布局时才算跳板；若有分支不跳转、留下显示布局（如条件不满足时停在本页），这个布局仍是可见页，照常转换，只把跳走的分支按跳板处理。
- [入口页 Navigation 宿主：NavDestination 首屏只在 navDestination 映射中注册并在空栈时压入同一栈，不作根内容；隐藏 navBar 时初始栈必须非空；.navDestination 直接传 @Builder](lesson-8953e390416a80d7dd8c.lesson.md)
  - 时机：入口页实现或收尾接线阶段，创建 Navigation 宿主、决定首屏放在根内容还是压栈、编写 navDestination 分发时；为根 Navigation 决定是否设 hideNavBar 时
  - 情境：目标入口页用 Navigation + @Provider NavPathStack 承载路由；首屏（启动页等）写成返回 NavDestination 的组件，在 onReady 取栈并按启动决策 pushPathByName 下一页；目的地由 @Builder 映射分发。也包括启动页以 NavDestination 为根、已在 pageMap 注册，入口却把它放进 Navigation 内容槽并加 hideNavBar(true)，初始栈为空；或首屏页依赖 onShown、onResult、onBackPressed（如接收文件选择结果），却作为 Navigation 首页内容承载。
  - 例外：首屏是普通组件（不返回 NavDestination）、作为 Navigation 根内容常驻，且不依赖 NavDestinationContext 取栈
- [半透明卡片式 Activity 迁移为透明 DIALOG 路由，遮罩只作页内一层](lesson-22c2a8f0e6b782b95448.lesson.md)
  - 时机：界面实现与规格提取阶段，迁移 windowIsTranslucent 主题的卡片式 Activity 及其内嵌子页时
  - 情境：源主题 windowIsTranslucent=true、windowBackground 透明、backgroundDimEnabled=true，以卡片内的容器承载 Fragment；目标为 Navigation/NavDestination。
  - 例外：改成 DIALOG 路由后，下层页面原来在卡片关闭时要做的处理不能丢：源端半透明 Activity 盖在上面时下层只失去焦点、仍处于可见状态，回到前台只走 onResume；目标 DIALOG 页进出不触发下层的 onShown、onHidden，只触发 onActive、onInactive（API 17 起），这类刷新挂在 onActive，不挂 onShown。
- [外部入口的宿主导航守卫按“目标已注册或路由命中”判断，不用导航栈成员检查](lesson-1b05b8d5cc528d5dc5bc.lesson.md)
  - 时机：入口接线阶段，为推送、桌面快捷方式、通知点击等外部 Want 编写宿主导航执行器（路由器回调里的 pushPathByName）的可用性守卫时
  - 情境：源端跳转前用 isIntentAvailable 一类判断目标是否可用；目标由单一 EntryAbility 加 Navigation pageMap 承载，外部 Want 冷启时暂存、热启时直跳，由宿主页 pushPathByName 入栈；守卫可能先写在跨切片草稿里，再被复制到闪屏页、主页等多个宿主。
- [子页打开时底栏等壳元素仍可见（子 Fragment 或导航图目的地）时映射为壳内回退栈，不做独立路由页](lesson-7bcb44f0e376ec67e5a8.lesson.md)
  - 时机：壳层导航实现与页面形态决策阶段，为源端在内容区压栈加载、且子页期间底栏等壳元素仍可见的子 Fragment 或导航图目的地确定承载方式、返回与底部导航选中语义时
  - 情境：源主 Activity 用 loadChildFragment（hide 加 add 加 addToBackStack）打开详情、搜索等子页，子页期间底栏与迷你播放条仍在，工具栏随栈深显示上箭头，带 navigationTag 时同步底栏选中；启动器构造时写入默认 extras。目标同时有 Navigation 路由与壳内容槽。也包括 Jetpack Navigation 形态：Activity 布局里 NavHostFragment 与底栏、FAB 并列（宿主常带等于栏高的底部内边距），导航图内的详情、设置类二级目的地打开时壳元素仍在；源端有“重选当前底栏项就弹出详情页”一类代码即说明如此。
  - 例外：返回时要回到上一页原来的样子：源端 hide 只隐藏上一页、不销毁，弹栈后显示的是同一个实例（输入、滚动位置、已加载的数据都在）；壳内容区若用 if/else 按 tag 切换，切走的分支组件会被删除、其中的状态随之丢失，需保留上一页的组件实例，或把要恢复的状态放在壳状态里随子栈一起记录。
- [嵌入内容模式（如归档浏览）覆写宿主共享的位置栏或标题时，在切回主内容的公共入口按当前状态重算，不只在某个退出回调里恢复](lesson-0d15a8b60a9450a29e4d.lesson.md)
  - 时机：界面实现阶段，把在宿主页内换入的子内容（子 Fragment、内容模式）接入宿主共享的位置栏、标题等显示状态，并编写它的各条退出路径时
  - 情境：源端子 Fragment 通过宿主 Activity 共用的栏（如底栏 updatePath）显示自己的路径，退出后宿主在刷新菜单等时机按当前目录重设；目标把栏做成宿主页面变量，由子内容回调直接覆写，而主内容到栏的同步依赖只在值变化时才触发的监听（@Monitor）。
- [嵌在 Swiper/Tabs 里的页面组件只用 @Consumer 注入的根 NavPathStack，不在 onReady 用 context.pathStack 覆盖](lesson-1cebb531c991239d2691.lesson.md)
  - 时机：页面转换与主壳接线阶段，为由主页 Tab/Swiper 承载的 Fragment 页确定导航栈来源、编写 onReady 时；把已有页面接入主页 Swiper/Tabs 时
  - 情境：Android 主 Activity 用 ViewPager/底部 Tab 承载多个 Fragment；目标由入口页 Navigation 以 @Provider 提供根 NavPathStack，主页 Swiper 嵌入各 Tab 页组件，子页用 @Consumer('navPathStack') 取栈，外层仍保留 NavDestination 与 onReady；工程里经 pushPathByName 压栈的页面普遍在 onReady 写 this.navPathStack = context.pathStack。
  - 例外：页面本身经 pushPathByName 压入根栈、不在 Swiper/Tabs 子树内时，onReady 的 context.pathStack 就是根栈，该赋值无害；删赋值只在本页已经用 @Consumer('navPathStack') 接到入口页 @Provider 的根栈时成立；删时保留这个注入和 onReady 里读 pathInfo.param 的部分。本页没有注入、只靠这行赋值拿栈时，先补上注入再删，不能只删
- [根 Navigation 只作路由容器时显式隐藏默认标题栏和工具栏](lesson-69e07207a06a8a8a7ba9.lesson.md)
  - 时机：界面实现阶段，为入口页根 Navigation 编写属性链时
  - 情境：源端外壳没有系统标题栏或工具栏（如 Compose Scaffold 只传自绘 bottomBar 与 snackbarHost），目标以 @Entry 页的 Navigation 作根路由容器，承载 tab 内容和自绘底栏，详情页走 NavDestination。根 Navigation 若用 title 或 toolbarConfiguration 承载源端确实有的标题、底部导航项，那一栏不隐藏，只隐藏没有承载内容的栏；用系统标题栏显示标题和返回钮的 NavDestination 也不加 hideTitleBar。
- [源 Activity 或其基类 onCreate 调 overridePendingTransition(0,0) 时，“进入无转场”是目的地页的属性：进入该页的每条路由（按钮跳转、引导完成、启动分流、抽屉）都关闭转场；未调用时按主题默认窗口动画写目标转场，不留目标默认横滑](lesson-9886f489045488c8b454.lesson.md)
  - 时机：规格提取阶段写页面规格与路由契约时；实现阶段写 pushPathByName/replacePathByName 时；规格提取阶段把 startActivity/finish 映射为路由契约、决定页面切换动画时
  - 情境：源 Activity 或所继承的基类在 onCreate 调 overridePendingTransition(0,0)；目标用 Navigation 的 push/replace 进入该页，进入路径不止一条，规格可能只把转场禁用挂在抽屉基座等某一条路径上。只有调用写在目的地自己或基类的 onCreate 里才算目的地属性；调用方在某次 startActivity 或 finish 之后紧接着调的 overridePendingTransition 只管那一次切换，按那一条路由写 animated=false，不推广到进入该页的其他路由。 也包括源端多个 Activity 用 startActivity 线性跳转、按返回 finish，源码没有 overridePendingTransition，styles 也没覆盖 windowAnimationStyle；目标 router.pushUrl 的 @Entry 页或 Navigation 页未写转场，系统默认横向滑入滑出。
- [源工具栏无返回键、标题居中或带右侧动作时，用 hideTitleBar 加页内头部，不塞系统标题栏的 title/menus 槽](lesson-d1cf63055d6991eeb2b5.lesson.md)
  - 时机：界面实现阶段，把源页面工具栏（标题、动作按钮、有无返回键）落成 NavDestination 系统标题栏或页内头部时；验证或返修发现自定义标题槽运行期为空时
  - 情境：源页面头部是自定义工具栏（如 Ionic iOS 模式的 IonToolbar：居中图标加标题、slot=end 一组图标按钮、没有 IonBackButton），目标页是 Navigation 下 push 的 NavDestination，需要在系统标题栏 title/menus 的 CustomBuilder 槽与 hideTitleBar(true) 后在内容区自绘头部之间选择。
  - 例外：源头部与系统标题栏语义一致（有返回键、普通文本标题、无自定义动作区）时，直接用 .title() 字符串标题；源工具栏有返回键（上箭头），只是标题居中或带右侧动作而改用页内头部时，头部里要画出这个返回键并接到出栈：hideTitleBar(true) 会把系统标题栏连同其中的返回键一起隐藏，「不附加返回键」只针对源端本来没有返回键的页面。
- [源端 ModalNavigationDrawer/DrawerLayout 未关手势时，写全并实现正文侧滑打开与拖动归位，打开手势绑在常驻根容器](lesson-5249cdea779741d6e957.lesson.md)
  - 时机：页面规格提取阶段填写抽屉面板的触发入口与关闭方式时，以及界面实现阶段用覆盖层或条件挂载实现抽屉并绑定手势时
  - 情境：源端用 Compose ModalNavigationDrawer（未传 gesturesEnabled = false）或 DrawerLayout（未调用 setDrawerLockMode 锁定）承载导航抽屉，源码里没有手势代码，侧滑打开、跟手拖动与松手归位来自框架默认；目标用 Stack 覆盖层或自绘侧栏，而不是自带手势的系统容器。
  - 例外：源端传了 gesturesEnabled = false 或用 setDrawerLockMode 锁定抽屉时，不做侧滑打开与拖动，其余开合方式照源端在该配置下的行为保留：ModalNavigationDrawer 在 gesturesEnabled = false 时点遮罩也不关闭；DrawerLayout 锁定后自身的返回处理不再关闭抽屉（它本身持有焦点收到返回键时，只要有抽屉可见就把返回键吞掉），点遮罩在 LOCK_MODE_LOCKED_CLOSED 下仍关闭、在 LOCK_MODE_LOCKED_OPEN 下不关闭
- [源端一个 Composable 内多屏共享的清理，拆成多页面后归属外层生命周期，切屏不释放](lesson-2ed8c21943925bf0ae9a.lesson.md)
  - 时机：规格提取与计划阶段，把源端 DisposableEffect/onDispose 等清理映射成目标多页面的生命周期契约时；实现阶段把共享服务的 stop/dispose 挂到页面回调时
  - 情境：源端单 Activity 在同一个 Composable 里用状态变量切换多个屏幕，播放器等资源和 DisposableEffect 清理挂在这个外层 Composable；目标端拆成 Navigation 下的多个页面，共享服务需要重新确定由哪一层、在什么时机停止和释放。
  - 例外：源端清理本就挂在单个屏幕自己的 Composable 上，切屏即离开组合，此时按该屏对应页面的退出处理；这条只管随外层 Composable 离开组合才触发的清理（onDispose 一类）；源端切屏入口里自己显式停止或取消的（切屏回调里直接调 stop()、cancel()），目标对应的导航动作照样停止，不因“切屏不释放”删掉
- [源端在导航目的地内用 LocalLifecycleOwner 观察 ON_STOP/ON_RESUME 时，owner 是返回栈条目：导航离开与退后台都要触发，目标按 onHidden/onShown 接线；销毁前只补调幂等停止入口，源端 onDestroy 不存档就不在 aboutToDisappear 存档或计时](lesson-19dd006e049c3f9d7563.lesson.md)
  - 时机：规格提取阶段翻译 LifecycleEventObserver 的 ON_STOP/ON_RESUME 触发契约时；页面实现阶段把引擎或服务暴露的 onStop/onResume 一类入口、或源 Activity 的存档时机接到 NavDestination 生命周期时
  - 情境：源 Composable 用 DisposableEffect(LocalLifecycleOwner.current) 注册 LifecycleEventObserver，ON_STOP 时移交后台服务、暂停或保存，ON_RESUME 时取回；该 Composable 位于 navigation-compose 的目的地内。目标页面是 NavDestination，引擎是普通类，需由页面在 onShown/onHidden/aboutToDisappear 中显式调用入口；规格可能把触发写成“退后台/前后台切换”。也包括源 Activity 只在 onPause、onBackPressed、onSaveInstanceState、Up 存档，onDestroy 不存档，存档按 now − startingTime 累计时长或写统计；目标页可能在隐藏很久后才被清栈销毁（桌面图标重进、popToIndex、replace）。
  - 例外：观察者挂在 Activity 或 ProcessLifecycleOwner 上：只对应应用前后台，按 Ability 或应用前后台回调接线；源端在 onDestroy 或 finish 路径里本来就存档、计时或写统计：目标在 aboutToDisappear（或出栈路径）里的同一副作用照源端保留，不按这条删掉；这条只禁止新增源端销毁时不做的副作用
- [路由表只注册以 NavDestination 为根的组件：Tab 内容组件兼作路由目标时由路由侧包一层帧](lesson-6c474c15ac28fca733a1.lesson.md)
  - 时机：导航壳与路由表收口阶段，往 navDestination 映射的槽位填目标组件时
  - 情境：同一个页面组件既嵌在底栏 Tab 里作内容组件（build 根是 Column 等普通容器），又是深链或按钮跳转的路由目标；路由表按 struct 名把它直接挂进 pageMap。改法只在路由侧加帧：被包的 Tab 内容组件本身保持原样（根节点不改成 NavDestination），它在 Tab 里的嵌入用法不变。
