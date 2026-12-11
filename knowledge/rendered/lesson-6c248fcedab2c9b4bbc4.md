# 唯一 NavDestination 返回有备用目的地时，沿源导航契约清栈并保留根级裁决

## 何时使用

源正常退栈失败后调用备用 destination 自己的 navigate，目标却以通用 push 把备用页压在唯一旧页上时也命中。 @Entry 的 Navigation 内容区为空，初始路由压入唯一 NavDestination。源任务根有 Activity 默认返回，目标把退后台兜底写进 @Entry.onBackPress 或放栈底回调返回 false，按键弹出页面露出空壳；也包括固定退后台留下本应复位的页面状态。 源根暂停、锁定、弹出设置或外部请求有返回覆盖，目标在注释里交给 Navigation 却未接裁决，也适用。

## 适用情境

用于冷启路由、深链重建、业务清栈后的同一 Stage 根级返回，也覆盖源根 Activity 整理实例资源而进程态应在下次启动可用的情况。

## 例外与边界

- 源有返回覆写、ActionBar/Fragment/输入法或顶层弹层先消费时，保留实际优先级。栈内有可退子页时按源出栈。已有等效实例与进程行为时沿用。

## 原因

NavDestination 栈底 pop 会露出空壳。Android 的默认处理可结束 Activity，也可按启动方式和任务条件把任务移到后台。结束页面与结束进程对资源、字段和静态状态的影响不同。

## 做法

1. 在所有可能成为唯一根的 NavDestination.onBackPressed 接同一布尔裁决，覆盖冷启首页、首启引导、深链根与清栈回根。先按源优先级关实际最顶层的抽屉或页内弹层，再走有序业务返回，例如锁定提示、恢复暂停预览、关闭业务 popup。任一分支已处理立即返回 true。都未处理且 navPathStack.size() === 1 时，源有已触发的备用导航就按第 6 步执行。其余按第 3–5 步走原根退出。两种路径都同步返回 true，验收从真实宿主回调触发。
2. 沿源 NavHost、BackHandler、onBackPressed、OnBackPressedDispatcher 与硬键确认实际处理者。Android 11 及以下标准默认结束 Activity；Android 12 起从桌面 MAIN/LAUNCHER 启动且符合任务根启动项与最后运行条件时退后台，其余默认路径例如显式组件启动结束 Activity。若页面由可见 Navigation 内容区直接承载、当前没有入栈目的页，可从实际 @Entry.onBackPress 转发普通组合组件的返回裁决。
3. 源仅退后台时，受支持的 Stage API 12 起在前台主线程调用 UIAbilityContext.moveAbilityToBackground()，保留页实例和持有的资源。失败时保留有效根内容并处理错误。需要暖恢复的保存与回读放 UIAbility.onBackground/onForeground，避免与页回调重复提交。
4. 源结束页面但需要后续进入仍使用进程内会话时，栈底执行源 onPause/onStop/onDestroy 对应的清理和实例复位，标记下次重新初始化，再用支持的 moveAbilityToBackground 保留进程服务。下次 onShown 或同页回前台的实际可见入口消费一次标记，恢复 onCreate 流程，包括重建页面对象、刷新数据及源条件下的初始焦点；保存进程作用域的会话。
5. 源结束且业务允许 Ability 随之销毁时，先执行源保存与释放，再调用 Stage UIAbilityContext.terminateSelf()。冷启压入、外链重建和清栈回根使用同一根身份及上述返回分支。 根由外部拍摄结果请求拥有时，返回走该请求的取消结果出口，待保存策略完成后以 terminateSelfWithResult 一次结束，回调当场返回 true。普通桌面根走自己的已选退出分支。
6. 源退栈有上一页时沿原栈退回。无可退且调用指定备用 destination 时复用其完整导航。源 popUpTo 图根且 inclusive、当前 NavPathStack 全属该图时，先 clear() 再 pushPathByName 压入该目的地和当次参数。其它仅要求单顶的备用页走已有单顶入口。

## 可选检查

- 从冷启、深链和清栈后的根各触发返回；核弹层优先、子页出栈，以及回到应用后是延续实例还是复位实例、保留的会话是否仍可访问。
- 根分别在真实浮层、锁定、暂停预览、业务 popup、外部拍摄和普通状态按返回，核只命中当下优先分支，根未被直接弹空。
- 从只含非备用页的栈触发源回退分支，核规定的根替换只留下备用页，并核尚有上一页时正常退栈。
