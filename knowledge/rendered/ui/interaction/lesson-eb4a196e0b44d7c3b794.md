# 同一区域既要单击关闭又要双指缩放、拖动时用 GestureGroup(Exclusive) 互斥，不把 Pinch 与 onClick 并行挂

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 me.saket.telephoto:zoomable 0.15.1（Maven Central 源码包，来源卡记的应用依赖版本）；androidx.compose.ui:ui-android 1.13.1（Google Maven 源码包，ViewConfiguration 默认值）；安卓框架源码 android-36.1、平台资源 android-37.0（另比对 android-30、34）只用于双击超时。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕telephoto 0.15.1 的 Modifier.zoomable(state: ZoomableState, enabled: Boolean = true, onClick: ((Offset) -> Unit)? = null, onLongClick: ((Offset) -> Unit)? = null, clipToBounds: Boolean = true, onDoubleClick: DoubleClickToZoomListener? = DoubleClickToZoomListener.cycle()) 在同一修饰符里处理双指缩放与 fling、双击缩放、单指缩放（双击后按住拖动）、缩放越过上下限时的触感反馈、与嵌套滚动的配合，以及单击、长按回调；它消费包括双击在内的全部手势，同一节点上的 Modifier.clickable、combinedClickable 不起作用，单击、长按只能经 onClick、onLongClick 传入；不传 clipToBounds 时为 true（裁到布局边界）。rememberZoomableState 不传 autoApplyTransformations 时为 true，此时 zoomable 自己用 graphicsLayer 把缩放、平移应用到所修饰的内容上；不传 hardwareShortcutsSpec 时启用硬件快捷键：节点可获焦，获焦后响应缩放键与 Ctrl + =、Ctrl + -（缩放）、方向键（平移，按住 Alt 时平移量乘 10）和按住 Alt 滚鼠标滚轮（缩放）。
- 〔做法第 1 步〕telephoto 0.15.1 的 zoomable 不传 onDoubleClick 时用 DoubleClickToZoomListener.cycle()：内容还没就绪时双击不响应；当前最终缩放（与 maxZoomFactor 同一基准，见 ZoomSpec 一条）比上限小 0.05 以上时，以双击点为中心缩放到上限（cycle 不传 maxZoomFactor 时取 ZoomSpec.maximum.factor；目标值超出 ZoomSpec 的上下限时先动画缩放到目标、再回弹进上下限），否则 resetZoom() 复位到基础缩放；双击要同时满足：zoomable 的 enabled 为 true（它同时决定 quickZoomEnabled，为 false 时双击不触发）、第一次抬手后 doubleTapTimeout（安卓平台默认 300ms）内第二次按下、第二次按下与第一次抬手的横向和纵向距离都小于最小触摸目标尺寸（48dp）、第二次按下后没有竖向拖过触摸阈值就抬起且距第二次按下不到 doubleTapTimeout；第二次按下在 48dp 内且按住后竖向拖动时是单指缩放、不算双击；第二次按下超出 48dp 时（enabled 为 false 时不论远近）双击和单击都不触发；有双击监听时（默认如此），单击回调要等第一次抬手后 doubleTapTimeout 内没有第二次按下才触发；onDoubleClick 传 null 时没有双击缩放，也没有单指缩放，第一次抬手即触发单击。其他版本的默认值到对应版本源码的 Zoomable.kt 查。
- 〔做法第 1 步〕telephoto 0.15.1 的 ZoomSpec(maxZoomFactor: Float = 2f, minZoomFactor: Float = 1f, overzoomEffect = OverzoomEffect.RubberBanding) 的两个倍数都按「内容区域」算——内容区域是 setContentLocation 给的位置在布局里的大小：不设时为 SameAsLayoutBounds（布局大小），scaledInsideAndCenterAligned(size) 时是 size 按 Inside 放进布局后的大小（内容不大于布局时就是原始尺寸，大于布局时已先等比缩到布局内），unscaledAndTopLeftAligned(size) 时是原始尺寸；静止时的基础缩放是 ZoomableState.contentScale（不设时 ContentScale.Fit）把内容区域放进视口的比例；minZoomFactor 是基础缩放的倍数，maxZoomFactor 是内容区域大小的倍数，最终缩放上限取 max(maxZoomFactor, minZoomFactor × 基础缩放)，相对静止显示尺寸的上限是 max(maxZoomFactor ÷ 基础缩放, minZoomFactor)。例：用 scaledInsideAndCenterAligned、图片大于视口时基础缩放为 1，maxZoomFactor 为 4 时最多放大到静止显示尺寸的 4 倍；图片宽为视口一半、高不受限时静止显示已是原始尺寸的 2 倍，最多到原始尺寸的 4 倍，即静止显示尺寸的 2 倍；没设 ZoomSpec 时 maxZoomFactor 为 2。
- 〔做法第 1、3 步〕telephoto 0.15.1 的 ZoomableContentLocation.scaledInsideAndCenterAligned(size) 描述内容在布局中居中、只在超出布局时等比缩小（Alignment.Center 加 ContentScale.Inside），size 为 null 时为 Unspecified（内容隐藏到设好为止），为 Size.Unspecified 时按 SameAsLayoutBounds；zoomable 按 content location 得到内容实际绘制的区域，平移和缩放时不让内容越出边界；未设 content location 时默认 SameAsLayoutBounds（按布局边界算）。没有手势时 zoomable 还按 ZoomableState.contentScale（不设时 ContentScale.Fit）把这个区域放进视口作为基础缩放、按 contentAlignment（不设时居中）对齐，autoApplyTransformations 为 true 时这一缩放也由 zoomable 应用，所以小于视口的内容静止时也被放大到适配视口。
- 〔原因〕onClick(event: (event: ClickEvent) => void): T 不限手指移动距离；API 12 起另有 onClick(event: Callback<ClickEvent>, distanceThreshold: number) 重载，distanceThreshold 单位 vp，小于等于 0 时按默认 2^31-1 处理，手指移动超过阈值时点击识别失败；阈值为默认值时手指移出组件热区才失败，滑动距离没超过阈值且抬手时手指仍在组件热区内也触发点击。
- 〔原因〕onClick 实际是基本手势，等同于 count 配置为 1 的 TapGesture（单击手势），和其他手势一样参与命中测试和响应链收集，可用干预手势处理机制动态决定是否响应；onClick 的两个重载都没有 fingers、isFingerCountLimited 参数。
- 〔原因 / 做法第 2 步〕TapGesture(value?: TapGestureParameters)：count 连续点击次数不设时为 1（多击时两次点击间隔超过 300ms、位置相距超过 60vp 则失败）；fingers 不设时为 1、取值 [1, 10]，配多指时第一根手指按下后 300ms 内没凑够手指数则失败；未开 isFingerCountLimited 时实际手指数达到或超过 fingers 即识别成功；TapGestureParameters 继承 BaseHandlerOptions 的 isFingerCountLimited?: boolean（API 15 起，不设时为 false），为 true 时触摸手指数须等于 fingers，否则识别失败；distanceThreshold 不设时为 2^31-1 vp。
- 〔原因〕parallelGesture(gesture: GestureType, mask?: GestureMask): T 绑定可与子组件手势同时触发的手势：手势事件本身不冒泡，父组件设 parallelGesture 后父子组件相同的手势都可触发；parallelGesture 一节没有写它在同一组件的 onClick 与所绑手势之间做互斥；gesture 绑定的手势默认子组件优先识别，priorityGesture 绑定时父组件优先（绑定长按时最短触发时间较短的先响应，忽略 priorityGesture）。
- 〔做法第 2 步〕GestureGroup(mode: GestureMode, ...gesture: GestureType[])（mode 必填）：GestureMode.Exclusive 互斥识别，注册的手势同时识别，有一个识别成功就结束识别、其余均失败；Parallel 并行识别、互不影响；Sequence 按注册顺序依次识别，任一失败则后续都不能完成，只有最后一个手势响应 onActionEnd；组里同时加单击、双击两个 TapGesture 时双击须在前，否则不生效；组件同时绑定双击和单击手势且双击先绑定时，单击回调延迟 300ms。
- 〔做法第 2 步〕PinchGesture(value?: { fingers?: number; distance?: number })：fingers 是触发捏合的最少手指数，不设时为 2、取值 [2, 5]，越界按 2；手指可多于 fingers，只有最先落下的 fingers 根参与计算；distance 最小识别距离单位 vp、不设时为 5；捏合识别成功后手指抬起到不满足条件为止，再次满足时可重新触发；API 15 起另有 PinchGesture(options?: PinchGestureHandlerOptions) 重载，开启 isFingerCountLimited 时触摸手指数须等于 fingers 才识别。
- 〔原因 / 做法第 2 步〕PanGesture(value?: { fingers?: number; direction?: PanDirection; distance?: number } | PanGestureOptions)：fingers 是触发滑动的最少手指数，不设时为 1、取值 [1, 10]，两指滑动同样满足 fingers 为 1；direction 不设时为 PanDirection.All；distance 最小滑动距离单位 vp，手写笔不设时为 8、其余输入源为 5，组件有 scale 时识别距离按 scale 比例缩放；API 15 起另有 PanGesture(options?: PanGestureHandlerOptions) 重载，PanGestureHandlerOptions 含 fingers、direction、distance、distanceMap（API 19 起），并继承 BaseHandlerOptions 的 isFingerCountLimited（是否检查触摸屏幕的手指数量，不设时为 false；Tap、LongPress、Pinch 等同族处理器的文档写明开启后手指数不等于配置值即识别失败）。
- 〔做法第 2 步〕LongPressGesture(value?: { fingers?: number; repeat?: boolean; duration?: number })：fingers 最少手指数不设时为 1，repeat 不设时为 false（只回调一次），duration 最短长按时间不设时为 500ms；API 18 起在优先响应系统双指长按手势的设备上，应用的双指长按不生效；长按过程中应用窗口退后台或销毁、输入源切换、屏幕旋转时长按被取消；API 15 起另有 LongPressGesture(options?: LongPressGestureHandlerOptions) 重载。
- 〔做法第 3 步〕Image 的 onComplete(callback: (event?: { width: number, height: number, componentWidth: number, componentHeight: number, loadingStatus: number, contentWidth: number, contentHeight: number, contentOffsetX: number, contentOffsetY: number }) => void) 在图片数据加载成功（loadingStatus 为 0）和解码成功（loadingStatus 为 1）时都触发；width、height 是图片尺寸，componentWidth、componentHeight 是组件尺寸，单位都是 px；contentWidth、contentHeight（实际绘制宽高）和 contentOffsetX、contentOffsetY（绘制内容相对组件自身的偏移）API 10 起，单位 px，只在 loadingStatus 为 1 时有效；图源为 AnimatedDrawableDescriptor 时不触发。
- 〔做法第 3 步〕通用属性 translate({ x, y, z })：number 时单位 vp，不设时为 0，string 按 Length 写法；scale({ x, y, z, centerX, centerY })：x、y 缩放倍数不设时为 1，变换中心 centerX、centerY 不设时为 '50%'（组件中心），同时设 rotate 时中心点以属性链中后设置的为准。
- 〔做法第 3 步〕UIContext.px2vp(value: number): number（声明首段 @since 12；组件内用 this.getUIContext() 取得 UIContext）把 px 换成 vp；全局函数 px2vp(value: number) 自 API 18 起废弃，声明指向 UIContext#px2vp。
- 〔做法第 4 步〕ImageAttribute.draggable(value: boolean)：Image 自身的默认拖拽开关，声明里 API 9 默认 false、API 11 起默认 true；对 Search、TextInput、TextArea、RichEditor、Text、Image、Hyperlink 这些默认支持拖出的组件，draggable 为 true 时长按达到或超过 500ms 即触发拖拽，800ms 时开始预览图浮起动效。
- 〔原因〕同一 Column 上同时挂 .onClick、.parallelGesture(PinchGesture()) 和 .gesture(LongPressGesture())、只给 Column 加 scale 时，在设备上用系统 uinput 注入两指展开，Column 的单击动作被触发（全屏查看层退出回到正文），图片没有放大。
