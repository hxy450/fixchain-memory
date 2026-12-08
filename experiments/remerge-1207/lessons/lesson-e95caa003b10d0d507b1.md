<!-- lesson-e95caa003b10d0d507b1 · 由 lesson-f6b95d7d6d0159cb0436 那组卡重新归并 · 新建 -->

# 源端按系统栏实际高度给前景让位时，全屏页面用可观察的窗口避让值落实尚未消费的边

## 何时使用

将 Android 沉浸式页面迁到已生效全屏布局的 Stage 手机主窗口，源端视图层按系统栏高度避让，或迁移契约已明确某个前景需要留在系统栏之外，目标前景仍排到了对应窗口边缘。

## 适用情境

源端的状态栏边距 helper 把量测值加到顶栏或其他前景布局，或在 edge-to-edge 窗口的 WindowInsets 回调里把栏高度加到相应 View。目标的根 Navigation 可以有四向 expandSafeArea，路由 NavDestination 或承载在同一窗口的普通根页面却只有固定内外距、只测了避让值，或只留了安全区注释。

## 例外与边界

- 目标宿主、导航内容区或页面已有代码给该前景消费同一边的避让量时，该边只落实源端尚未计入的布局间距。
- 源端前景原本就铺在栏下时按原位置绘制该边，同一页的背景延伸可以另行保留。
- 目标窗口保持非沉浸式且系统已对该边做布局避让时，保留源端额外间距即可。

## 原因

窗口沉浸开启后，布局可以进入系统栏区域。expandSafeArea 扩展组件绘制范围，窗口模型里有数值也只有在前景的布局表达式读取它且会随之更新时才产生距离。

## 做法

1. 根据源端 helper、WindowInsets 回调或明确的前景可达性要求，认出哪些边需要按实际栏高退让。目标全屏已生效且对应前景仍贴到窗口边、只有固定边距或注释时，把该边接到共享窗口模型；已避让的边只加额外间距，源端要求贴边的前景保持贴边。
2. 在 `NavDestination` 的自定义前景容器读取同一主窗的可观察 vp 避让值，普通根页面在同样从窗口边缘排起时采用同一写法。已采用 V2 跨层状态时，用同名 `@Provider` 和 `@Consumer` 接入，模型的原地更新字段用 `@ObservedV2` 与 `@Trace` 让布局读取点随之刷新。
3. 顶部有源端额外顶距时，前景的顶部总间距取 `windowTopPadding + 源顶距`，额外顶距为零时取 `windowTopPadding`。把避让放到包住固定高顶栏的前景容器，保留顶栏内容高度。
4. 底部需要让位且列表或操作区仍贴到窗口底边时，在对应前景容器给 `padding({ bottom: windowBottomPadding })`，其中 `windowBottomPadding` 取模型中覆盖当前底栏的 vp 值。有额外底距时相加，按源端延伸的背景留在前景容器之外。
5. 页面批量补接时自己写脚本，按已经确认要避让的页面和边，找缺少真实状态读取及布局表达式的页面，只复核报出的项。检查脚本忽略注释，并核实命中的布局容器确实包住对应前景。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 做法第 1 步〕Android 11 起，`setDecorFitsSystemWindows(false)` 使 Decor 把 `WindowInsets` 传给内容视图，根级内容不由 Decor 按这些 insets 内缩；在 View 的 insets 回调中，`getInsets(WindowInsets.Type.statusBars())` 与 `getInsets(WindowInsets.Type.navigationBars())` 分别提供这两类系统栏的边距。
- 〔何时使用 / 例外与边界 / 原因 / 做法第 1、4 步〕从 `@kit.ArkUI` 导入 `window` 后，`window.Window.setWindowLayoutFullScreen(isLayoutFullScreen: boolean): Promise<void>` 自 API 9 支持；应用主窗在支持该设置且 `true` 生效时，布局可与仍然显示的状态栏、三键导航栏重叠，`false` 生效时系统在布局中避开这两栏。
- 〔适用情境 / 原因 / 做法第 1、4、5 步〕Stage 的 `expandSafeArea(types?: Array<SafeAreaType>, edges?: Array<SafeAreaEdge>): T` 自 API 10 支持；选 `SafeAreaType.SYSTEM` 与 `SafeAreaEdge.TOP` 或 `BOTTOM` 时，边界与安全区重合且组件满足扩展条件才会扩展该组件的绘制区域，不改变其布局，也不向父子节点传递；固定宽高或 auto 时只支持 TOP 或 START 方向。
- 〔适用情境 / 做法第 1、2 步〕`NavDestination` 自 API 9 可作 `Navigation` 目的页根节点；自 API 11 的默认安全区设置是 `expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM])`，应用可覆写，实际内容避让还受窗口是否沉浸及前景布局位置影响。
- 〔适用情境 / 原因 / 做法第 2、5 步〕V2 自定义组件在常规组件树内可从 API 12 起用 `@Provider(aliasName?: string)` 与 `@Consumer(aliasName?: string)` 跨层同步，缺省别名为属性名，Consumer 取最近的同名 Provider；找不到时使用本地初值。
- 〔原因 / 做法第 2、5 步〕API 12 起，`@ObservedV2` 类的 `@Trace` 属性发生变化时，读取该属性的 V2 UI 会更新；未标记的普通类属性原地变化不具备该观测能力。
- 〔做法第 3、4 步〕ArkUI 自 API 7 支持 `padding(value: Padding | Length | LocalizedPadding): T`（LocalizedPadding 自 API 12），传对象可分别设置 `top` 和 `bottom`，数值按 vp；固定高度包含内边距，组件内容高度会扣掉垂直 padding 与边框。
- 〔做法第 4 步〕`window.AvoidAreaType.TYPE_SYSTEM` 自 API 7 包含状态栏与三键导航栏避让区域，`TYPE_NAVIGATION_INDICATOR` 自 API 11 表示底部导航区域，三键导航显示时底部导航的避让区域仍存在；两类返回区域的 `bottomRect.height` 都是以 px 计的尺寸。
