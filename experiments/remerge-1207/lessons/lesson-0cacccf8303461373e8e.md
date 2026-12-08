<!-- lesson-0cacccf8303461373e8e · 由 lesson-19dd006e049c3f9d7563 那组卡重新归并 · 新建 -->

# 目的地 ON_STOP 涵盖导航离开，源 Activity 销毁无存档就从目标销毁钩子移出写入

## 何时使用

提取生命周期契约或给 Navigation 下的 NavDestination 接线时，源端把长任务移交挂在导航目的地的生命周期上，或在 Activity 的暂停、返回、实例状态保存回调里写入数据，而目标只接了应用前后台或把写入挂到了页面销毁。

## 适用情境

源端在 NavHost 目的地内容中用 LocalLifecycleOwner 注册 LifecycleEventObserver，并在 ON_STOP 移交计时等长任务、ON_RESUME 恢复，或在 Activity 的暂停、返回、实例状态保存分支里存档、累计时长或写统计。目标页面显式调用普通类的入口，页面可能被覆盖后继续留栈，也可能退后台很久才被清栈或替换。

## 例外与边界

- 观察者明确挂在 Activity 或 ProcessLifecycleOwner 上，且源端只在宿主或进程真正离开前台时做动作，保持该作用域，同一宿主内切路由时跳过。
- 透明路由覆盖后，源目的地仍处于 STARTED 时跳过 ON_STOP 的移交分支。若源端明确处理这类遮挡的暂停或重新激活，目标用 DIALOG 路由时在 API 17 及以上接下层页的 onInactive/onActive，按这一路由的 TRANSITION 分支执行。
- 源端只保存可恢复的状态时，目标延续状态的保存与恢复范围，省去业务计时或统计调用。

## 原因

导航条目、Activity 和进程的生命周期作用域不同。隐藏可以先于组件卸载很久，把移交等同于应用退后台会漏掉导航离开，把暂停或实例状态保存等同于卸载则会多执行一次写入，按时钟差累计时还会把隐藏期间算进去。

## 做法

1. 沿观察者注册点确认实际 owner，并列出源 Activity 的 onPause、onSaveInstanceState、系统返回、Up 和 onDestroy 的实际调用及守卫。目标只在前后台切换时处理目的地 ON_STOP 就补导航分支，源端销毁时无存档、计时或统计调用就从目标销毁钩子移出这些调用，已按对应时机接线的保留。
2. 普通目的地随宿主退后台时用 onHidden 按源守卫停止或移交，宿主仍可见时的出栈或全屏覆盖也走这条分支，在 onShown 按源守卫恢复或取回。API 21 及以上把 TRANSITION 和 APP_STATE 按源端路径接入，CONTENT_COVER 只在源对应路径也真的隐藏页面时接入，API 10–20 在目标显隐与源触发逐一对应时用无参回调，有额外显隐路径时由对应的宿主动作分流。
3. Activity.onPause 的写入接到目标 onHidden 中会使原 Activity 暂停的后台或全屏覆盖分支，源端只跟宿主前后台时由 UIAbility.onBackground 转发暂停分支，有恢复动作时由 onForeground 转发。源端系统返回和 Up 有各自写入时，分别从 NavDestination.onBackPressed 和对应标题栏回调执行源动作，源端共用分支才共用处理器。
4. 源 onSaveInstanceState 中因配置重建而执行的写入，由 UIAbility.onConfigurationUpdate 仅在收到确会使该源 Activity 重建的配置差异时转发给对应页面。需要回收后恢复时，在已对应的前台退出点持久化可恢复状态，累计时长等副作用按原触发条件执行。
5. 页面离开需要销毁引擎时，在对应离开分支先停止或移交，再释放。aboutToDisappear 只为仍归该页、尚未处理且符合源端离开守卫的任务补调幂等停止或移交，清理时保持组件状态，源端 onDestroy 或显式 finish 路径确有写入时只在对应退出点保留该调用。
6. 在规格和分切片派工中写清退后台、被覆盖、出栈、重显、配置变化和延后清栈各自的调用位与守卫，并登记跨切片占位。用一个脚本批量列出无调用方的移交入口和无源端对应的销毁写入，只处理命中项。

## 可选检查

- 按规格分别走一遍任务运行中出栈、进入覆盖页、回到原页，以及退后台一段时间后重进触发清栈，核对停止或移交先于释放，延后销毁时统计只计入源端规定的时段。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1，AndroidX Navigation Compose/Runtime/Common 2.4.0、2.9.1、2.10.2，Lifecycle Process 2.0.0、2.11.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 做法第 1、2 步〕Navigation Compose 的 NavHost 在目的地内容外包 `NavBackStackEntry.LocalOwnersProvider`，该作用域内未被再次覆盖的 `LocalLifecycleOwner.current` 就是该返回栈条目。
- 〔标题 / 适用情境 / 原因 / 例外与边界 / 做法第 1、2 步〕已达 STARTED 的导航条目被普通全屏目的地盖住时，生命周期上限降到 CREATED 并收到 ON_STOP，活动条目出栈也会经过这一事件。回到可交互栈顶、宿主为 RESUMED 且相关转场结束时可收到 ON_RESUME，单个 FloatingWindow 盖住仍可见下层时下层上限保持 STARTED。
- 〔例外与边界 / 做法第 1 步〕ProcessLifecycleOwner 根据进程内 Activity 的 started/resumed 计数派发进程事件，最后一个 Activity 暂停后延迟派发 ON_PAUSE，started 计数为零且已派发 ON_PAUSE 时才派发 ON_STOP，同一 Activity 内只有导航条目变化时计数保持原值。
- 〔何时使用 / 例外与边界 / 做法第 1、3 步〕Android Activity 的 onPause 属于该 Activity 实例，另一个 Activity 取得前台时可在应用进程仍处于前台的情况下触发，在多窗口下暂停的 Activity 也可能继续可见。
- 〔适用情境 / 原因 / 做法第 2、3、6 步〕Stage 模型 Navigation 栈内目的地自 API 10 在显示和隐藏时分别派发 `NavDestinationAttribute.onShown(callback: Callback<VisibilityChangeReason>): NavDestinationAttribute` 和 `onHidden(callback: Callback<VisibilityChangeReason>): NavDestinationAttribute`，API 10–20 回调无入参，从 API 21 起传入 TRANSITION=0（路由导致显隐）、CONTENT_COVER=1（bindContentCover 全模态开关导致显隐）或 APP_STATE=2（应用前后台切换导致显隐）。
- 〔例外与边界 / 做法第 2、3 步〕NavDestinationMode.DIALOG 自 API 11 可用且默认透明，该路由进出时下层页面保持原来的可见性，API 17 起在下层活跃态真正发生变化时派发 `onInactive(callback: Optional<Callback<NavDestinationActiveReason>>): NavDestinationAttribute` 或 `onActive(callback: Optional<Callback<NavDestinationActiveReason>>): NavDestinationAttribute`，路由切换原因为 TRANSITION=0，自定义 Dialog 打开或关闭的原因为 DIALOG=3。
- 〔例外与边界 / 做法第 3 步〕Stage 模型自 API 9 可通过 `import { UIAbility } from '@kit.AbilityKit'` 引入带界面的 Ability 类，`UIAbility.onBackground(): void` 在宿主转后台时触发，`UIAbility.onForeground(): void` 在首次进入前台或从后台回前台时触发，二者是同步回调。
- 〔做法第 3 步〕Stage 模型中与 Navigation 绑定的栈有内容时，自 API 10 可用 `NavDestinationAttribute.onBackPressed(callback: () => boolean): NavDestinationAttribute` 处理返回，回调为 true 时由应用处理，为 false 时走默认回退。
- 〔适用情境 / 原因 / 例外与边界 / 做法第 1、3、4、5 步〕Android Activity 的 onSaveInstanceState 为潜在的实例重建交回 Bundle，在 android-36.1 的停止保存分支中，targetSdk 11 及以上且尚未 finish 的 Activity 必须已有保存请求且尚未保存状态才会调用它。配置变化导致重建时可以经这条分支保存，系统直接结束进程时无法依赖 onDestroy。
- 〔做法第 4 步〕Stage 模型自 API 9 可在 `import { UIAbility, Configuration } from '@kit.AbilityKit'` 后重写继承的 `onConfigurationUpdate(newConfig: Configuration): void`，回调由系统配置变化触发并交回更新后的配置，应用经 setLanguage 自设语言后系统语言变化不触发这条回调。
- 〔标题 / 适用情境 / 原因 / 做法第 1、5、6 步〕从 API 7 起 ArkUI 自定义组件的 `aboutToDisappear?(): void` 在组件析构销毁时执行，该回调期间禁止改组件状态变量。Stage 模型 NavDestination 的 `onWillDisappear(callback: Callback<void>): NavDestinationAttribute` 从 API 12 起在卸载前触发，有转场时在转场开始前触发。
- 〔适用情境 / 原因 / 做法第 5、6 步〕Navigation 的 NavPathStack 可用 clear 清空栈、用 popToIndex 弹出保留位置以上的页面，也可在 replacePath 的默认替换模式下直接替换栈顶，因此栈中页面的移除也可由程序触发。
- 〔标题 / 适用情境 / 原因 / 做法第 1、5、6 步〕Navigation 内的目的地随 Home 隐藏后可以长时间保留在栈中，桌面重进清栈时才触发其组件销毁。若隐藏和随后销毁都调用按当前时间差累加的写入，销毁时写入会计入两次回调之间的后台时段。
