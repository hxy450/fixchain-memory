<!-- lesson-8ccda088e4bfd19fd8bf · 由 lesson-caa043fb95ff63e321e2 那组卡重新归并 · 改写库里的 lesson-7f5eba1b969bddfb34dc -->

# SwipeToDismissBox 改自绘滑删时，用逻辑方向落位并保留对应版本的距离、速度和吸附

## 何时使用

规格提取与实现阶段，将 Material3 SwipeToDismissBox 转写成 ArkUI 列表行内的 Stack + PanGesture 滑删。

## 适用情境

源端方向由 enableDismissFromStartToEnd、enableDismissFromEndToStart 与背景槽决定，状态函数可能只传 confirmValueChange 而省略 positionalThreshold。目标把逻辑方向直接注成左滑或右滑，或把默认触发写成半宽和固定自拟动画。

## 例外与边界

- 源传了 positionalThreshold 时取该函数结果。依赖或重载与已核版本不同且缺少实现时，登记未核参数和分支。
- 目标兼容 API 低于 10 或非 Stage，GestureEvent.velocityX 分支按实际可用的速度来源实现并核单位。
- 源同时允许双向或禁用时以实际开关生成锚点。目标已保留有效方向、阈值和落定分支时保留。

## 原因

逻辑首尾随布局方向变化，而目标手势的横坐标是物理方向。把带方向的速度和两侧锚点简化成单一比例，会错判快速短滑、停顿松手与反向松手。

## 做法

1. 源用 SwipeToDismissBox，目标写死物理左右、采用半宽或遗漏松手速度时，把源开关、布局方向、背景槽和状态重载一起写入规格。LTR 的 StartToEnd 是向右、正 offset、露行首，EndToStart 是向左、负 offset、露行尾。RTL 中同一逻辑方向的物理滑动与 offset 符号翻转。
2. 用 PanGesture({ direction: PanDirection.Horizontal }) 的 offsetX 更新前景 translate 的 x，按启用方向限制在 0 和对应的一个行宽锚点之间，双向时用两个锚点，关闭时留在 0。背景按源槽绘制，空背景原样保留，前景达到允许的锚点后才算落定。
3. Material3 1.4.0-alpha17 或 1.4.0 搭配已核 Foundation 1.8.1，且未传 positionalThreshold 时，把低速移动分支的 56dp 映成 56vp。先按松手 velocityX 的符号决定搜索方向，绝对速度达到 125vp/s 时直接取该方向最近启用的锚点；速度非零且低于该值时，从速度方向的起始一侧锚点量距离，以是否达到位置阈值选两侧其一；零速度取最近锚点。
4. 上述版本组合的吸附分支用 animateTo 配 duration: 300 与 curves.cubicBezierCurve(0.4, 0, 0.2, 1) 将前景移向选定锚点，已在目标位置时保持。源使用 confirmValueChange 的重载时保留它的批准或回退和副作用时机，若向所选锚点的指数衰减能到达则走衰减分支。源使用 onDismiss 时在达到非零锚点后调用，取消按源手势取消的落定策略处理。

## 可选检查

- 有设备时，单向卡检查反方向不移动及背景从正确一侧露出，再分别试快速短滑、慢速过阈值、停顿松手和反向回拉。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 material3-android 1.2.0、1.4.0-alpha17、1.4.0、1.5.0；foundation-android 1.8.1；animation-core-android 1.8.1（Google Maven 源码包）。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 例外与边界 / 做法第 1、2 步〕Material3 SwipeToDismissBox 在背景之上放可拖动的前景，Settled 在 0，StartToEnd 在正内容宽度，EndToStart 在负内容宽度，方向开关为 false 的锚点不加入。横向 anchoredDraggable 在 RTL 反转物理位移与速度。
- 〔原因 / 例外与边界 / 做法第 1、2、3 步〕全局 PanGesture 的单指横向写法为 PanGesture({ direction: PanDirection.Horizontal })，普通重载自 API 7。onActionUpdate(event: (event: GestureEvent) => void): PanGestureInterface 和 onActionEnd 同签名，自 API 7 可用；onActionCancel(event: () => void): PanGestureInterface 自 API 7 可用。GestureEvent.offsetX: number 是 vp，Stage 的 GestureEvent.velocityX: number 自 API 10 可用，单位 vp/s，物理从左向右为正。
- 〔做法第 2、4 步〕全局通用 translate(value: TranslateOptions): T 自 API 7，改变绘制位置而无须为平移重新布置邻项；x 传 number 按 vp 解释，向右为正。API 18 的 translate(value: TranslateOptions | TranslateOptionsV2): T 另可使用逻辑方向相关的 Translation 选项。
- 〔标题 / 原因 / 例外与边界 / 做法第 3 步〕Material3 1.2.0、1.4.0-alpha17、1.4.0、1.5.0 中，rememberSwipeToDismissBoxState 未传 positionalThreshold 时均取固定 56dp。1.4.0-alpha17 与 1.4.0 用 confirmValueChange 的重载时速度阈值为 125dp/s；不用该回调的重载搭配 Foundation 1.8.1 也取 125dp/s。
- 〔原因 / 做法第 3、4 步〕Foundation 1.8.1 计算手势目标时，零速度取最近锚点，速度绝对值达到阈值取速度方向最近锚点，非零低速从速度方向的起始侧量距离后比较位置阈值。旧状态重载的 settle(velocity) 若被 confirmValueChange 否决则回到原状态。传入 SwipeToDismissBox 的 onDismiss 在 settledValue 非 Settled 时执行。
- 〔做法第 4 步〕Foundation 1.8.1 的 AnchoredDraggableDefaults.SnapAnimationSpec 是未改参数的 tween，Animation Core 1.8.1 未传 durationMillis 或 easing 时分别用 300 ms 和 FastOutSlowInEasing 三次贝塞尔 (0.4, 0, 0.2, 1)。旧状态重载给 settle 传入非零同向速度且指数衰减可到达目标时使用衰减，速度不足、零速或反向时使用 tween 吸附。
- 〔做法第 4 步〕Stage 中可通过自定义组件 getUIContext() 取得 UIContext，animateTo(value: AnimateParam, event: () => void): void 自 API 10 支持为闭包状态变化加动画。AnimateParam 的 duration 单位是 ms，curve 接受 ICurve。自 API 9 可从 @kit.ArkUI 导入 curves 并用 cubicBezierCurve(x1: number, y1: number, x2: number, y2: number): ICurve 创建该插值曲线。
