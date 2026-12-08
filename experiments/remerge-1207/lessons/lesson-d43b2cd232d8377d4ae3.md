<!-- lesson-d43b2cd232d8377d4ae3 · 由 lesson-39f137ee173e50363f79 那组卡重新归并 · 新建 -->

# 顶级标签切换用非 inclusive 的 popUpTo(起点) 时，索引切换须补上系统返回起点

## 何时使用

为 Android 顶级标签或侧栏编写导航验收，或把同一导航图改成 ArkUI 壳内按索引切换时。

## 适用情境

源端切顶级入口时用 Kotlin NavOptions、Java Builder、导航 XML 或 NavigationUI，对当前栈执行已在栈内的共同起点的非 inclusive popUpTo，再进入选中的顶级入口。目标由一个 Navigation 管详情，顶级标签或侧栏只改索引或条件渲染。

## 例外与边界

- 源端使用 inclusive=true、popUpTo 起点在活动栈里不存在，或应用显式覆盖返回到其他目的地时，按该路径的真实返回目标接线。
- 标签自身也作为真实 NavDestination 入栈且已有同样的返回次序时，直接用栈的返回次序。
- NavOptions 的保存与恢复分别按实际配置处理。NavigationUI 的 CATEGORY_SECONDARY 菜单项没有等价 popUpTo 时，沿用该入口自己的返回路径。

## 原因

非 inclusive 的 popUpTo 保留共同起点，saveState 和 restoreState 只决定离栈内容是否有机会恢复。目标壳内改索引只换显示内容，顶级入口之间没有对应的返回路径。

## 做法

1. 找到非 inclusive 的 popUpTo(共同起点) 且源栈在其他顶级入口根按系统返回会到该起点，目标若只换标签或侧栏索引，就为每个非起始入口补这条返回验收。另写从起点按返回的源端行为，以及切回条目时是否恢复已保存状态。
2. 详情优先按原路径出栈。详情栈空且当前顶级入口不是起点时，由 @Entry.onBackPress 调同一个标签切换函数回起点并返回 true；壳在栈内时由它的 NavDestination.onBackPressed 接线。回到起点时显示源端返回所保留的页面，再按返回按源端行为退出或退后台。
3. 按源端 saveState 把可恢复的页面状态放在切换时仍存活的宿主，按入口标识保存；切回时仅在源端 restoreState 有匹配记录的路径恢复。源端切回还恢复详情路径时，把对应的目的地顺序和参数一同保存，切回后用绑定的 NavPathStack 按序 pushPath；系统返回起点按第 2 步处理。

## 可选检查

- 从每个非起始入口根各按一次系统返回，确认先回共同起点，再按一次得到源端的根返回效果；从详情开始先退详情。
- 在会保存状态的入口改变滚动位置或其他已保存状态，切走后再切回，确认恢复到保存的位置和状态。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 androidx.navigation 的 runtime、common、ui 2.0.0、2.4.0、2.10.2 的 Google Maven 源码包，另核 runtime 与 common 2.3.5；Android Activity 源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 原因 / 例外与边界 / 做法第 1 步〕AndroidX Navigation 中 navigate 的非 inclusive popUpTo 在指定起点仍位于活动返回栈内时，把它上层的目的地出栈并保留起点，接着进入所选目的地；inclusive=true 也移出该起点，找不到指定起点时此项出栈不执行。
- 〔适用情境 / 做法第 1 步〕AndroidX Navigation 2.4.0 起，Kotlin DSL 的 popUpTo、Java 的 setPopUpTo(id, inclusive, saveState) 以及 XML action 的 app:popUpTo 配置同类导航选项；Kotlin DSL 未设 inclusive、XML 未设 app:popUpToInclusive 时均为 false。
- 〔适用情境 / 例外与边界 / 做法第 1、3 步〕AndroidX NavigationUI 的标准 onNavDestinationSelected 在菜单项不带 CATEGORY_SECONDARY 时以图的起始目的地做非 inclusive popUpTo；2.0.0 的标准路径不配置保存恢复，2.4.0 至已核的 2.10.2 标准路径配置 saveState 与 restoreState；指定 saveState=false 的另一个重载不保存。
- 〔原因 / 做法第 1、3 步〕AndroidX Navigation 2.4.0 起，saveState=true 可保存因 popUpTo 移除的目的地及状态，restoreState=true 仅恢复与本次所选目的地匹配的既存记录；匹配不到时按新导航执行。Kotlin DSL 或 XML action 未设这两个选项时，它们均为 false，正式版 2.3.5 尚无这两个选项。
- 〔原因 / 做法第 2 步〕Stage Navigation(pathInfos: NavPathStack) 自 API 10 起绑定用于压入 NavDestination 的导航栈；仅切换 Navigation 内容区的标签状态不会调用该栈的路由操作，NavPathStack.size(): number 返回当前栈深。
- 〔例外与边界 / 做法第 2 步〕onBackPress?(): void | boolean 自 API 7 起作用于 @Entry 自定义组件，返回 true 由页面消费，false 或无返回值走默认返回；栈内 NavDestination 的 onBackPressed(callback: () => boolean): NavDestinationAttribute 自 API 10 起接收返回键，true 由该页重写返回逻辑，false 回退上一页。
- 〔做法第 3 步〕ArkUI if/else 的条件分支改变时，原分支所属的子组件被移除，新分支重新构建；状态由仍存在的父组件持有时，移除子组件不会销毁该状态。
- 〔做法第 3 步〕Stage 的 NavPathStack.pushPath(info: NavPathInfo, animated?: boolean): void 自 API 10 起可用，在绑定栈上依调用顺序压入 info 指定的 NavDestination，页面参数随 NavPathInfo 传入。
- 〔例外与边界 / 做法第 1、2 步〕Android Activity 未覆写且无返回回调消费时，源码的默认返回路径先处理可返回的 Fragment 等，已到任务根时交给系统尝试移任务到后台；无法移到后台的任务根，以及非任务根的普通返回，走结束 Activity 的分支。
