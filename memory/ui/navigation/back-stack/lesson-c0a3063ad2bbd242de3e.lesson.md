# popUpTo(起始页) 非 inclusive 加 launchSingleTop：保留起始页、弹掉其上页面，栈顶已是目标不增层，Fragment 页换新实例（底栏默认写法切回起始页、navigation 2.4.0–2.5.1 除外：保留原实例）

ID：`lesson-c0a3063ad2bbd242de3e` · 版本：4

[本主题](index.md)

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

## 来源（按需复核）

- [case-3b622fa53201cb445670](../../../../store/cases/case-3b622fa53201cb445670/ffe3ebbe11388b27eedfca0d0ac7b4e91ce5ad4086efd0171d33b9e24b5f657c.json) · 结论：diagnosis, recommendation:1
  卡片版本：`ffe3ebbe11388b27eedfca0d0ac7b4e91ce5ad4086efd0171d33b9e24b5f657c`
- [case-5a9555625b7f0603a3fc](../../../../store/cases/case-5a9555625b7f0603a3fc/7a75e93bf6948a3a5233be43b4905536c020f8754b1b3619eaacbb9bf980b9eb.json) · 结论：diagnosis, recommendation:1
  卡片版本：`7a75e93bf6948a3a5233be43b4905536c020f8754b1b3619eaacbb9bf980b9eb`
- [case-ab95b45f8aa8982a11c5](../../../../store/cases/case-ab95b45f8aa8982a11c5/20b3ceca7f7cdb4906791cff2ca3531a4f4eea446b8cb552358965633b886df7.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`20b3ceca7f7cdb4906791cff2ca3531a4f4eea446b8cb552358965633b886df7`
