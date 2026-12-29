# 源小部件用 ListView/GridView 列出全部数据时，卡片页用 List 全量渲染，不自设行数上限

## 何时使用

规格提取、迁移计划与服务卡片实现阶段，为 RemoteViews 集合小部件确定卡片页承载方式与下发条数时

## 适用情境

源端桌面小部件用 ListView 或 GridView 加 RemoteViewsService 列出查询到的全部数据并可滚动，代码里没有条数上限；目标是 ArkTS 服务卡片。

## 例外与边界

- 源端在查询或 RemoteViewsFactory 里自己限制了条数时，按源端条数下发

## 原因

卡片高度只决定一屏看见几行，不决定应下发几条；未查证就认定卡片页承载不了长列表而设上限，超出的条目在桌面上滚动也看不到。

## 做法

1. 卡片页用 List + ForEach 按源顺序渲染提供方下发的全部行并可纵向滚动（ArkTS 卡片自 API 9 起支持 List，不支持左右滑动控件）。
2. 只有 SDK 声明或官方文档查到具体限制、迫使截断时，才把限制、保留条数和用户看不到什么写成待批决策。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 框架源码取 AOSP android-16.0.0_r1。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕集合小部件经 RemoteViews.setRemoteAdapter(Intent) 挂 RemoteViewsFactory 时，Android 15 及更早由宿主侧的 RemoteViewsAdapter 以 getCount() 的返回值作总条数、按滚动位置向 getViewAt 按需取项，缓存最多 40 项 RemoteViews（位图内存上限 2MB），超出时丢弃离请求位置较远的项、需要时重新取，缓存上限不减少可滚到的条数；Android 16 起（AOSP 发布配置开启了 remote_adapter_conversion）应用调 updateAppWidget 等发布时，框架在应用进程里从第 0 项起一次取齐成 RemoteCollectionItems，序列化体积超过该列表分到的上限（800000 字节扣掉 RemoteViews 其余部分后由各列表均分）或位图内存达到其份额时即停止，之后的项不下发、滚不到
- 〔适用情境〕ArkUI 的 Grid 与 Scroll 组件在声明里没有卡片能力标记（@form），文档也没有卡片能力说明，ArkTS 卡片页不能使用这两个组件
- 〔做法第 1 步〕List、ListItem 与 ForEach 是内置组件（不用 import），自 API 9 起可在 ArkTS 卡片页使用；List 的子组件只支持 ListItem、ListItemGroup 和自定义组件（可由 ForEach、if/else 生成）
- 〔做法第 1 步〕List 的 listDirection 默认 Axis.Vertical；组件内部已绑定手势实现跟手滚动，内容超出可视范围时可滚动
- 〔做法第 1 步〕List 主轴方向没设尺寸时：子组件总尺寸小于父组件尺寸时 List 随子组件总尺寸，超过时 List 取父组件的尺寸
- 〔做法第 1 步〕List 与 ForEach 结合时一次性创建全部子组件，只对屏幕范围内的节点布局和渲染，滑出范围的节点不销毁
- 〔做法第 1 步〕LazyForEach 在声明和文档里没有卡片能力标记；Repeat 自 API 12 起可在卡片使用，但它的 virtualScroll（懒加载）没有卡片能力标记
- 〔做法第 1 步〕List.lanes(value: number | LengthConstrain, gutter?) 自 API 9 起可在卡片使用：纵向滚动时 value 为列数（默认 1），gutter 为列间距
- 〔做法第 1 步〕ArkTS 卡片内不支持左右滑动的控件（避免与卡片使用方的手势冲突）；通用的 gesture、priorityGesture、parallelGesture、onTouch 在声明里没有卡片能力标记，onClick 有
- 〔原因 / 做法第 2 步〕卡片数据经 formBindingData.createFormBindingData 下发；经共享内存更新时数据总大小不超过 10MB、图片最多 20 张（API 19 及以下为 5 张、每张 2MB），createFormBindingDataEx（26.0.1 起，超出本机 SDK 的 API 23）图片最多 30 张；文档没有给列表行数的上限
