<!-- lesson-39ce957e164ea4e7d3d9 · 由 lesson-c7ee1769ca29abd236d3 那组卡重新归并 · 新建 -->

# Android 透明状态栏下按窗口顶定位的路由页，按实测原点折算前景，在实际绘制节点延伸背景

## 何时使用

实现或修复全屏窗口中的 ArkUI 路由页时，源页从窗口顶部为标题或内容区定位，或把页面底色、头图铺到透明状态栏后面。

## 适用情境

源端有窗口顶起算的固定顶距、按当前状态栏 inset 移动部分前景，或顶部同底色的通栏。目标页在 Navigation 与 NavDestination 或其路由封装里，宿主开了全屏或绘制扩展，页内却沿抄源顶距、再给整根加状态栏 padding，或只扩展宿主而让实际背景节点留在状态栏下沿。

## 例外与边界

- 源标题下的间距本来就从已避让的父内容区起算时，保留这段局部间距，按源端父容器单独落实避让。
- 源端以系统栏本身的实色形成色带时，保留独立的系统栏色带，页面背景延伸只用于源背景确实铺进状态栏的部分。

## 原因

源端的顶距跟随其坐标原点。路由内容从状态栏下沿排布时，照抄窗口顶距或给整根加完整 inset 会再次下推前景。全屏设置作用于窗口，expandSafeArea 扩展的是当前组件的绘制范围，子页布局原点和实际背景节点各自决定标题位置与状态栏底色。

## 做法

1. 源端根视图从透明状态栏后开始，且标题或内容区按窗口顶距定位、仅前景消费状态栏高度或背景贯穿状态栏时，对照目标是否直抄窗口顶距、给整根加 topInset 或只在宿主做绘制扩展。把前景坐标按当前页的实际布局原点折算，把贯穿状态栏的背景落到它自己的绘制节点。
2. 在当前路由用真机 uitest dumpLayout 读取页面根和承载前景的内容区 bounds，在同一像素坐标系中与窗口上沿、状态栏下沿比较，用本页已初始化的 UIContext.px2vp 把像素差转为 vp，API 10–11 的单屏页面可用全局 px2vp。已修兄弟页仅作同宿主、同栏配置的参照，结论以本页实测为准。
3. 从源布局或有明确坐标基准的规格拿顶部背景、标题区、内容区及各自的锚点，按这些区块重建结构，移除源端没有的旧头卡。源端有分区底色时，根和内容分别用对应源主题浅色、深色的资源，标题尺寸、对齐和分区起点取各自的源值。
4. 对于窗口顶起算且需留在状态栏下的固定顶距，把源 dp 数作目标 vp，减去实际承载节点内容原点相对窗口顶的位移，结果以 0 为下限，原点在窗口顶时直接用源值。源端按当前状态栏下沿加间距定位时，以目标状态栏下沿加源间距作为目标位置，同样扣去实际承载节点的位移，已经计入的 inset 留在原来那一层。
5. 源布局明写的是容器内局部坐标时，按同一局部锚点放标题与内容区，例如对有确定尺寸的 Stack 子节点给各自的 position({ x, y })，让容器承接状态栏避让。固定绝对位置分支和局部坐标分支都移除额外叠加在整根上的状态栏 padding。
6. 源底色贯穿整页时，在自身承载该底色且顶边接触避让区的根容器上设 expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP])，单独头图贯穿时扩展实际绘制头图的贴边节点并按源顶边对齐，用 backgroundImage 且源图顶端居中就设 backgroundImagePosition(Alignment.Top)，固定头图放在滚动容器外。挖孔已配置为避让区且同一背景也覆盖那里时加 SafeAreaType.CUTOUT，源背景也覆盖其他边且尺寸允许扩展时才加入对应边。
7. 只修背景断层时先保留现有前景留位，扩展后用截图比对状态栏底色和图像衔接，再用 dump 量标题、首个内容区和前景留位，实测多计的部分按第 4、5 步回扣。前景位置已对齐时保留其原有 padding 或 margin。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 框架源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1、4 步〕Android 的 FrameLayout 在子项按顶部重力排布时以包含前景内距的父内顶边加子项 topMargin 求局部 y，居中或底部重力另有相应定位公式。
- 〔何时使用 / 做法第 1 步〕在 Android SDK 源码 android-36.1 中，PhoneWindow 在 edge-to-edge 强制生效时关闭 decor 的自动内容避让并将状态栏置为透明，在未强制的窗口中 setDecorFitsSystemWindows(false) 移除框架为内容区应用 inset 的监听器，视图接到的 inset 仍可由各层处理。
- 〔适用情境 / 做法第 1、4 步〕Android 的已分发 WindowInsets 中，getInsets(WindowInsets.Type.statusBars()).top 读取当前状态栏对应的顶部 inset，getInsetsIgnoringVisibility 对同一类型读取不受当前显示状态影响的 inset。
- 〔适用情境 / 原因〕API 9 起，从 @kit.ArkUI 导入的 window.Window 支持 setWindowLayoutFullScreen(isLayoutFullScreen: boolean): Promise<void>，调用在应用主窗或子窗生效时 true 允许窗口布局与仍显示的状态栏和三键导航栏重叠，false 让布局避让这些系统栏，OpenHarmony 5.0.2 至 5.1.1 之前的自由窗口以及 5.1.1 起的 PC/2in1 和电脑模式调用可不生效。
- 〔原因 / 做法第 2 步〕从 API 11 起，未覆盖 expandSafeArea 时 Navigation 默认对 SYSTEM、CUTOUT、KEYBOARD 设顶部和底部绘制扩展，NavDestination 默认对 SYSTEM 设顶部和底部绘制扩展；系统避让区的绘制扩展作用于设属性的组件，前景子节点的布局原点由其内容容器决定。
- 〔标题 / 原因 / 做法第 2 步〕在已全屏并给路由宿主设了顶部绘制扩展的窗口内，两个路由页的真机控件树都记录到页内节点自状态栏下沿开始，其中有独立头图的页面在页根或外层分别设 expandSafeArea 时仍测得相同的起点。
- 〔做法第 2、7 步〕真机执行 hdc shell uitest dumpLayout -p /data/local/tmp/layout.json 会导出控件树，-w <windowId> 可指定目标窗口。
- 〔做法第 2、4 步〕Stage 模型下自定义组件的 getUIContext(): UIContext 自 API 11 起可取当前 UI 实例，API 12 起可在该实例初始化后调用 px2vp(value: number): number 按当前窗口生效的像素密度将 px 转成 vp；API 7 起的全局 px2vp(value: number): number 在 UI 实例不明确时采用默认屏幕密度，自 API 18 起废弃。
- 〔做法第 3、5 步〕ArkUI 通用属性 position(value: Position | Edges | LocalizedEdges): T 自 API 7 起支持 Position，自 API 12 起另支持 Edges 和 LocalizedEdges，Position 数字坐标单位为 vp 且原点是有确定宽高的父内容区左上角，父组件未设置确定宽高时参照首个设置了固定宽高的祖先组件。
- 〔做法第 3 步〕ArkUI 为同名资源匹配限定词目录时，带颜色模式限定词的目录只有在限定值与当前设备状态一致时才进入匹配。
- 〔原因 / 做法第 6、7 步〕Stage 模型中 API 10 起内置的 expandSafeArea(types?: Array<SafeAreaType>, edges?: Array<SafeAreaEdge>): T 对与系统避让区相交或相接的组件扩展该组件的绘制范围，子节点按原布局排布，扩到系统栏区域的事件可能优先由系统处理。
- 〔做法第 6 步〕expandSafeArea 的 SafeAreaType.SYSTEM 包含状态栏和导航栏，SafeAreaEdge.TOP、BOTTOM、START、END 分别选择上、下、起始和尾侧，SafeAreaType.CUTOUT 在 API 12 起页面配置了避让挖孔的 Metadata 时才对该避让区起效，未传参数会连同 KEYBOARD 和四条边按默认值处理。
- 〔做法第 6 步〕使用 expandSafeArea 的背景节点设置固定宽高或 auto 时可沿 TOP 或 START 绘制扩展且配置尺寸保持不变，百分比尺寸不受此限制；直接父容器为滚动容器时该节点本身不会延伸，但仍可触发启用该属性的后代节点更新延伸范围。
- 〔做法第 6 步〕组件通过 backgroundImage 绘制头图时，API 7 起的 backgroundImagePosition(value: Position | Alignment): T 按组件自身绘制区域定位图片，Alignment.Top 表示顶部横向居中，未设该属性时图片从组件左上角开始。
