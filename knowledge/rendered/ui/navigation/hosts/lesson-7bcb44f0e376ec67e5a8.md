# 子页打开时底栏等壳元素仍可见（子 Fragment 或导航图目的地）时映射为壳内回退栈，不做独立路由页

## 何时使用

壳层导航实现与页面形态决策阶段，为源端在内容区压栈加载、且子页期间底栏等壳元素仍可见的子 Fragment 或导航图目的地确定承载方式、返回与底部导航选中语义时

## 适用情境

源主 Activity 用 loadChildFragment（hide 加 add 加 addToBackStack）打开详情、搜索等子页，子页期间底栏与迷你播放条仍在，工具栏随栈深显示上箭头，带 navigationTag 时同步底栏选中；启动器构造时写入默认 extras。目标同时有 Navigation 路由与壳内容槽。也包括 Jetpack Navigation 形态：Activity 布局里 NavHostFragment 与底栏、FAB 并列（宿主常带等于栏高的底部内边距），导航图内的详情、设置类二级目的地打开时壳元素仍在；源端有“重选当前底栏项就弹出详情页”一类代码即说明如此。

## 例外与边界

- 返回时要回到上一页原来的样子：源端 hide 只隐藏上一页、不销毁，弹栈后显示的是同一个实例（输入、滚动位置、已加载的数据都在）；壳内容区若用 if/else 按 tag 切换，切走的分支组件会被删除、其中的状态随之丢失，需保留上一页的组件实例，或把要恢复的状态放在壳状态里随子栈一起记录。

## 原因

把子页做成 NavDestination 路由会离开壳（失去底栏与迷你条），改成清栈切页会丢失返回路径与上箭头；登记中的错误提示可能与规格冲突。

## 做法

1. 先看 Activity 布局与底栏监听，不只看导航图：逐个目的地写明打开后底栏、FAB、提示条是否仍在，仍在的由壳内容区承载，不做整页 router 页面，也不做包住整个壳的根 Navigation 的 NavDestination。壳状态维护子回退栈（入栈记录上一页 tag 与参数），清栈入口清空它；返回键与上箭头先弹子栈，再走默认页、抽屉、退出分支；navigationTag 非空时覆盖底栏选中。
2. 页面元数据为子组件且源经 loadChildFragment 打开的页，转换为以 @Param 接参数的可嵌入组件，由壳内容区按 tag 承载，不以已存在页面的先例覆盖。
3. 调用点按源 API 区分 loadFragment（清栈并持久化）与 loadChildFragment（压栈）；映射启动器时核对构造器写入的默认 extras；登记提示与规格冲突时以规格为准。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 android-36.1 的源码；androidx.navigation:navigation-fragment 2.9.5、androidx.fragment:fragment 1.8.9、com.google.android.material:material 1.5.0 与 1.14.0（源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕FragmentTransaction.addToBackStack 让事务在提交后被记住，之后从回退栈弹出时反向执行这次事务的操作（框架 android.app 版）
- 〔适用情境 / 原因〕FragmentTransaction.hide 只隐藏一个已存在、视图已加到容器里的 Fragment，不销毁它（框架 android.app 版）
- 〔做法第 3 步〕Intent.getBooleanExtra(name, defaultValue) 返回此前 putExtra 放入的值；没有放入该键时才返回 defaultValue
- 〔适用情境〕Jetpack Navigation 的 Fragment 目的地跳转时，FragmentNavigator 用 replace 换掉 NavHostFragment 容器里的 Fragment，非起始目的地再 addToBackStack；容器之外的视图（如与它并列的底栏、FAB）不在这次事务里
- 〔适用情境〕被 replace 换下且事务进了回退栈的 Fragment 不销毁实例、只销毁视图，弹栈返回时重新建视图（与 hide 保留原视图不同）
- 〔适用情境 / 做法第 1 步〕Material 的 NavigationBarView 设了 setOnItemReselectedListener 时，点当前已选中的项只回调重选监听；没设时回调的是选中监听（material 1.5.0 与 1.14.0 相同）
- 〔做法第 1 步〕ArkUI Tabs 的 onChange 只在页签切换后触发；onTabBarClick(event: Callback<number>)（API 10 起）在页签被点击时触发并给出被点页签的索引，和当前索引相等即是重选
- 〔做法第 1 步〕二级页做成独立的 router 页面时，打开后主页面的底栏和悬浮按钮在设备上整个被盖住
- 〔做法第 1 步〕Navigation 是路由容器组件，可以挂在页面里任意位置、叠加或嵌套，页面切换在容器内进行；其 mode 默认 NavigationMode.Auto，组件宽度达到 600vp（API 10 起）时分栏显示，要固定单栏写 mode(NavigationMode.Stack)
