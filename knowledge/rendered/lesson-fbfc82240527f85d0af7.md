# 源弹窗或下拉可按返回关闭时，沿用系统关闭或在真实宿主只收顶层

## 何时使用

源 Dialog、AppDialog 或可接收返回的 Popup、ExposedDropdownMenu 通过 onDismissRequest 收层，或 BackHandler、PredictiveBackHandler、Activity 返回按状态分支。目标以 Stack、if 和可见标志画浮层，按返回直接退页，或只接自绘返回、无条件 pop、把系统处理写到普通子组件。 源 OnBackPressedDispatcher 或窗口返回先关闭临时层或退出 ActionMode，而目标壳先 pop、换默认页或 finish 时也适用。 Android AlertDialog.Builder.setOnCancelListener 存在，而目标页内 Stack 只响应蒙层，返回会退页或再弹未保存提示时也适用。 页内弹层因数据条件没有实际画出但开关为真，返回仍被吞时也适用。

## 适用情境

用于 Stage 已提交的系统返回，覆盖普通原生弹窗、同页自绘浮层、真正入栈的目的页和 @Entry 直接组合的活动子组件。

## 例外与边界

- PredictiveBackHandler 还用手势进度或取消控制画面时另保留手势反馈，本条布尔回调处理提交。
- 系统弹层或宿主已有等效关闭、消费和回退链时沿用。源 Popup 只有能接收返回且允许返回关闭时才套用 onDismissRequest，源要求关闭受限与点外条件时逐项保留。

## 原因

条件渲染的遮罩和卡片没有独立的系统关闭入口。默认返回会交给窗口或目的页，使用户按一次返回就离开设置页，或绕过源的编辑、确认和退出分支。

## 做法

1. 从源弹窗属性、onDismissRequest、BackHandler 和 Activity 的自绘返回、onBackPressed 找到每层裁决。普通确认或信息框优先用自带返回关闭的弹窗，已用 Stack 等条件渲染时，把裁决接给真实宿主：API 10 起在有导航栈内容的目的页用 `NavDestination.onBackPressed`，`@Entry` 直接组合的普通子组件由壳页 `onBackPress()` 转发。 源选择态另有注册回调时，定位菜单、选择态和壳路由各自退出路径，把页内改写后的临时层与选择态接回实际宿主。 AlertDialog 的 cancelable、点外和取消监听应分别还原。 页内浮层复用实际渲染谓词裁决返回，未显示就继续正常回退。
2. 需要同页附着且新页可覆盖后回到原弹窗时，Stage API 15 起在上树且同窗的 Page 或 NavDestination 用 `UIContext.getPromptAction().openCustomDialog`，设 `showInSubWindow: false`、`levelMode: LevelMode.EMBEDDED`、`levelUniqueId` 为该宿主节点的 UniqueID，源确需一个透明入栈页面时，API 11 起用 `NavDestinationMode.DIALOG`。低于各自 API、且产品允许用等效页内层时，按第 5 步接宿主的关闭分派。
3. 同一时刻只有一个直嵌活动子组件时，壳页保存初值为 null 的 `(() => boolean) | null` 并传更新函数，API 12 起 `@ComponentV2` 用 `@Event onBackHandlerReady: (handler: (() => boolean) | null) => void`，`@Component` 可用同签名且初值为空函数的普通字段。
4. 直嵌子组件由 `aboutToAppear` 登记 `() => this.handleBack()`，由 `aboutToDisappear` 传 null 清除。壳页只在已登记裁决返回 true 时消费，空或 false 继续已有链，没有其他处理时返回 false。 多个直嵌活动层有 Android 分派顺序时，实际壳和可承载同一子页的预览宿主共用有序监听：显示时登记，隐藏或销毁时移除，只从最新的可用层开始问，首个 true 消费，再无消费者才调用壳的 pop、换页、抽屉或退出。缓存页只在实际活动期间参与。
5. 自绘确认层、下拉选择和多级浮层按实际可见叠层从顶向下裁决。返回可关闭时调用最顶层自身的关闭或清除可见标志并返回 true，源要求拦截且该层不可关闭时，保留该层并消费，点外条件独立。每次只处理一层，浮层全关后才处理行内编辑器、未保存门禁和常规返回。 源长按菜单叠在多选或编辑态上时，先收当前菜单，再一次返回才退出选择态，后续返回才走常规路由。 对应 Android cancel 的路径先通过同一个一次性取消处理收层并触发 onCancel，普通程序关闭或确认只按源 dismiss、确认路径处理。 把实际渲染谓词（含数据非空、能力可用等守卫）与返回消费复用为同一判断。请求开关为真而当前未渲染时继续原返回链。
6. 原生 `bindSheet` 或 `openCustomDialog` 由系统处理返回时，在关闭路径同步可见状态，源有拦截条件时按关闭原因放行。实际栈页没有消费时返回 false 交给既有栈，已执行关闭、提示或退出动作时返回 true。 原生自定义弹窗在 onWillDismiss 中按 PRESS_BACK 与 TOUCH_OUTSIDE 分别裁决，允许时调用 dismiss() 并接共享 onCancel，禁止时保留该层。autoCancel 对应点外关闭，不代替返回规则。
7. 源自绘返回与系统返回共享入口标志时，两者共用同一 handler。入口标志命中就按源做业务和到达动作，只执行一次出口，普通返回时系统回调返回 false，自绘按钮显式沿同一栈走常规返回。

## 可选检查

- 在确认层、二级信息层、下拉、行内编辑器、无层的脏草稿及干净页各发送系统返回，核每次只关顶层，最后一次才沿常规路径。切换活动子组件后旧回调应失效。
- 打开有取消回调的源式确认框，分别试一次按返回、点遮罩及确认，核取消只执行一次且首个返回没有退出或叠出未保存框。
