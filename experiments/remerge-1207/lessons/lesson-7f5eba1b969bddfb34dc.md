<!-- lesson-7f5eba1b969bddfb34dc · 由 lesson-605038b091e03c26c005 那组卡重新归并 · 改写库里的 lesson-7f5eba1b969bddfb34dc -->

# Compose SwipeToDismissBox 改页内滑删时按方向建锚点，默认阈值按松手速度分支，保留确认与落定动画

## 何时使用

规格提取和界面实现阶段，将 Material3 SwipeToDismissBox 换成 ArkUI 自定义滑删行。

## 适用情境

源通过 enableDismissFromStartToEnd、enableDismissFromEndToStart 及状态工厂控制方向和落定，目标 Stack 加 PanGesture 以猜测的半宽、统一时间或未区分速度方向的公式决定滑删。

## 例外与边界

- 源显式覆写 positionalThreshold 时保留其距离函数，手势方向及速度分支仍按实际状态工厂落实。
- 无源码依据的依赖版本登记待核，保留源触发方向和已确认的分支。

## 原因

滑删以位置锚点表示静止态和逻辑方向，手势符号、松手阶段与状态构造路径共同决定落点。单一距离比例无法体现快滑、停住和回拨。

## 做法

1. 见源 SwipeToDismissBox 用方向开关建锚点、目标却按猜测方向或单一比例滑删时，用当前布局方向确定物理符号并随行宽建锚点。LTR 下 StartToEnd 向右且 offset 为正、背景从行首露出，EndToStart 向左且 offset 为负、背景从行尾露出。RTL 镜像物理符号。
2. 用 PanGesture 的水平 offsetX 和 velocityX 更新拖动及松手。只开 StartToEnd 时逻辑偏移限 [0, 行宽]，只开 EndToStart 时限 [−行宽, 0]。双向开放时两端都加锚点，始终保留 0。
3. Material3 1.4.0-alpha17、1.4.0 或 1.5.0 在未传 positionalThreshold 的路径取 56vp 的位置阈值，松手速度为 0 时取最近锚点，非零且绝对值至少 125vp/s 时取速度方向第一锚点，较慢时以速度方向的起侧锚点为基准，达到 56vp 才跨向另一锚点。已有源覆写时把 56 换成源阈值函数。
4. 源走显式 confirmValueChange 重载时按源回调语义确认目标锚点，否决时回到原态。该重载保留惯性足以触达锚点时的指数衰减分支，其余用 300ms FastOutSlowIn 吸附，控制点是 (0.4, 0, 0.2, 1)。无 confirmValueChange 的重载采用同一吸附曲线，不接衰减段。
5. 在源 onDismiss 依赖落定状态时，只在落定到开启的删除方向后通知，回到静止锚点时保持原行。

## 可选检查

- 在 LTR 验证开启的一侧露出其背景，反向禁用侧无位移，并分别查慢拖、短距离快滑、回拨、零速松手及否决。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Compose Material3 1.0.0、1.4.0-alpha17、1.4.0、1.5.0，Foundation 1.0.0、1.8.1、1.13.1，animation-core 1.8.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 做法第 1、2 步〕Material3 SwipeToDismissBox 以 0 为 Settled，开关分别启用 +行宽的 StartToEnd 和 −行宽的 EndToStart 逻辑锚点。Foundation 横向 anchoredDraggable 在未显式设 reverseDirection 且布局为 RTL 时翻转物理手势方向。
- 〔做法第 1、2 步〕ArkUI PanGesture 的 GestureEvent.offsetX 单位为 vp，velocityX 自 API 10 起单位为 vp/s，屏幕物理坐标从左向右为正，两者在左移时为负。
- 〔适用情境 / 例外与边界 / 做法第 3 步〕Material3 1.4.0-alpha17、1.4.0 和 1.5.0 的 rememberSwipeToDismissBoxState 两个重载省略 positionalThreshold 时取 56dp，confirmValueChange 重载把 125dp/s 交给 AnchoredDraggableState，另一重载委托 Foundation flingBehavior，其阈值同为 125dp/s。
- 〔原因 / 做法第 3、4 步〕AnchoredDraggableKt.computeTarget 在速度为零时选最近锚点，速度绝对值达到阈值时按速度符号选同方向的最近锚点，较慢时以该方向起侧锚点量相对位移并比较位置阈值。旧重载的 settle(velocity) 允许 confirmValueChange 否决本次候选。
- 〔做法第 4 步〕Foundation AnchoredDraggable 的旧 settle 使用 animateToWithDecay，速度方向与朝向一致且指数衰减可够到锚点时才走衰减，否则用 SnapAnimationSpec。新 flingBehavior 路径禁用衰减，默认吸附为未覆写参数的 tween，时长 300ms，FastOutSlowIn 曲线控制点为 (0.4, 0, 0.2, 1)。
- 〔做法第 5 步〕上述 Material3 SwipeToDismissBox 版本用 LaunchedEffect 观察 settledValue，落定到非 Settled 时才调用 onDismiss，允许手势还要求 gesturesEnabled 和 settledValue 为 Settled。
