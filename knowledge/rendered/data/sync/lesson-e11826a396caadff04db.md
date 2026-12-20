# 源端 Room Flow/PagingSource 按查询涉及的全部表自动重查时，目标表失效监听覆盖每张依赖表，不借用只观察一张表的通道

## 何时使用

数据层与接线实现阶段，为由 Room Flow、PagingSource 驱动的列表、抽屉或计数接入目标的表失效通知与重查回调时

## 适用情境

源端 DAO 查询（含视图或联表）返回 Flow 或 PagingSource，Room 在查询读到的任一表写入后自动失效重查；目标用显式表名列表的观察接口触发重查，门面里已有只观察某一张表的通道（如文章计数）可复用；部分写入只通知自己写的那张表。

## 原因

Room 的 InvalidationTracker 按查询涉及的所有表（视图按其底表）派发失效；目标只订阅其中一张表时，只写另一张表的操作（如新增没有文章的订阅、改名）不触发重查，列表停在旧数据，直到重启或被订阅的那张表恰好变化。

## 做法

1. 列出源查询读到的全部表（FROM、JOIN、子查询与视图背后的表；返回类型带 @Relation 字段时，还有关联查询读到的表），对照目标各写入路径实际通知的表，给列表的失效回调订阅全部这些表；复用现成通道前先看它的表列表，缺的表另开一路观察接到同一回调，解除订阅时逐路退订。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105），本条未用鸿蒙声明；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 依赖库 androidx.room:room-compiler、room-runtime、room-paging 2.6.1 与 2.8.5（2.8.5 另看 room-runtime-android、room-paging-android），room-ktx 2.6.1，androidx.paging:paging-common 3.3.6（Google Maven 源码包）；不涉及平台资源与框架源码。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 原因 / 做法第 1 步〕Room 为返回 Flow 的 @Query 生成代码时，观察表列表取这条 SQL 里 FROM、JOIN 和子查询中出现的每个表名或视图名（WITH 子句定义的 CTE 名不算），再并上返回类型里 @Relation 字段的关联查询读到的表；生成的代码把这份列表交给 createFlow：收集开始时先查一次并发出结果，之后列表中任一张表失效就重查并再发一次，查询进行中又到的几次失效合并成一次重查（Room 2.6.1 与 2.8.5 源码一致，更早版本未核）
- 〔适用情境 / 原因〕Room 为返回 PagingSource 的 @Query（依赖 room-paging）生成 LimitOffsetPagingSource 的子类，传入按同样规则收集的观察表列表；列表中任一张表失效时这个 PagingSource 把自己标为失效（2.6.1 在第一次 load 时才登记观察；2.8.5 创建时就登记，首次加载完成之后才响应失效），Pager 收到失效回调后向 pagingSourceFactory 要一个新的 PagingSource 重新加载：新的一代从 getRefreshKey 算出的位置开始加载，Room 的 LimitOffsetPagingSource 取上一代的锚点位置减去 initialLoadSize 的一半（不小于 0），没有锚点时从第 0 条开始（room-paging 2.6.1、2.8.5；paging-common 3.3.6）
- 〔适用情境 / 原因 / 做法第 1 步〕查询读的是 @DatabaseView 时，Room 编译期把每个视图解析成它最终依赖的底表集合（视图里嵌套的视图逐层换成底表），生成的数据库把这份「视图 → 底表」映射交给 InvalidationTracker；Flow、PagingSource 的观察者登记时，列表里的视图名被换成它的全部底表，所以视图的任一底表写入都会让读这个视图的查询失效（Room 2.6.1 与 2.8.5 源码一致）
- 〔适用情境 / 原因〕Room 的失效按表计：InvalidationTracker 给每张正被观察的表装 AFTER INSERT、AFTER UPDATE、AFTER DELETE 触发器，这张表有行被插入、更新或删除就记为失效，不看改的是哪一列、查询结果变没变；经 Room 的写事务（生成的 DAO 写方法、runInTransaction、withTransaction 等）写入时，最外层事务结束后统一检查，通知观察了这张表的 Flow、PagingSource；不经 Room 事务的写入（如在 Room 事务之外直接用 SupportSQLiteDatabase 写），Room 不会自动发起这次检查，要手动调用 InvalidationTracker.refreshVersionsAsync()（2.8.5 另有 refreshAsync()）（Room 2.6.1 与 2.8.5 源码一致）
