<!-- lesson-a7f81d00f3aefd7cc618 · 由 lesson-29b42ac7502c0f284b9a 那组卡重新归并 · 改写库里的 lesson-a7f81d00f3aefd7cc618 -->

# Compose M3 省略 progress 或使用浮层式下拉指示器时，自绘线、环或刷新动效，保持源端叠放层级与内容位置

## 何时使用

界面实现阶段迁移共享加载组件和页面，或在规格中确定 Compose Material3 不定进度与浮层式下拉指示器的映射时。

## 适用情境

源端调用不带 progress 的线性、圆形或波形 Material3 进度指示器，或在滚动内容上方显示 PullToRefreshBox 指示器。目标用了固定进度、系统加载或刷新动效，或将进度叠层放入普通布局流、让下拉刷新移动内容、拆开源端刷新范围。

## 例外与边界

- 源端实际调用带 progress 的重载时，保留定值和原绘制样式，即使传入常量也按定值处理。
- 源端明确要求刷新时移动内容时，保留该位移。源端传入 indicator 或使用显式刷新指示器时，以其定义的各状态外观、位置与配色为准。
- 刷新位移抵消方案使用 Stage 模型的 API 12 起接口，较低兼容版本需要另定刷新承载方式。

## 原因

固定进度只表达填充比例，系统加载动效也有自己的形状和节拍。ArkUI Refresh 的默认布局把下拉位移加到内容上，而 Compose 刷新浮层只移动指示器。共享件中的偏差会随页面内联和兄弟页复制扩散。

## 做法

1. 源端用了无 progress 的线、环或波形重载，目标写成固定 value 的 Progress、不同形态的系统动效或挤占叠放内容时，按第 2、3 步恢复。源端用 PullToRefreshBox 或用 Modifier.pullToRefresh 挂同类浮层，目标仍用系统指示器、移动内容或拆开刷新范围时，按第 4、5 步恢复。
2. 在共享件用 Canvas 按帧时间绘制源依赖版本的线段或弧，保留关键帧、插值、轨道间隙与端帽，波形另保留波长、振幅和相位速度。沿用调用点覆盖的宽高、描边和颜色，缺省时用对应重载的默认样式，浅色和深色分别取源主题资源。Canvas.onReady 后开始绘制，API 11 起可用 displaySync 按帧时间驱动，每实例只注册一次并在退出时停止和解绑。
3. 源端以 zIndex 把加载条叠在列表、工具栏或按钮内容上时，把指示器和被覆盖内容放在同一 Stack 内，按源端边缘对齐与相对 zIndex 布置，让内容沿原约束排布。
4. 在规格中写明下拉前、拖动和刷新中的指示器外观以及内容保持原位，保留源端 Refresh 包裹范围（跨 Tab 共用时维持一处）。Stage API 12 起，给 Refresh 传空 builder 占用系统指示器槽，用 onOffsetChange 的 vp 值给其内容子组件加 translate({ y: -offset })，在外层 Stack 的独立层绘制指示器。
5. 经典 Material3 1.4.0、1.5.0 默认刷新用 pullDownRatio(0.5) 与 refreshOffset(80) 对齐源端跟手比例和默认阈值，原调用若显式设阈值则沿用该值。指示器在 40dp 圆形底上绘制拖动时的弧与箭头，进入刷新时淡变为 16dp、描边 2.5dp 的旋转弧，拖过阈值应用源端张力曲线。底色取当前浅色或深色方案的 surfaceContainerHigh，弧和箭头取同一方案的 onSurfaceVariant，调用点显式配色时取其覆写。
6. 页面调用源端共享件时，读其定义、参数和挂载位置，再复用目标共享实现。已有先例使用静态比例、不同形态的系统动效或标记为无等价时，修正共享实现并统一调用。

## 可选检查

- 自己写脚本批量筛出固定 value 的 Progress、默认 LoadingProgress 和没有自定义指示器的 Refresh，只核报出的调用点是否应持续动画，是否保留源端层级与刷新范围。
- 对照下拉未过阈值松手、过阈值刷新、结束回弹三个状态，观察指示器和内容的位置。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 androidx.compose.material3:material3 1.0.0、material3-android 1.4.0 / 1.5.0（Google Maven 源码包）；未用安卓框架源码或平台资源。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 例外与边界 / 做法第 1 步〕Material3 1.0.0、1.4.0、1.5.0 的 LinearProgressIndicator 和 CircularProgressIndicator 使用带 progress 的重载时绘制调用方给出的定值，不带 progress 的重载以无限动画更新线段或弧，样式参数、修饰符和调用方主题仍参与绘制。
- 〔适用情境 / 例外与边界 / 做法第 1、2 步〕Material3 1.5.0 的 LinearWavyProgressIndicator 和 CircularWavyProgressIndicator 也区分带 progress 的定值重载与省略 progress 的不定重载，波形由 amplitude、wavelength 和 waveSpeed 参与绘制，振幅大于零且使用默认 waveSpeed 时每秒推进一个波长。
- 〔适用情境 / 原因 / 做法第 1 步〕ArkUI Progress 的 options 参数包含必填 value: number（非法值按默认 0 处理）、可选 total?: number（未设为 100）及 API 8 起的 type?: Type（未设取 ProgressType.Linear），正常进度模式以 [0, total] 内的当前值为填充进度，固定值不会自行改变填充比例。
- 〔例外与边界 / 原因 / 做法第 1 步〕API 10 起，Progress 的 Linear、Ring、Capsule 样式可设 enableScanEffect?: boolean（缺省关）以显示扫光，enableSmoothEffect?: boolean（缺省开）仅在进度值变化时渐变；RingStyleOptions.status?: ProgressStatus 未设置时为 PROGRESSING，设 LOADING 时播放系统检查更新动效并忽略进度值，回到 PROGRESSING 时该动效运行到终点才停。
- 〔适用情境 / 原因 / 做法第 1 步〕系统组件 LoadingProgress() 自 API 8 提供原生加载动效，API 10 起的 enableLoading(value: boolean): LoadingProgressAttribute 缺省为 true，传 false 仅隐藏动效且组件仍占位；API 12 起可用 contentModifier(modifier: ContentModifier<LoadingProgressConfiguration>): LoadingProgressAttribute 定制内容区，光改变尺寸或颜色仍使用系统动效形状。
- 〔做法第 2 步〕Material3 1.4.0 的无 progress 线性进度用两段移动线及分段轨道，省略 strokeCap、gapSize 时用圆端与默认轨道间隙；循环周期为 1750 ms，两段头和尾从 0 到 1 的时间窗口依次为 0–1000、250–1250、650–1500、900–1750 ms，且通过布局方向决定绘制起点。
- 〔做法第 2 步〕Material3 1.4.0 的不定环按 6000 ms 周期推进 sweep 与旋转，按调用点的 modifier、strokeWidth、strokeCap、color 和 trackColor 绘制；不传 trackColor 时不定环轨道透明，线性指示器的轨道则取当前主题方案的默认轨道色，颜色覆写优先于对应主题默认。
- 〔做法第 2 步〕ArkUI Canvas 使用 Canvas(context?: CanvasRenderingContext2D | DrawingRenderingContext): CanvasAttribute（API 8 起支持 CanvasRenderingContext2D 分支），各 Canvas 使用独立的 CanvasRenderingContext2D，onReady(event: VoidCallback): CanvasAttribute 从 API 8 起在初始化完成或尺寸变化时回调，回调前画布被清空，此时宽高可读；仅位置变化时不会触发该回调。
- 〔做法第 2 步〕常规应用 API 11 起可 import { displaySync } from '@kit.ArkGraphics2D'，displaySync.create(): displaySync.DisplaySync 创建实例，on(type: 'frame', callback: Callback<IntervalInfo>): void 注册回调且 start(): void 在当前 UI 上下文启动逐帧回调，timestamp 是纳秒；stop(): void 停止回调但保留注册，off(type: 'frame', callback?: Callback<IntervalInfo>): void 解除指定回调，省略 callback 时解除该类型全部回调。
- 〔做法第 3、4 步〕ArkUI Stack(options?: StackOptions): StackAttribute 自 API 7 起将子组件堆叠，可用 alignContent(value: Alignment): StackAttribute 指定对齐位置，未设时居中；zIndex(value: number): T 自 API 7 起按同容器兄弟的数值排序，较大值覆盖较小值，不能跨容器升层。
- 〔标题 / 例外与边界 / 原因 / 做法第 1、4 步〕Material3 1.4.0 与 1.5.0 的 PullToRefreshBox 把 content 与 indicator 作为 Box 的两个槽位，不传 indicator 时指示器在内容上方的顶部中心；使用 Modifier.pullToRefresh 配合独立的 Indicator 时，修饰符处理嵌套滚动，Indicator 用 state.distanceFraction 平移自身，内容不会被这个指示器平移。
- 〔适用情境 / 原因 / 做法第 4 步〕系统组件 Refresh(value: RefreshOptions): RefreshAttribute 自 API 8 起支持一个内容子组件，自 API 11 起其子组件跟随手势下移；省略 builder 和 refreshingContent 时显示系统刷新指示器，平台通过覆盖子组件的 translate 产生下移，子组件自己设的 translate 不生效。
- 〔例外与边界 / 做法第 4 步〕Stage 模型的 RefreshOptions.builder?: CustomBuilder 自 API 10 起提供替换系统指示器的自定义槽，refreshingContent?: ComponentContent 自 API 12 起也可替换且同时配置时优先；设置任一槽都会隐藏 promptText，内容下移改由改变子组件相对位置实现。
- 〔例外与边界 / 做法第 4 步〕Stage 模型 RefreshAttribute.onOffsetChange(callback: Callback<number>): RefreshAttribute 自 API 12 起报告变化后的下拉距离（vp）；通用 translate(value: TranslateOptions): T 自 API 7 起按组件坐标平移，y 为负值时向上，与 Refresh 在自定义槽模式下改变的相对位置叠加。
- 〔例外与边界 / 做法第 5 步〕Stage 模型 RefreshAttribute.pullDownRatio(ratio: Optional<number>): RefreshAttribute 自 API 12 起控制跟手比例，0 不跟手、1 等比例跟手，超界夹到 [0, 1]，省略或传 undefined 时跟手系数随下拉距离增大而减小。
- 〔例外与边界 / 做法第 5 步〕Stage 模型 RefreshAttribute.refreshOffset(value: number): RefreshAttribute 自 API 12 起设置离手触发刷新所需的下拉偏移（vp），未设或传非正数时，无 promptText 取 64vp，设置 promptText 取 96vp；文档的 Resource 重载从 API 26 起，超出本机 SDK 的 API 23。
- 〔做法第 5 步〕Material3 1.4.0 与 1.5.0 的经典刷新手势累计内容未消费的下拉距离并乘 0.5，未另设阈值时在调整后的距离严格超过 80dp 且离手时触发；设阈值为 T、调整后的距离为 d，指示器下沿距容器顶部在阈值前为 d，超过后计算 t = clamp(d / T − 1, 0, 2)，下沿位置为 T × (1 + t − t² / 4)，最远到 2T，进入刷新态后停靠于 T。
- 〔做法第 5 步〕Material3 1.4.0 与 1.5.0 经典 Indicator 的圆形容器直径为 40dp，未设配色时在浅色方案取该方案的 surfaceContainerHigh、深色方案取深色的同一角色，弧与箭头同理各取本方案的 onSurfaceVariant；未进入刷新时显示随拖动进度绘制的弧和箭头，刷新中交叉淡变到 16dp 的不定环，经典指示器内置描边 2.5dp，显式定制指示器或配色时按其提供值。
