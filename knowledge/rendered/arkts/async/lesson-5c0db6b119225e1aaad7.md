# 源端先插入再校验、由宽 catch 统一删除新记录时，目标回滚包住整个校验调用：返回 false 与抛异常都回滚

## 何时使用

功能实现阶段，实现或补全“先插入记录、再做远端校验、失败删除”的回滚（含接手前序任务留下的回滚桩）时

## 适用情境

源端先插入新记录（如新增的远程账户）再调用凭据校验；校验返回 false 时自行抛错，与协议客户端抛出的鉴权异常（服务端 401、鉴权结果不合格）及网络、解析异常一起落进同一个 catch (e: Exception)，在其中删除刚插入的记录并回报失败。目标的协议客户端同样以抛错报告被拒，调用点 await 校验时外面没有 try，回滚只写在校验函数的 false 分支里。

## 例外与边界

- 源端只在返回 false 时删除、异常照常外抛不删的，按源端保留
- 流程已被用户取消时，按源端取消后的实际执行决定是否删除（源端 catch 里的删除经 withContext 执行的挂起调用（如 Room 2.6.1 及以前、不在 Room 事务内调用的挂起 DAO 方法）完成时，取消后一调用就抛 CancellationException、删除不执行；Room 2.7.0 起不在事务内调用的挂起 DAO 方法在 Room 自己的协程作用域里执行、不随调用方取消，取消后删除照常写库，返回时才抛 CancellationException；删除包在 withContext(NonCancellable) 里或是不挂起的普通调用时，取消后照常执行）

## 原因

校验的失败走两条通道：返回 false 与抛异常。回滚只挂在 false 分支时，客户端以异常报告被拒，异常越过回滚直接冒泡，界面提示失败，刚插入的记录却留在列表里（带着被拒的地址等输入），只能手动删除。

## 做法

1. 写回滚前列出校验调用的全部失败通道：返回 false、协议客户端抛出的鉴权异常、网络与解析异常；对照源端调用方 try 包住的范围和本任务客户端已写下的抛错契约，确认它们都进入源端的删除分支。
2. 把回滚放在包住整个校验调用的 try/catch 里：catch 中先删除新记录，再重抛原错误交给界面；返回 false 时改为抛错、由同一个 catch 删除，不只在 false 分支删除，也不在两处各写一份。
3. 接手前序任务留下的回滚桩时，桩注释里的“失败时删除”按源端调用方 catch 的范围实现，涵盖各协议客户端的抛错路径。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1；kotlinx-coroutines-core-jvm 1.3.9、1.11.0；room-ktx 2.1.0、2.6.1，room-runtime-android 2.7.0、2.8.5，room-compiler 2.1.0（jar 字节码）、2.6.1、2.7.0、2.8.5（均为官方仓库的源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕Kotlin 的 catch (e: Exception) 捕获 java.lang.Exception 的全部子类：try 里自己 throw Exception(…) 的、IOException 一类受检异常、各种 RuntimeException，以及协程取消抛出的 java.util.concurrent.CancellationException（继承 IllegalStateException）；不捕获 java.lang.Error 的子类（如 OutOfMemoryError、StackOverflowError）
- 〔原因 / 做法第 2 步〕ArkTS 的 async 函数执行中抛出的异常会让它返回的 Promise 进入 rejected；在 async 函数里用 try/catch 包住 await，能捕获被拒绝的 Promise 的错误对象。await 外面没有 try 时，错误沿调用链向上传到最近的 try-catch。始终没被处理的 Promise 拒绝会触发 errorManager 的 globalUnhandledRejectionDetected 事件
- 〔做法第 2 步〕ArkTS 的 throw 只能抛 Error 及其子类的实例，抛其他类型编译报错（arkts-limited-throw，错误码 10605087）；catch 子句不能标注类型（arkts-no-types-in-catch，错误码 10605079），文档示例用 (e as Error) 读属性、用 throw e as Error 把捕获的错误原样抛给外层 catch；在 catch 里新建一个 Error 抛出会丢失原错误的 stack
- 〔原因〕ArkTS 注释里的 @throws 只是给调用者的提示，编译器不据此检查，也不强制调用处写 try-catch，所以 await 一个会抛错的函数而不包 try 照样能编译通过
- 〔例外与边界〕kotlinx.coroutines 的 withContext(context) { … } 一进入就检查合并后上下文的 Job 是否已取消（1.3.9 为 checkCompletion，1.11.0 为 ensureActive）：context 里没另带 Job 时这个 Job 就是调用方的，调用方已取消就直接抛 CancellationException、块不执行；块执行期间调用方被取消时，块的结果被丢弃并抛 CancellationException（换了调度器的在切回原调度器时丢弃）；context 里带 NonCancellable 时，块在父协程已取消时也照常执行，调度器不变的照常返回结果，换了调度器的切回时调用方已取消仍抛 CancellationException；context 里另带别的 Job（如某个协程作用域的 SupervisorJob）时，块以那个 Job 为父、不受调用方取消影响照常执行，换了调度器的在切回已取消的调用方时抛 CancellationException
- 〔例外与边界〕Room 的挂起 DAO 方法（suspend 的 @Insert、@Update、@Delete，以及 2.1.0 里还没有的 @Upsert）对调用方取消的反应随版本分两段：room 2.1.0–2.6.1 的 room-compiler 生成对 CoroutinesRoom.execute(db, true, callable) 的调用，它在数据库已打开且当前线程正处在 Room 事务中时直接执行，否则经 withContext(Room 的事务或查询调度器) 执行，这个上下文只有调度器、不带 Job，所以不在事务内调用时所在协程已取消就一调用即抛 CancellationException、语句不执行；room 2.7.0 起（已核 2.7.0、2.8.5，2.7.0 的预发布版未核）room-compiler 生成对 DBUtil.performSuspending 的调用，它在应用没有用 Room.Builder.setDriver 另设 SQLiteDriver 时的兼容模式下、数据库已打开且当前线程正处在事务中时直接执行，否则经 withContext(Room 自己协程作用域的上下文) 执行，这个上下文带 Room 的 SupervisorJob，执行语句的协程不是调用方的子协程，所在协程已取消时语句照常执行，结果返回到已取消的调用方时才抛 CancellationException
- 〔例外与边界〕kotlinx.coroutines 在 JVM 和安卓上的 CancellationException 是 java.util.concurrent.CancellationException 的 typealias（1.3.9、1.11.0 相同）；Job.cancel(cause) 只接受 CancellationException，以它结束的协程算正常取消，不算失败
