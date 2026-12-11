# 源页按显隐移交任务或存档时，对齐触发时机，避免销毁重复累计

ID：`lesson-f1cc78af06fed4e80232` · 版本：2

[本主题](index.md)

## 何时使用

源在 NavHost 目的地从 LocalLifecycleOwner 取 owner，并用 DisposableEffect 注册生命周期观察。任务在 ON_STOP 移交、ON_RESUME 取回，目标只写应用前后台，或在 NavDestination 离开时直接销毁引擎。 源 Activity 只在 onPause、系统保存状态或明确返回动作里存档，目标又在组件销毁时保存、计时或计数，也适用。

## 适用情境

用于计时等受目的页生命周期控制的任务。覆盖页面被普通目的页遮住、出栈、恢复当前页以及宿主前后台。 用于规格和目的页接线时区分应用前后台、目的页显隐、配置或状态保存、返回与实例销毁。

## 例外与边界

- 源直接监听 Activity、进程或其它覆写的 owner 时用其实际触发。只观察宿主前后台的分支用 UIAbility 前后台，源只在导航页显隐时动作的分支用该目的页回调。仍可见的浮动目的地与过渡按源 lifecycle 状态和 guard 决定。
- 任务已结束或源 guard 未通过时沿用源分支。已有等效接线时保留。
- 源确实在 onDestroy 或明确的 finish 路径提交时，只在与该分支等效的实例销毁或退出入口提交一次。按返回决定是否销毁时，先执行该返回分支再放行系统。

## 原因

Navigation Compose 为每个目的地提供返回栈条目的 owner，宿主状态和条目的导航状态共同限制其生命周期。只监听应用退后台会漏掉页内导航，先释放引擎会丢掉正在执行的任务进度。 隐藏与销毁可能隔很久，晚到的非幂等存档会把后台时间或额外一次统计写进记录。

## 做法

1. 沿 DisposableEffect 的实际 LocalLifecycleOwner 提供点和观察者 guard 写出移交、取回与销毁条件。普通全屏前往另一目的地、返回弹出本页、宿主退后台及回来各写一个触发，保留浮层或过渡仍满足原状态的分支。 源 Activity 有存档时，列出 onPause、onSaveInstanceState、系统返回、Up 和 onDestroy 各自是否做副作用，发现无对应源触发的销毁存档时按第 3–5 步处理。
2. 目标 ArkUI API 21 起在实际 NavDestination 的 onHidden/onShown 按 VisibilityChangeReason.APP_STATE 和 TRANSITION 分派，CONTENT_COVER 按源全模态是否让页面停止来处理。API 10–20 用页的 onHidden/onShown 接导航显隐，并从 UIAbility.onBackground/onForeground 通知当前有效页接宿主前后台。两路共用守卫并去重，页面按其生命周期引擎入口接线。
3. 源离开时在观察有效期间触发停止且 guard 成立，先移交实际进度再释放。会销毁时在 onWillDisappear（API 12 起）或与该页同生灭的 aboutToDisappear 只补做受同一幂等守卫保护的停止或移交，重新显示且满足恢复条件时取回。
4. 源 Activity onPause 为普通目的页覆盖或退后台而保存时，在实际 NavDestination 的 onHidden 接这些等效显隐，旧版缺应用切换事件时用同一 UIAbility 的前后台通知补齐。源 onBackPressed 或 Up 独立提交时在 NavDestination.onBackPressed 或自绘 Up 动作按原时机保存，区分并保留源实际独立触发，避免同一触发被两路转发。
5. 源 onSaveInstanceState 的确负责配置重建前落盘时，在目标实际处理相同配置变化的 onConfigurationUpdate 路径按源合同保存。已启用故障恢复且该路径确实调用 onSaveState 时，用该回调保存源允许恢复的轻量状态，API 20 起已实现 onSaveStateAsync 时接异步回调。源没有 onDestroy 存档时，移除 aboutToDisappear 中新增的存档、计时或计数调用，释放仍走第 3 步。

## 可选检查

- 用脚本列引擎生命周期入口的实际调用点，只看缺失。验收用运行中退后台再返回、从本页出栈、打开全屏子页再返回三条路径分别核一次移交与恢复。
- 打开目的页后按 Home，等待一段时间，再从桌面入口清栈或替换该页，核后台等待未进累计。另走真实系统返回、Up、覆盖页与可复现的配置重建。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-1f17a64b74c60410dad7](../../../store/cases/case-1f17a64b74c60410dad7/8e0d833e1ec049602448b98b40481752caa27492fad8263692b5827d57da6ae7.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`8e0d833e1ec049602448b98b40481752caa27492fad8263692b5827d57da6ae7`
- [case-3ddc9ff704baff3365e2](../../../store/cases/case-3ddc9ff704baff3365e2/8111695cc40f47f8cea656ca7ddaeb4f104e46e210f9a410ed48666484ab1a90.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`8111695cc40f47f8cea656ca7ddaeb4f104e46e210f9a410ed48666484ab1a90`
