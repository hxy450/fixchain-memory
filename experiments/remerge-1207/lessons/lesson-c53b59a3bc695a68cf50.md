<!-- lesson-c53b59a3bc695a68cf50 · 由 lesson-a4e6bcfb28597691c028 那组卡重新归并 · 改写库里的 lesson-7f5eba1b969bddfb34dc -->

# SwipeToDismissBox 自绘滑删时，按布局方向翻锚点，按源版本与状态重载实现位置阈值、速度和落定

## 何时使用

规格或实现把 Material3 SwipeToDismissBox 译成列表行内 Stack 加 PanGesture，而目标写死左/右、半宽阈值或固定吸附时。

## 适用情境

源由 enableDismissFromStartToEnd 与 enableDismissFromEndToStart 控制锚点，背景在前景移开后露出，rememberSwipeToDismissBoxState 可传 confirmValueChange 或 positionalThreshold，也可能都用默认。

## 例外与边界

- 源传 positionalThreshold 时保留它对锚点距离的计算，其他阈值和落定仍按源状态实现。
- 源只揭示侧边按钮、由按钮点击完成删除时，保留点击提交的路径。

## 原因

Compose 的方向是相对布局方向，真实目标由锚点、速度的符号、阈值和状态重载共同决定，用半宽与单一时长会把短距离快滑和不同版本的回弹写成同一种行为。

## 做法

1. 从源方向开关、背景对齐和状态重载推导行内物理锚点。LTR 下 StartToEnd 向右、offset 正、背景从行首露出，EndToStart 向左、offset 负、背景从行尾露出，RTL 交换这两支的物理方向与符号。
2. PanGesture 跟手只移动前景，在当前锚点的基础上叠加 offsetX，钳在已启用锚点的最小与最大值之间，背景留在原位，例如 LTR 仅 EndToStart 时用 [−行宽, 0] 和负向终点，按 −offset 衡量向外位移。以源 confirmValueChange 判定提交或回归原锚点。
3. 对已核 Material3 1.2.0、1.3.0、1.4.0-alpha17、1.4.0、1.5.0，源没传 positionalThreshold 时位置阈值为 56vp，速度阈值 125vp/s，用 onActionEnd 的有符号 velocityX 选择方向。1.2.0、1.3.0 从当前锚点判位移，同向快速松手可越过距离条件，1.4.0-alpha17、1.4.0 配 foundation 1.8.1 或 1.5.0 配 foundation 1.12.0 时，速度达阈值取速度方向的相邻锚点，低速非零从该方向的起始锚点量距离，速度为零取最近锚点。
4. 1.2.0、1.3.0 的默认吸附用 curves.springMotion(2 * Math.PI / Math.sqrt(1500), 1)，用 confirmValueChange 的 1.4.0-alpha17、1.4.0 与 1.5.0 若同向指数衰减可到锚点，延续松手速度并停在锚点，否则以 tween(300ms, FastOutSlowIn) 补齐。走无 confirm 回调的新 flingBehavior 重载时用它的默认 tween，在 ArkUI 以 curves.cubicBezierCurve(0.4, 0, 0.2, 1) 表示该 tween 的缓动。
5. 已核旧重载走指数衰减时，以初始位置 x0、松手速度 v0 和秒数 t 计算 x(t) = x0 + v0 * (1 - exp(-4.2 * t)) / 4.2，能达到选定锚点才用该分支，达到即停，求可达投影时以源 0.1px/s 的收尾速度为限，并与 v0 统一单位。其他依赖组合沿源版本与实际 AnchoredDraggable 实现落实，缺证时登记具体分支。

## 可选检查

- 有设备时对仅 EndToStart 的 LTR 行核对左滑时背景从行尾露出、右滑无反应，同向快滑、缓慢过阈、反向松手及零速分别核对。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Material3 1.0.0、1.2.0、1.3.0、1.4.0-alpha17、1.4.0、1.5.0；foundation 1.8.1、1.12.0、1.13.1；animation-core 1.8.1、1.12.0、1.13.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 做法第 1 步 / 做法第 2 步〕SwipeToDismissBox 的 0 锚点为 Settled，开关各自加入逻辑坐标 +行宽（StartToEnd）、−行宽（EndToStart）；水平输入与布局在 RTL 下镜像，前景移开后背景保持原位并从起边或止边露出。
- 〔做法第 1 步 / 做法第 2 步 / 做法第 3 步〕PanGesture 中 offsetX 为相对按下处的 vp 位移，Stage 下 velocityX 自 API 10 起以 vp/s 表示水平速度，两者均向右为正，向左为负；手势已识别时，onActionEnd 在手指抬起时运行。
- 〔例外与边界 / 做法第 2 步 / 做法第 3 步〕Material3 1.2.0、1.3.0、1.4.0-alpha17、1.4.0、1.5.0 的 SwipeToDismissBox 未传 positionalThreshold 时为固定 56dp（传入时用传入函数），速度阈值为 125dp/s；带 confirmValueChange 的状态在回调否决时不落到新锚点。
- 〔做法第 3 步 / 做法第 4 步〕Material3 1.2.0、1.3.0 内置 AnchoredDraggable 在非原锚点处松手时，从当前锚点按位移方向考察阈值，同方向速度达阈值可跳过距离条件；未另设动画时吸附使用默认 SpringSpec（刚度 1500、阻尼比 1）。
- 〔做法第 3 步〕Foundation 1.8.1 和 1.12.0 的锚点选择以有符号松手速度为准：零速取最近锚点，速度绝对值达阈值取速度方向上的锚点，低速非零从该方向的起始锚点计算是否跨过位置阈值。
- 〔做法第 4 步 / 做法第 5 步〕Material3 1.4.0-alpha17、1.4.0、1.5.0 的 confirmValueChange 重载由 Foundation 旧 settle 路径在指数衰减同向且够到锚点时连续减速，否则使用默认 tween 吸附；无 confirm 回调的新重载交给使用 tween 的 flingBehavior。库调用 tween() 时没有另设时长和 easing，取 300ms、FastOutSlowInEasing，控制点 (0.4, 0, 0.2, 1)。
- 〔做法第 4 步〕curves.cubicBezierCurve(x1, y1, x2, y2) 定义三阶缓动曲线，x1、x2 取 0 至 1；springMotion 则以秒为单位接受自然振动周期并接受阻尼比例。
- 〔做法第 5 步〕在 Compose animation-core 1.8.1、1.12.0 未另设衰减参数的 exponentialDecay() 中，初速度 v0 以每秒位置单位计、经过 t 秒的偏移为 v0 × (1 − exp(−4.2t)) / 4.2；锚点实现以单轴 px 运行时，衰减的静止速度绝对阈值为 0.1px/s。
