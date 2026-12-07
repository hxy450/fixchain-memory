# 源端列表到底后“继续上拉超阈值并松手”才触发的动作，不挂在 onReachEnd：onReachEnd 只做分页，动作按上拉距离与松手判定

## 何时使用

功能实现阶段，把源端列表末尾的上拉动作（如上拉切换到下一个订阅或分组）接到 ArkUI List 事件时；页面转换阶段为这类动作与触底分页登记接线占位时

## 适用情境

源端经 NestedScrollConnection 一类的自定义 pull 状态与修饰符，在 onPostScroll 里只累计用户拖动产生、列表已无法消费的上拉位移，onPreFling（松手）时超过阈值（如窗口高度×比例）才调用动作，未达阈值回弹不触发；目标 List 同时要用 onReachEnd 做分页增量加载，列表可能不足一屏。

## 例外与边界

- 源端动作本来就在列表到底时自动执行（按末项可见等状态条件触发，没有拖动阈值与松手判定）：按源端的到底条件实现，不加拖动判定

## 原因

List.onReachEnd 是到达末尾的事件：内容不足一屏、不用滚动就能完整展示时首次加载就触发，长列表滚到末尾也触发，弹簧边缘效果下经过末尾和回弹各触发一次；它不含拖动距离、方向与松手条件。把要用户主动上拉并松手的动作挂在这里，短列表打开即被切走，长列表滚到底不经上拉就切换，当前范围随之丢失。

## 做法

1. 实现前读到源端 pull 状态与修饰符的定义（只读到调用点时继续读）：位移来源（只算用户拖动、只算列表未消费部分）、方向、阈值公式与比例、松手判定和未达阈值时的复位，逐项写进实现。
2. onReachEnd 只做分页加载；动作另在 List 上用 onTouch 实现：列表已到末尾（内容不足一屏也算）后从按下点起记录单指上拉距离，TouchType.Up 时距离不小于源阈值才触发，未达阈值或 TouchType.Cancel 时复位、不触发。
3. 阈值按源端公式在同一单位下比较：TouchObject 的坐标单位是 vp，源端为窗口高度×比例时，用窗口高度的 vp 值乘同一比例。
4. 页面转换阶段把“触底分页”和“上拉动作”分开登记各自的触发条件，不合并成一个 onReachEnd 占位。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 未用平台资源和框架源码；依赖库 androidx.compose.foundation、androidx.compose.ui、androidx.compose.runtime 取官方参考文档与 androidx-main 源码（应用所用版本未核，无 Gradle 缓存）；复核另取 foundation-android 1.13.1、ui-android 1.6.8、1.7.0 源码包（Google Maven）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕Compose 的 NestedScrollConnection.onPostScroll(consumed, available, source) 在下层可滚动子组件消费完拖动增量之后调用：consumed 是下层所有嵌套滚动节点已消费的量，available 是留给这一层消费的余量，source 是来源——NestedScrollSource.UserInput（ui 1.7.0 起，鼠标、触摸、按键等用户输入，替代已废弃的 Drag）或 SideEffect（1.7.0 起，动画、fling 等非直接输入，替代已废弃的 Fling）
- 〔适用情境 / 做法第 1 步〕NestedScrollConnection.onPreFling(available: Velocity) 由子组件在即将 fling 时调用，available 是子组件准备用来 fling 的初速度；foundation 1.13.1 的 Scrollable 源码里，拖动结束时 ScrollingLogic.onScrollStopped 以松手速度调 dispatchPreFling，没有按速度为 0 跳过的条件，拖动被取消时也以零速度走这条路径；带 overscroll 效果时经 applyToFling 转调，Android 的拉伸效果先用一部分速度收回已有的拉伸、再以剩余速度照样调 dispatchPreFling；只有鼠标滚轮触发、且 flingBehavior 不响应滚轮时才直接返回、不调
- 〔原因 / 做法第 2 步〕List.onReachEnd(event: () => void)（API 7 起）在最后一个子组件因滚动或内容、布局变化出现在可视区域时触发：子组件没有撑满列表、不用滚动就能完整展示时首次加载也触发；边缘效果为弹簧时，滑动经过末尾触发一次，回弹至末尾再触发一次；回调没有参数，不带拖动距离、方向或松手信息
- 〔原因〕List 的 edgeEffect(value: EdgeEffect, options?: EdgeEffectOptions) 在应用没有另设时为 EdgeEffect.Spring；内容区小于一屏时默认没有回弹，options 设 { alwaysEnabled: true } 才开启（options 不设时为 { alwaysEnabled: false }）
- 〔做法第 2 步〕List 组件内部已绑定手势实现跟手滚动，要在 List 上再加自定义手势时按手势拦截增强处理
- 〔做法第 2 步〕onTouch(event: (event: TouchEvent) => void): T 是通用事件（API 7 起），手指或手写笔触摸时触发，鼠标左键按下也转换成触摸事件触发；触摸事件默认冒泡、可被多个组件消费，TouchEvent.stopPropagation 只终止冒泡，不中断父组件对手势的响应处理
- 〔做法第 2 步〕TouchEvent.type 是 TouchType：Down = 0 按下，Up = 1 抬起，Move = 2 按压移动，Cancel = 3 触摸取消（如手指按住屏幕时回桌面、触摸过程中出现手写笔操作）；touches 是全部屏幕触点，changedTouches 是这次发生变化的触点，两者使用前都要判空，非事件注入场景下 changedTouches 按屏幕刷新率重采样、touches 按器件上报率，数据可能不同
- 〔做法第 2、3 步〕TouchObject 的 x、y 是触点在事件响应组件的组件坐标系里的坐标，windowX、windowY 相对当前应用窗口，displayX、displayY 相对屏幕（这四个自 API 10 起），单位都是 vp；id 是触点唯一标识
- 〔做法第 2 步〕卡里设备上：List 上绑定 onTouch 后，手指在已滚到末尾的列表上继续上拉，onTouch 仍收到 Move 和 Up，可以累计这段上拉位移并在抬起时判定；同一 List 的跟手滚动和触底分页照常
- 〔做法第 2 步〕Scroller.isAtEnd(): boolean（API 10 起）查询组件是否已滚动到底部，支持 ArcList、Scroll、List、Grid、WaterFlow；Scroller 要先与组件绑定
- 〔做法第 3 步〕窗口尺寸取 window.Window 的 getWindowProperties().windowRect（API 9 起），Rect 的 left、top、width、height 单位是 px、为整数；UIContext.px2vp(value: number): number（API 12 起）按当前窗口生效的像素密度换算（vp = px ÷ 像素密度），要在 windowStage.loadContent 完成后取到的 UIContext 上调用才准确
