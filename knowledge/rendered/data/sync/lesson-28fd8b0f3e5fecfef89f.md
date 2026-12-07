# 源端详情加载在本地库未命中时转服务端取数并落库（switchIfEmpty、downloadMissing），目标照迁该分支，不只查本地

## 何时使用

规格提取与功能切片实现阶段，移植详情页 ViewModel 的数据加载链（本地查询及本地未命中时的远端回退）时

## 适用情境

源 ViewModel 先查本地数据库，未命中时经 switchIfEmpty、flatMap 或名为 downloadMissing、findOrDownload 的分支请求服务端，取回条目与子项后以未订阅等状态写库；目标端可从搜索、发现页或分享链接打开本地尚无记录的条目。

## 原因

规格和实现只按本地查询函数名迁移时，Rx/Flow 链里的回退算子被当成语法细节丢掉；已收藏或已缓存的条目照常显示，首次访问的条目却显示未找到。

## 做法

1. 沿源端加载链逐个算子对照（filter、switchIfEmpty、flatMap、onErrorResumeNext），把本地为空时的远端取数、写库状态（如 subscribed = false）与写库后的重新读取写成独立的数据流与验收条目，并在目标实现。
2. 规格没写而源码有的回退分支，按源码实现并在回报里列为规格缺口，不以本地查询为空直接进入空态。

## 可选检查

- 对首次访问是否覆盖有疑问时，清空应用数据后从搜索或发现页打开一个未收藏条目，应能看到详情与子项。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 androidx.room room-common 2.0.0、2.8.5 源码包，room-compiler 2.3.0、2.8.5 源码包，room-rxjava2 2.8.5 源码包（Google Maven）；io.reactivex.rxjava2:rxjava 2.0.0、2.1.3、2.1.4、2.2.21，io.reactivex.rxjava3:rxjava 3.0.0、3.1.12，kotlinx-coroutines-rx2 1.11.0 源码包（Maven Central）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕RxJava 的 Maybe.switchIfEmpty：源 Maybe 无值完成（onComplete）时才订阅替代源，把替代源的结果下传；源发出值时直接下传，不订阅替代源；源出错时错误原样下传，不走替代源。重载 switchIfEmpty(MaybeSource) 返回 Maybe（rxjava 2.0.0 已有）；switchIfEmpty(SingleSource) 返回 Single，rxjava 2.1.3 没有、2.1.4 以实验性加入、源码注释记 2.2 起为正式 API；rxjava 3.0.0、3.1.12 两个重载都有。
- 〔做法第 1 步〕RxJava 的 Maybe.filter、Single.filter 都返回 Maybe：谓词为 true 时发出该值，为 false 时无值完成，接在后面的 switchIfEmpty 随之订阅替代源（Maybe.filter 在 rxjava 2.0.0、2.2.21、3.1.12，Single.filter 在 2.0.0、2.2.21 注释一致）。
- 〔做法第 1 步〕RxJava 2.x 的 Single.onErrorResumeNext(Single) 与 onErrorResumeNext(Function) 在出错时把控制交给另一个 Single，不调用 onError（rxjava 2.0.0、2.2.21）；rxjava 3.x 把传固定源的那个改名为 onErrorResumeWith(SingleSource)，onErrorResumeNext 只留按 Throwable 返回 SingleSource 的函数版本（3.0.0、3.1.12）。
- 〔适用情境 / 做法第 1 步〕Room 查询方法用 RxJava 类型返回、查不到行时：返回单个对象的 Single<T> 发出 EmptyResultSetException 错误（room-common 2.0.0、2.8.5 的 Query 注释），不会无值完成，所以接在后面的 switchIfEmpty 不会因此转去替代源；返回单个对象的 Maybe<T> 无值完成（room-compiler 2.3.0 生成 Maybe.fromCallable、room-rxjava2 2.8.5 用 rxMaybe，两者都把 null 结果当无值完成；更早版本未核）；返回 List<T> 的 Single、Maybe 查不到行时都正常发出空列表，既不报错也不无值完成，接在后面的 switchIfEmpty 同样不会转去替代源（room-compiler 2.3.0、2.8.5 生成的列表结果总是新建的列表，2.3.0 的数组结果同样是空数组）；Flowable<T>、Publisher<T> 结果为 null 时什么都不发，注释给的绕法是返回 Flowable<List<T>> 或数组，并且会在表数据变化时重新查询发出。
- 〔适用情境〕Room 查询方法返回 Kotlin Flow 时（room-common 2.8.5 的 Query 注释，更早版本未核）：Flow<T> 只取结果集第一行，查空表抛 NullPointerException；Flow<T?> 查空表发出 null；Flow<List<T>> 查空表发出空列表；表数据变化时重新查询再发出。
- 〔做法第 1 步〕relationalStore 判断查询有没有命中：RdbStore.query / querySql 返回的 ResultSet 在结果集为空时 goToFirstRow(): boolean 返回 false（声明注释，import { relationalStore } from '@kit.ArkData'，API 9；同一声明另列错误码 14800012「ResultSet is empty or pointer index is out of bounds」）；rowCount 是结果集的行数；ResultSet 用完要调用 close()，不关闭可能引起 FD 泄漏和内存泄漏。
- 〔做法第 1 步〕鸿蒙 HTTP 取数：http.createHttp() 得到的 HttpRequest.request(url: string, options?: HttpRequestOptions): Promise<HttpResponse>（import { http } from '@kit.NetworkKit'）需要 ohos.permission.INTERNET，没有权限报 201；文档说明写该接口只接收 5MB 以内的数据，要接收更多需在 HttpRequestOptions.maxLimit 里设置（API 11，没设时为 5×1024×1024 字节，最大 100×1024×1024 字节）或用 requestInStream 流式请求；同一说明另写自 API 23 起该接口支持的最大接收量为 50MB，API 23 之前为 5MB。
- 〔做法第 1 步〕relationalStore 事务：RdbStore.createTransaction(options?: TransactionOptions): Promise<Transaction>（API 14）创建一个事务对象并开始事务，没传 options 时为 DEFERRED；Transaction 上有 insert、delete(predicates: RdbPredicates)、update、commit()、rollback()；不同事务对象之间相互隔离；用事务对象做的插入、删除、更新不会被 on('dataChange') 监听到；一个 store 同时最多存在四个事务对象，超过返回 14800015；文档写明优先用 createTransaction。旧接口 beginTransaction()、commit()、rollBack()（API 9）不允许嵌套事务，也不支持在多进程或多线程中使用。
