<!-- lesson-8ec6e08a45b0040c9ef5 · 由 lesson-a2f6a4ae9a72be740de6 那组卡重新归并 · 新建 -->

# NavHost 显式定义进退场和回退转场时，Navigation 协议与两端页面的动画属性一起接入

## 何时使用

把源 Compose NavHost 或其目的地的自定义 push/pop 动作迁成 ArkUI Navigation 与 NavDestination 时

## 适用情境

源端 enterTransition、exitTransition、popEnterTransition、popExitTransition 分别控制来去的两个页面，组合位移、缩放、透明度和时序。目标源码只定义常量、用默认转场或只修改路由注册。

## 例外与边界

- 源端该路径使用默认转场、无显式动画且已批准采用目标默认时，可返回 undefined。源端明确关闭转场时保留无动画分支。

## 原因

自定义转场元数据只有路由身份和操作方向。定义常量或注册页面并不会改变节点的实际属性，退出页未消费状态也会丢失一半动效。

## 做法

1. 看到源端自定义四向转场且目标只有常量或默认动效时，为 push 与 pop 各列进入页、退出页的位移、缩放、透明度、时长、延迟和曲线。把 Navigation 宿主和每个要消费动画的页面写入实现归属与验收。
2. API 11 起在 Navigation.customNavContentTransition 返回协议，按 from、to 与 operation 找到当前实例的共享可观察状态。API 12 起可使用 navDestinationId 标识同名多实例。让每个参与的 NavDestination 根内容的 translate、scale 和 opacity 消费自己的状态。
3. 预置进场初值、保留退场节点。初始值尚未提交到界面时，API 12 起可调 UIContext.postFrameCallback 将 animateTo 放到下一帧，再按源端组合推进两端状态。正常完成用 finishTransition，交互取消用 cancelTransition，结束回调按本次转场身份复位临时态。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 AndroidX navigation-compose 2.4.0、2.9.7、2.10.2（Google Maven 源码包）。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕在核过具有转场参数的 AndroidX navigation-compose 版本中，NavHost 接收 enterTransition、exitTransition、popEnterTransition、popExitTransition，并按导航操作为对应的进入与退出内容选用转场。2.4.0 的 NavHost 不含这组参数。
- 〔做法第 2 步〕Navigation.customNavContentTransition 自 API 11 起接收退出页、进入页及 NavigationOperation。返回 undefined 时执行默认转场。NavContentInfo 提供名称、栈序号、模式等元数据，API 12 起包含目的地实例标识，它没有页面的 opacity、translate 或 scale 字段。
- 〔做法第 3 步〕NavigationAnimatedTransition 可指定 transition 回调、超时和 onTransitionEnd。代理 finishTransition 结束转场。未设超时时，非交互动画默认超时为 1000ms，交互动画默认无超时，交互转场与 cancelTransition 自 API 12 起提供。
- 〔做法第 3 步〕UIContext.animateTo 自 API 10 起以状态变更前后的界面差异创建动画，配置 AnimateParam 可指定曲线、时长和结束处理。 UIContext.postFrameCallback 自 API 12 起在下一帧执行回调。
