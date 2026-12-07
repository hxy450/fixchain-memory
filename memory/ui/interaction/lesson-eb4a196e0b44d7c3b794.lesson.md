# 同一区域既要单击关闭又要双指缩放、拖动时用 GestureGroup(Exclusive) 互斥，不把 Pinch 与 onClick 并行挂

ID：`lesson-eb4a196e0b44d7c3b794` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，为全屏图片查看器等同一区域组合单击、长按、双指缩放与放大后单指拖动手势时；把源端 zoomable 一类修饰符的回调拆成 ArkUI 手势时

## 适用情境

源端用 zoomable 一类修饰符（如 telephoto 的 Modifier.zoomable(state, onClick, onLongClick, clipToBounds)、ZoomSpec 的 maxZoomFactor）在同一节点上仲裁单击、长按、双指缩放和放大后的单指平移；目标要在同一组件上自行组合 onClick/TapGesture、LongPressGesture、PinchGesture、PanGesture，现有写法可能是保留 onClick、再用 parallelGesture 挂 PinchGesture。

## 例外与边界

- 单击动作只挂在与缩放区域不重叠的独立按钮上时，不需要把单击放进互斥组
- 源端手势带自写的阈值、速度或取消逻辑（onTouch 状态机、GestureDetector）时按逐事件移植处理（见 lesson-1da902462560b389f0c6）

## 原因

onClick 不带移动阈值时，手指在组件热区内移动后抬手仍算点击；onClick 等同于 count 为 1 的 TapGesture（fingers 为 1，且没有 isFingerCountLimited 可开），TapGesture 未开 isFingerCountLimited 时手指多于配置数也识别成功；parallelGesture 只让手势与子组件手势同时触发，不在同一组件的点击和捏合之间仲裁。于是在整屏查看器上双指缩放后抬手，同一节点的单击回调也触发，查看器直接关闭。PanGesture 的 fingers 是最少手指数，双指移动同样满足单指平移。只给容器加 scale、不写 translate 与偏移边界时，放大后拖不到图片的其他区域。

## 做法

1. 先列出源端修饰符提供的全部手势与参数：缩放上限（如 maxZoomFactor；telephoto 0.15.1 的 maxZoomFactor 是 setContentLocation 给的内容区域大小的倍数，静止显示尺寸是这个区域再乘基础缩放（ZoomableState.contentScale 把它放进视口的比例，不设时为 Fit），换成相对静止显示尺寸的上限是 max(maxZoomFactor ÷ 基础缩放, minZoomFactor)：用 scaledInsideAndCenterAligned 时图片大于视口就等于 maxZoomFactor，小于视口时按这个式子变小；别的版本到对应版本的 ZoomSpec 与 RealZoomableState 查）、放大后单指平移及其边界、是否裁剪到边界、单击与长按动作，源端未传的回调（如双击）按所用库版本的默认行为列出；逐条写进实现与验收，不只写“双指缩放”。
2. 在承载图片的同一节点上用 .gesture(GestureGroup(GestureMode.Exclusive, PinchGesture({ fingers: 2 }), PanGesture({ fingers: 1, isFingerCountLimited: true }), LongPressGesture(), TapGesture())) 组合（PanGesture 的 isFingerCountLimited 自 API 15 起提供），单击、长按动作写进组内 Tap、LongPress 的回调，不再另挂 onClick 或 parallelGesture(PinchGesture)；Exclusive 组里一个手势识别成功，其余即失败。
3. scale 与 translate 写在被 clip 的容器里的图片上，不缩放挂手势的整个容器；缩放中心在图片中心、图片在视口内居中时，横向偏移上限取 max(0, (绘制宽 × 缩放倍数 − 视口宽) / 2)，纵向同理：绘制宽高取 Image onComplete 的 contentWidth/contentHeight，视口取 componentWidth/componentHeight（都是 px，loadingStatus 为 1 时有效），写入 translate 前换成 vp；打开、关闭查看器时复位缩放和偏移。
4. 图片由 Image 承载、长按放在组内时给 Image 写 draggable(false)，否则默认拖拽会抢走长按（见 lesson-7389433391eddbaea827）。

## 可选检查

- 设备上用两指注入（如 uinput 两指展开）确认查看器不退出且图片放大，再单指拖动确认画面移动、不越出图片边界。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-0e25254169827f91bc01](../../../store/cases/case-0e25254169827f91bc01/ddd379d13c4accf085fc9b2c37ad78e533223ac2c3007ffc6916dc4a03c78cb1.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`ddd379d13c4accf085fc9b2c37ad78e533223ac2c3007ffc6916dc4a03c78cb1`
