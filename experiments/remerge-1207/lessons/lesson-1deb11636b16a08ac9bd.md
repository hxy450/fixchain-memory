<!-- lesson-1deb11636b16a08ac9bd · 由 lesson-80dd4e626e1c207028e6 那组卡重新归并 · 新建 -->

# ScrollView 默认越界与 Compose 默认滚动越界迁为按可滚范围回弹，FIT_CONTENT 弹层也要设置

## 何时使用

把 Android ScrollView、HorizontalScrollView、GridView、ListView 或 Compose 的默认滚动修饰符、惰性列表迁成 ArkUI Scroll、Grid 或 List，决定内容触边时是否回弹；含普通页面、对话框和 FIT_CONTENT 半模态。

## 适用情境

源 View 缺省或按可滚范围启用 overScrollMode，或 Android Compose 的 verticalScroll/horizontalScroll、LazyColumn/LazyRow 走默认平台越界效果。目标漏写 edgeEffect，或 Scroll 只写 Spring 导致短内容也回弹；单档半模态内容还可能因长列表或横屏超过上限。

## 例外与边界

- 源 View 显式设 never，或 Compose 的有效 overscrollEffect、LocalOverscrollFactory 或旧 LocalOverscrollConfiguration 已关闭越界时，目标用 EdgeEffect.None，FIT_CONTENT 若出现拖动缺口，单独排查内容尺寸与手势。
- 源 Compose 替换了默认效果或滚动被禁用时，按该效果和滚动能力单独迁移；其他半模态高度档及普通页面的拖动能力按各自宿主验证。

## 原因

Android View 把边缘效果和可滚范围一起判定，Compose 默认滚动路径从环境取得平台效果；ArkUI 的 Scroll 和 Grid 默认没有边缘效果，Scroll 只指定 Spring 又默认允许短内容回弹。FIT_CONTENT 先负责量高，在已测的半模态里，内容超高时能否拖动还受 Scroll 的边缘效果设置影响。

## 做法

1. 源是 View 时按布局、style 和 setOverScrollMode 的有效值分支，缺省归 ifContentScrolls；源是 Compose verticalScroll/horizontalScroll 或 LazyColumn/LazyRow 时，默认平台效果且用户可滚动归同一支，按调用重载和传入值确认是否显式关闭或自定义，并沿组合树确认生效的 LocalOverscrollFactory 或旧 LocalOverscrollConfiguration。
2. ArkUI API 11 起，对源端拉伸回弹写 `.edgeEffect(EdgeEffect.Spring, { alwaysEnabled: false })`，只有 View 显式设 always 时取 true，never 或 Compose 有效关闭时写 `.edgeEffect(EdgeEffect.None)`。目标已满足对应分支时保留，Android 11 及以下源端使用发光效果时，如需保留发光外观，用 `EdgeEffect.Fade` 近似，按同一模式传 alwaysEnabled。
3. 源 `ModalBottomSheet(skipPartiallyExpanded = true)` 的内容走默认越界，目标已选 `bindSheet` 的 `height: SheetSize.FIT_CONTENT` 时，builder 根 Scroll 和其内容根 Column 按内容量高，去掉 `height('100%')`。内容可能超过弹层上限时，在该 Scroll 上显式写 `.edgeEffect(EdgeEffect.Spring, { alwaysEnabled: false })`，保留 FIT_CONTENT。

## 可选检查

- 碰到同批 FIT_CONTENT 内容区，写脚本批量找 `bindSheet` 内容里的 Scroll 中遗漏 edgeEffect 的位置，只复核报出的默认越界分支；用参照设备和鸿蒙设备分别在竖屏及横屏滑至末项并点按末项操作。
- 各取一组短内容和超出视口的内容验证 ifContentScrolls 分支，检查短内容静止和长内容触边回弹。

来源支持：4 张卡 · 4 次迁移 · 4 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1；Compose foundation-android 1.5.0、1.12.1、1.13.1（Google Maven 源码包）。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 原因 / 做法第 1、2 步〕布局、style 和代码均未另设 overScrollMode 时，Android View 默认 OVER_SCROLL_IF_CONTENT_SCROLLS，ScrollView 和 HorizontalScrollView 在滚动范围大于零时允许该轴越界，AbsListView 的触摸判断使用内容是否装得下，显式 ALWAYS 放开范围门槛，NEVER 关闭越界。
- 〔做法第 1 步 / 例外与边界〕Compose foundation-android 1.5.0 的 verticalScroll/horizontalScroll 和 LazyColumn/LazyRow 在应用未另设时从默认 Android 越界配置取效果，LocalOverscrollConfiguration 为 null 时无效果，新触发要能向至少一侧滚动。
- 〔标题 / 原因 / 做法第 1 步 / 例外与边界〕Compose foundation-android 1.12.1 和 1.13.1 在应用未另设时的默认 verticalScroll/horizontalScroll 重载读 LocalOverscrollFactory，LazyColumn/LazyRow 默认参数走 rememberOverscrollEffect()，Factory 为 null 时这两条默认路径无效果，Android 默认工厂也兼容旧 LocalOverscrollConfiguration 为 null，显式 overscrollEffect 重载则使用实参，含 null。
- 〔做法第 2 步〕Compose foundation-android 1.12.1 和 1.13.1 在应用未另设时的默认 Android 越界效果在 API 31 起使用拉伸节点，低于 API 31 使用发光节点，滚动逻辑仅在任一方向还能滚动或已有越界效果进行中时派发越界。
- 〔做法第 2 步〕Android 框架原生边缘效果在 Android 12 起在该兼容开关未覆写时默认拉伸并回弹，Android 11 及以下为发光，Android 36.1 的 EdgeEffect 在系统动画被禁用时返回 TYPE_NONE。
- 〔标题 / 原因 / 做法第 2、3 步〕ArkUI 内置组件的 `ScrollAttribute.edgeEffect(edgeEffect: EdgeEffect, options?: EdgeEffectOptions): ScrollAttribute`、`ListAttribute.edgeEffect(value: EdgeEffect, options?: EdgeEffectOptions): ListAttribute` 自 API 7 起，`GridAttribute.edgeEffect(value: EdgeEffect, options?: EdgeEffectOptions): GridAttribute` 自 API 10 起，三者的 EdgeEffectOptions 自 API 11 起可用。未另设时 Scroll/Grid 默认 None，List 默认 Spring，未传选项时 Scroll 的 alwaysEnabled 为 true，Grid/List 为 false。
- 〔做法第 2、3 步〕ArkUI EdgeEffect 的 Spring 提供触边继续滑一段再回弹，Fade 在边缘显示阴影，None 关闭边缘效果；API 11 起，alwaysEnabled 为 false 时内容小于组件的分支无效果，为 true 时仍允许效果。
- 〔适用情境 / 做法第 3 步〕ArkUI `bindSheet(isShow: boolean, builder: CustomBuilder, options?: SheetOptions): T` 自 API 10 起可用，`SheetSize.FIT_CONTENT` 自 API 11 起按 builder 根节点布局适配半模态高度，使用该高度时根节点高度不能使用百分比。
- 〔原因 / 做法第 3 步〕HarmonyOS 6.1.0 设备上，FIT_CONTENT 底部半模态内的 Scroll 内容在竖屏或横屏超出弹层上限时，所测两处默认 None 的内容拖不动，Spring 且 alwaysEnabled 为 false 的配置能拖到原先在可视区外的内容。
- 〔适用情境 / 做法第 2 步〕在 Android 参照设备的可滚动网格上，内容拖到边缘时出现拉伸回弹。
