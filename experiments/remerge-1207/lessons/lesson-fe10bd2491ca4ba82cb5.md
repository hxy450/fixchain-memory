<!-- lesson-fe10bd2491ca4ba82cb5 · 由 lesson-cf111aadb8804649b578 那组卡重新归并 · 改写库里的 lesson-fe10bd2491ca4ba82cb5 -->

# 源全屏页要保留系统栏边缘底色并让前景避让时，逐边消费动态内距，交给实际画到该边的普通容器

## 何时使用

转换或修复沉浸式布局，当源页的标题、列表末项、贴底按钮或底部页签要避开系统栏，而该边的背景仍应延伸到系统栏下时。

## 适用情境

目标全屏主窗里，Navigation 或等效全屏宿主铺到窗口边，路由子页只写固定 padding、只写注释，或把上下避让都挂到整页根。也包括源 Activity 有实色状态栏避让带，目标用满铺的 Tabs 或 Swiper 承载子页，却把顶部避让与颜色直接挂在该特殊容器上。

## 例外与边界

- 前景已由非沉浸式窗口、路由内容区、祖先内距或组件自身有效避让推入同一安全区时，该处只保留源端额外间距。
- 源端前景本来就与某边系统栏重叠时，保留该边的源位置。已用普通容器承载且设备上颜色、前景位置正确的边沿用现有写法。

## 原因

窗口沉浸式布局允许内容与系统栏重叠。绘制延伸保持前景排布，内距才会推开前景。避让加到祖先会缩进其子容器，露出祖先背景。特殊容器里的满铺子页也可能遮住设在宿主上的实色色带。

## 做法

1. 按边对照 Android 的窗口或页面 inset 写法及全屏规格，确认目标前景的实际起点、终点和已有避让。前景确实铺到待避让边且目标只有固定间距、注释或挂错颜色层时，订阅已换算为 vp 的窗口值，在承载前景并应画到该边的容器里消费本边内距。
2. 按项目既有的共享状态订阅写进实际布局。路由页前景顶部用 topInset 加源端额外顶距，贴底按键或列表外层用 bottomInset 加各自的源端额外底距。复用 V1 AppStorage 的页面用同名 @StorageProp 订阅，每条布局路径只计入一次对应边的系统避让。
3. 上下边由不同背景层绘制时分别落位。根层画到顶边、加权的内容层画到底边时，根层消费 topInset，内容层保持贴底并在自身加 bottomInset。背景沿用对应源层的主题资源。
4. 需还原独立实色避让带而宿主是 Tabs、Swiper 等铺满子页的特殊容器时，用普通 Column 包住宿主，外层接过该边的 padding、背景和已有 layoutWeight，满高场景内层 Tabs 取 height('100%')，页签、控制器与 onChange 留在内层。底部横向 Tabs 只由外层补实际缺失的底部避让，外层续用底栏背景，内层 barHeight 保持源高度。
5. 需要依赖特殊容器自身绘制避让带时，先用最小实验或设备截图确认该边的实际颜色。无设备时沿用普通容器写法，在交付中注明哪一层填充避让区及待核的颜色。

## 可选检查

- 设备截图核对边缘底色与源页面对应层、首末前景或底部页签的位置。如需取色，裁图放大并先确认安装的是本次 HAP。批量迁路由页时写脚本列出仍只有固定间距或注释的候选，只看报出的页面是否确实漏了布局表达式。

来源支持：3 张卡 · 3 次迁移 · 3 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 不涉及。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 例外与边界 / 原因 / 做法第 1 步〕支持沉浸式布局且应用主窗启用该布局时，可布局区域能与状态栏和导航区域重叠。非沉浸式布局生效时窗口布局避让状态栏和三键导航栏，实际内容可能还受宿主自己的内距约束。
- 〔适用情境 / 原因 / 做法第 1 步〕Stage 模型 API 10 起，组件 expandSafeArea(types?: Array<SafeAreaType>, edges?: Array<SafeAreaEdge>): T 设置绘制延伸。SYSTEM 对应系统栏，TOP、BOTTOM 分别对应上下边，组件边界需与相应避让区域重合且属性不向父子传递。固定高度或 auto 时绘制延伸不支持 BOTTOM，扩展区内的点击还可能被系统优先拦截。
- 〔适用情境 / 做法第 1、2 步〕从 API 11 起，Navigation 若未覆写扩展属性，默认针对上下边扩展 SYSTEM、KEYBOARD、CUTOUT，其中 CUTOUT 受组件安全区配置约束。配合 Navigation 的 NavDestination 若未覆写则默认对上下边扩展 SYSTEM。
- 〔例外与边界 / 原因 / 做法第 1、2、3、4 步〕组件 padding(value: Padding | Length | LocalizedPadding): T 设置内边距，不带单位的数值为 vp。Padding 的 top、bottom 分别设置上下内距，前景子组件的布局范围在该内距以内。
- 〔做法第 2 步〕ArkUI 状态管理 V1 的 StorageProp: (value: string) => PropertyDecorator 自 API 7 起支持，@StorageProp 属性随 AppStorage 同名键更新，属性本地赋值不会回写该键。
- 〔原因 / 做法第 3、4 步〕API 7 起，普通组件 backgroundColor(value: ResourceColor): T 设置组件背景色。它和 background、backgroundImage 同设时按背景叠加规则绘制，ResourceColor 可以随配置匹配到对应主题的颜色。
- 〔做法第 3、4 步〕API 7 起，layoutWeight(value: number | string): T 在尺寸确定的 Column、Row 或 Flex 父容器里分配主轴的剩余尺寸。有正权重的子组件按比例获得尺寸。height(value: Length): T 的百分比高度以父容器高度为基准。
- 〔做法第 4 步〕TabsAttribute.barHeight(value: Length): TabsAttribute 设置栏高，自 API 7 起支持数字、自 API 8 起支持 Length。固定栏高在 API 14 前不能扩展底部安全区，API 14 起可配合 safeAreaPadding（bottom 省略或传 0）扩展。当 vertical 为 false，API 9 起 barPosition(value: BarPosition): TabsAttribute 取 BarPosition.End 会将页签置底。
- 〔原因 / 做法第 3 步〕沉浸式窗口中，子内容层本来贴到窗口底边且与根异色时，底部内距挂在根 Column 上会在设备上露出根背景，形成与内容层不同的底部色带。
