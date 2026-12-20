# ui/navigation

页面导航：先确定宿主和注册方式，再处理参数与跳转契约，或返回键与栈变更；同窗口 push 替代另起 Activity 时的窗口方向切换与恢复。宽屏下的列表-详情分栏与自适应导航结构见 adaptive。

[上一级](../index.md)

## 子主题

- [adaptive](adaptive/index.md) — 宽窗自适应导航结构：列表-详情分栏的进入条件、各目的地的 pane 角色（列表、详情、全宽 push）与无详情时的占位，分栏宽度阈值的来源
- [back-stack](back-stack/index.md) — 系统/页面返回（含 OnBackPressedDispatcher 后登记先问的回调分发到嵌入子页）、覆盖层关闭顺序、清栈重建与重复导航的净效果，底部 tab 的 popUpTo 返回语义与外部深链的清栈，唯一页面压在空 Navigation 首页上时根页的返回（按源端默认退到后台）；handleDeepLink 外部拉起时清栈并合成“起始页 + 目标页”；NavHost 起点在会重组的壳层里重算时的换图清栈；只带 launchSingleTop 导航到带参的同一目的地时栈顶的替换
- [hosts](hosts/index.md) — Navigation/@Entry宿主与页面注册（含根 Navigation 默认标题栏与工具栏、包住导航宿主的 SideBarContainer 抽屉壳的内置控制按钮，自绘抽屉对源端默认侧滑与拖动归位的承接）、嵌入页取栈、单 Activity 壳内 loadChildFragment 子页的壳内回退栈与嵌入承载、半透明卡片式 Activity 的透明 DIALOG 路由、路由跳板和跨页面共享生命周期，外部入口（推送、快捷方式）宿主导航执行器的可用性守卫；NavHost 四向自定义转场到 customNavContentTransition 与页面绑定，导航目的地内 LocalLifecycleOwner 的 ON_STOP/ON_RESUME 接到 onHidden/onShown；Activity 切换转场（overridePendingTransition(0,0) 与未调用时的主题默认窗口动画）；单容器 Fragment 事务（replace+addToBackStack、popBackStack、finish）与 Activity/Fragment 生命周期回调到 NavPathStack、NavDestination 的映射；共享标题栏 AttributeModifier 与页面自设 menus/title 的冲突；Activity 前后台回调在非 @Entry、非 NavDestination 页面上的挂点；嵌入内容模式覆写宿主共享栏后的恢复
- [parameters](parameters/index.md) — 跳转契约：点击接导航、路由名与参数、默认值/有效性、多个来源入口，以及跳转前共享状态的交接。；pushPathByName 参数与目标页 instanceof 判型的名义匹配，子页 pop(result) 与来源页 onPop 的回传配套；本应用 Activity 自己处理的 MIME 在应用内路由；带筛选参数回到栈里已挂载列表页（popToName）时状态的写入

## 本级经验

- [把“另起 Activity”的跳转翻成同窗口 push 时补方向隔离：横屏可触发的入口先切到目标页方向，返回后恢复原方向再续做](lesson-17b47c23f2d25008c808.lesson.md)
  - 时机：交互实现阶段，把 Android 启动独立 Activity 的跳转（如登录拦截）翻译成同窗口 Navigation push，该入口在横屏界面也能触发、而目标页只按竖屏设计时
  - 情境：源端页面可在运行时切横屏（setRequestedOrientation），并在其中调用 startActivity、userService.login 等另起页面；目标用 Navigation 在同一窗口 push，方向由 window.setPreferredOrientation 在窗口级控制，目标页按竖屏设计。
  - 例外：目标页该用的方向以源端被启动 Activity 自己的方向声明为准（清单里的 android:screenOrientation）；源端被启动的 Activity 也允许横屏、目标页同样适配横屏时，不切方向，也不改动原页面的方向设置。
