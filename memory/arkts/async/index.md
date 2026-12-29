# arkts/async

源端同步调用改成 ArkTS 异步（Promise/async）后新增的失败分支、加载态，异步初始化与用户输入的先后顺序，依赖先后生效的连续平台调用在网关内串行，单线程执行器改成 Promise 串行队列后的重入，仓库方法前置失败分支（未初始化、未授权）的错误通道，以及 Kit API catch 值（BusinessError）的取消息与按错误码分类（code 先归一再比较），以及源 API 以返回值表示被拒、以异常表示故障而目标都 reject 时的单次适配；源端阻塞到完成的 void 方法改 Promise 签名并逐层 await，BlockingQueue 常驻消费线程改 Promise 泵，提交挂起对象时先摘下再 await；构造期初始化改异步后的显式就绪门禁，同键任务先取消再覆盖时按句柄身份清理运行表

[上一级](../index.md)

## 本级经验

- [BlockingQueue 常驻消费线程改成 Promise 泵时，先入队启动泵再等成本占位，逐项 try/catch，泵标志在 finally 复位](lesson-15256c115e73ac0a1d86.lesson.md)
  - 时机：服务实现阶段，把源端常驻消费线程（while(true) queue.take()）与满队等待、成本占位改写成 ArkTS 按需启动的 Promise 消费循环时
  - 情境：源端处理线程常驻并阻塞在 BlockingQueue.take()，生产者在满队时阻塞等待空位，并按请求成本追加占位条目；目标没有阻塞原语，改成入队后启动一个异步泵，并提供 waitUntilDone 等待计数归零。前提是每项处理本身是 I/O 类异步调用（如文件读写、网络请求）或短任务：Promise 泵和调用方在同一线程上轮流执行，单项处理若是长时间同步计算，泵不会把它移出当前线程，这部分仍要另放到 TaskPool 或 Worker（泵的启动顺序和逐项异常隔离照本条做）。
- [Kit API 的 catch 值按 BusinessError 取 message 与 code，code 先 Number() 归一再比较错误码](lesson-b19162077a2ab886d809.lesson.md)
  - 时机：规格提取与服务实现阶段，迁移源端按异常类型分类、以 getMessage() 记录详情的 catch 分支时；按 SDK @throws 错误码为 Kit 调用编写异常分支判别时；编译修复阶段为满足 arkts-limited-throw 改写 catch 里的重新抛出时
  - 情境：目标 catch 到的是网络、文件、数据库、定位等 Kit API 抛出或拒绝的 BusinessError（运行时形态因接口而异：@ohos.net.http 拒绝的是带数值 code 与 message 的普通对象，不是 Error 实例；经 napi_throw_error 抛出的，如 geoLocationManager 的同步出错路径，是 Error 实例且 code 为字符串；经 napi_throw_business_error 的是 code 为数的 Error 实例；经 napi_create_error 的是 Error 实例，code 是数还是字符串取决于传入的值）；源端按 IllegalArgumentException、SocketTimeoutException、UnknownHostException 等异常类型分支；@ohos.net.http 的失败码为 2300000 加 libcurl 码。源端靠异常判出的 HTTP 状态失败（HttpURLConnection 读 4xx、5xx 响应时抛 FileNotFoundException 一类 IOException）在 @ohos.net.http 下不进 catch：请求照常完成，状态在响应的 responseCode 里，这类分支按 responseCode 判断，不在 catch 的错误码里找。也包括依据 d.ts @throws 列出的数值错误码（如定位开关关闭）决定等待、重试或失败，而 d.ts 把 BusinessError.code 声明为 number。
- [会 reject 的系统副作用（代理提醒调度、长时任务）接进启动、前台回调、导入或播放链时，按源端失败作用域隔离，不阻断核心步骤](lesson-5408de13b36721fe2086.lesson.md)
  - 时机：架构与实现阶段，把提醒/闹钟重排、权限刷新、导入后的提醒同步或媒体长时任务接到应用启动、onForeground、导入提交或播放/录音调用链上，并决定这些调用失败的影响范围时
  - 情境：源端这类副作用没有失败通道或自行吞掉失败（没有精确闹钟权限时由源端自己检查或捕获后静默跳过（AlarmManager 以 PendingIntent 设精确闹钟的调用本身，在 Android 12 起的系统上、targetSdk ≥ 31、没有 SCHEDULE_EXACT_ALARM（USE_EXACT_ALARM 只对 targetSdk ≥ 33 算数）且不在省电豁免名单时抛 SecurityException，不是静默），开机与权限变化的重排在独立 BroadcastReceiver 中进行，应用启动只恢复置顶通知并 catch 记日志；播放、录音由绑定 Service 承载，不依赖前台服务）；目标改用会 reject 的系统 API（reminderAgentManager.publishReminder 超出提醒数量上限时返回 1700002，startBackgroundRunning 申请被拒），并在核心步骤之前 await 在同一 Promise 链上。
  - 例外：源端该副作用失败本来就中止流程（如必须先拿到授权才继续的操作）时，按源端保留
- [单线程写执行器（已在执行线程时同步内联嵌套调用）改为 Promise 串行队列时，为重入调用提供不经队列的内部版本](lesson-cdc6de4ebcdeeadc287c.lesson.md)
  - 时机：数据层实现阶段，把源端单线程 Executor（调用方已在执行线程即同步内联）移植为异步串行队列时
  - 情境：源端写方法在已处于执行线程时直接内联执行嵌套调用（如按线程名判断后 runnable.run()）；目标队列任务体内会再调用同类公开写方法。
  - 例外：源端只是把任务交给普通单线程执行器、没有「已在执行线程就直接运行」的判断时，任务内的嵌套提交在源端本来就排在当前任务之后；目标端任务体内不 await 地调用同队列公开方法、让它排在后面，与源端顺序一致，不必改成内部版本。
- [同步读取改成异步 initialize 后，失败分支要复位状态并让页面离开加载态](lesson-338f11844f0010e46bc3.lesson.md)
  - 时机：功能实现阶段（ViewModel 与页面接线），把源端同步读取的设置或数据改成异步加载，并给页面加“加载完成前不显示或不可交互”的门时
  - 情境：源端在首帧前用 SharedPreferences 等同步接口读取（缺键用默认值），界面没有加载态或失败态；目标端改为 async 读取，ViewModel 暴露返回 Promise 的 initialize()，页面在 aboutToAppear 中调用，并用“已加载”标志在 LoadingProgress 与正式内容之间切换。
  - 例外：键不存在不是失败：Preferences.get 对缺键（值为 null 或类型不符）返回传入的默认值，和源端 defValue 的行为一致，首次启动缺键时照常用默认值进入正式内容，不为它显示错误或重试入口；本条的失败分支只管取实例、读取被拒绝这类真正的异常。
- [同键覆盖前先取消旧任务时，完成清理按句柄身份删除：运行表当前项仍是本次句柄才移除](lesson-f5183471e9c0e1189f6f.lesson.md)
  - 时机：后台任务或作业调度实现阶段，为“同一 id 再次启动时先取消旧任务再写入新任务”编写运行表与 finally/完成回调的清理逻辑时
  - 情境：源端或已批准的差异要求同一 workId 任何时刻最多一个运行实例：再次启动时取消旧句柄并写入新句柄；目标在 finally 或完成回调里清理运行表，旧任务可能晚于新任务开始后才结束。
- [命令改走 Promise 串行队列且调用方要等保存结果时，向调用方返回本条命令的执行 Promise（保留拒绝），队尾另存吞掉错误的链：调用方不等队列排空](lesson-747c01fae2c86016f3e1.lesson.md)
  - 时机：数据层与页面接线阶段，把源端命令执行器（后台任务队列、单线程执行器）改写成 Promise 串行队列，并让创建、编辑等入口等待保存结果时
  - 情境：源端把命令交给后台任务顺序执行，执行后通知监听器，调用方要能得知单条命令的失败（这一要求可来自源端返回的单条结果，也可来自目标规格或服务契约；源端只用协程 join、joinAll 等待排空时，等待者拿不到单条命令的异常）；目标用 tail = tail.then(...).catch(...) 串接 FIFO，入口 await 的是队列排空信号或吞掉错误后的队尾链。
- [异步初始化里，用户可编辑的输入状态在第一个 await 之前写入初值；源端初始化本是同步的就保持同步，不加输入门控、不吞异常](lesson-843a70afd7e08bfed97c.lesson.md)
  - 时机：ViewModel 实现阶段，编排页面初始化方法中异步存储/SDK 绑定与输入状态初值的先后顺序时；切片实现阶段把源端构造器或 onCreate 里的同步初始化（取尺寸、解码位图、开局）移到组件生命周期，决定是否异步、怎样处理异常时
  - 情境：源页面在初始化时同步写入关键词或输入框文本，操作读取实时输入；目标输入框双向绑定 ViewModel 字段，初始化方法内含 await（存储、历史、SDK 绑定），页面生命周期回调以不等待的方式调用它。 也包括源端在 Activity.onCreate 或自定义 View 构造器里同步完成取尺寸、初始化与位图解码，之后才接收输入，其中一条路径是规格要求照搬的未捕获异常崩溃；目标 SDK 对这些步骤同时提供 Promise 与 Sync 接口，写者准备在 aboutToAppear 里调用不等待的 async 启动函数、catch 只记日志，并用 booted/ready 标志拦截输入。 ## 例外与边界 - 源端初始化本身就是异步的（放在后台线程、协程、回调或 Future 里完成）时，异步是源端行为，目标保持异步，只按做法第 1 步把输入类初值放在第一个 await 之前，不改成同步。 - 目标 SDK 对某一步只有 Promise 或回调形式、没有 Sync 变体时（如 window.getLastWindow），这一步不在“改用 Sync 变体”的范围内；“不加捕获”只针对源端本来不捕获、会崩溃的路径，源端自己 try/catch 处理的异常照源端保留捕获。
- [源 API 用返回值表示“被拒”、用异常表示故障，而目标 SDK 两者都 reject 时，用一个单次原语适配器还原三态，所有重试与返回码路径都经它](lesson-47faf26b44bb4075b0d2.lesson.md)
  - 时机：服务或引擎实现阶段，把以 boolean 返回业务结果、以异常表示 I/O 失败或目标丢失的源 API（如 MIFARE 扇区认证）映射到只以 Promise reject 报错的 SDK，并实现带重试或返回码的上层方法时
  - 情境：源方法返回 false 表示被拒并据此按偏好重试，只有 IOException、TagLostException 等才立即失败；目标方法返回 Promise&lt;void&gt;，被拒与 I/O、状态异常都以 BusinessError reject，d.ts 只列错误码、不说明各码对应哪种情形；同一文件里可能已有区分两者的单次函数，却只被部分路径调用。
- [源列表经 switchMap、flatMapLatest 随条件换数据源时，目标丢弃旧条件的在途结果](lesson-600108070625168a60e5.lesson.md)
  - 时机：规格提取与数据层实现阶段，把随筛选条件切换数据源的 LiveData/Flow 改为 Promise 查询时
  - 情境：源端 ViewModel 用 switchMap、flatMapLatest、collectLatest 随搜索词或筛选条件切换数据源并由 Room 失效重查；目标没有同类机制，条件变化、数据变更刷新、订阅首查各发起一次异步查询再推给观察者。
- [源端“目标不存在即返回空或静默”的查询与取消，对应鸿蒙 API 以错误码 reject：只捕获该码转回源语义](lesson-78d3c017b11f29563d19.lesson.md)
  - 时机：系统能力实现阶段，把源端“取不到就创建”的查询（如 KeyStore.getKey 返回 null 后生成密钥）或“对象可能已不存在也照样调用”的取消（如 NotificationManager.cancel）映射到鸿蒙 API 时；把收起软键盘这类“无事可做也不报错”的辅助调用封装成共享服务、并 await 在主操作之前时；或源端没有对应查询（凭据用写死的密钥做对称加密），目标改由 HUKS 生成并保管密钥、首次使用前自行写密钥存在性检查时
  - 情境：源端依赖“目标不存在时返回 null/false 或静默无操作”，调用结果直接决定首启初始化、删除或归档等主流程能否继续；目标 API 在 d.ts 的 @throws 里为“目标不存在”单列错误码（如 huks.isKeyItemExist、notificationManager.cancel），文档注释位于声明行之上。 也包括源端 InputMethodManager.hideSoftInputFromWindow（没有可收的键盘时不抛错，只返回布尔值，返回值不表示键盘是否真被收起：targetSdk 低于 36 时多为 false，Android 15 上打开了 refactorInsetsController 或异步 useZeroJankProxy 特性开关的系统构建也可能为 true（Android 16 只在 android-16.0.0_r1、r2 关闭 refactorInsetsController 而 useZeroJankProxy 异步时可能为 true）；Android 16 上 targetSdk 36 及以上的应用为 true，android-16.0.0_r1、r2 还要 refactorInsetsController 开关打开），目标改用 inputMethod.getController().hideTextInput()，它在没有绑定的编辑框或输入法客户端已解绑时以错误码 reject，而收键盘被 await 在生成、跳转等主操作之前。 也包括源端没有“取不到”这一步（如用写死的密钥做 DES 加解密），目标改为在 HUKS 别名下生成 AES 密钥，首次使用前由目标自己判断密钥是否存在再生成；首次安装时别名下必然还没有密钥。
  - 例外：源端本来就把“不存在”当错误并中止流程时，按源端保留错误
- [源端先插入再校验、由宽 catch 统一删除新记录时，目标回滚包住整个校验调用：返回 false 与抛异常都回滚](lesson-5c0db6b119225e1aaad7.lesson.md)
  - 时机：功能实现阶段，实现或补全“先插入记录、再做远端校验、失败删除”的回滚（含接手前序任务留下的回滚桩）时
  - 情境：源端先插入新记录（如新增的远程账户）再调用凭据校验；校验返回 false 时自行抛错，与协议客户端抛出的鉴权异常（服务端 401、鉴权结果不合格）及网络、解析异常一起落进同一个 catch (e: Exception)，在其中删除刚插入的记录并回报失败。目标的协议客户端同样以抛错报告被拒，调用点 await 校验时外面没有 try，回滚只写在校验函数的 false 分支里。
  - 例外：源端只在返回 false 时删除、异常照常外抛不删的，按源端保留；流程已被用户取消时，按源端取消后的实际执行决定是否删除（源端 catch 里的删除经 withContext 执行的挂起调用（如 Room 2.6.1 及以前、不在 Room 事务内调用的挂起 DAO 方法）完成时，取消后一调用就抛 CancellationException、删除不执行；Room 2.7.0 起不在事务内调用的挂起 DAO 方法在 Room 自己的协程作用域里执行、不随调用方取消，取消后删除照常写库，返回时才抛 CancellationException；删除包在 withContext(NonCancellable) 里或是不挂起的普通调用时，取消后照常执行）
- [源端协程 Job 被取消（弹窗取消、新输入取消上一次防抖搜索）时，目标给每次提交或输入发取消令牌，每个 await 后、副作用前检查](lesson-42c550a87c6b63e87344.lesson.md)
  - 时机：功能实现阶段，把源端由协程 Job 承载、弹窗可取消的多步异步流程（如入库→远端认证→首轮同步→成功跳转）改写成 async/Promise，并接线弹窗的取消、点遮罩与系统返回时；把源端“新输入先取消上一个 Job、再在新 Job 里 delay 防抖后搜索”改写成定时器加 Promise 时
  - 情境：源端 ViewModel 把流程放进 job = scope.launch { … }，弹窗的 Cancel 按钮与 onDismissRequest（点遮罩、系统返回）先调用取消方法（job?.cancel() 并复位加载态）再隐藏弹窗；目标用 Promise 链实现同一流程，关闭弹窗只清焦点、复位加载态并隐藏弹窗，已发出的请求和其后的 await 链照常执行。也包括搜索输入：源端每次输入先 cancel 上一个搜索 Job，再 launch 一个先 delay 防抖、后发起挂起式网络请求的新 Job，同一个 Job 覆盖防抖等待和在途请求；目标只用 clearTimeout 清掉还没触发的定时器，已发出的旧请求仍会写回结果、清空列表或关闭加载态。
  - 例外：源端流程不持有 Job、关闭弹窗不取消时，不新增取消，按源端照常完成
- [源端同步的“提交挂起对象后清空字段”改成含 await 的实现时，先摘下对象并清空字段，再 await 提交](lesson-39506b537e290273ecb1.lesson.md)
  - 时机：实现阶段，把源端在单个同步方法里“取出挂起的批次或请求 → 入队或保存 → 字段置空”的逻辑改写为 ArkTS 异步方法时
  - 情境：源端在主线程同步执行入队或保存后把 pending 字段置 null，期间不会有新对象写入；目标的入队或保存可能 await（队列满时等待槽位、异步写入），等待期间其他回调可能新建对象并写入同一字段。
- [源端后台线程或回调里写的字段，调用方发起后又同步写同一字段时，按实际生效顺序推导结果；改成同步调用要把调用方的写挪到调用之前](lesson-3cdb1fea9a29344c9205.lesson.md)
  - 时机：规格提取阶段把源端 Thread、Handler.post、异步回调里写入的状态翻译成目标契约与验收时；实现阶段把源端后台加载改成同步调用，或把源端发起函数内同步执行的回调改成异步完成后才执行（如启动改为 Promise 链）时
  - 情境：源端方法启动后台线程（new Thread、Handler.post、AsyncTask、异步回调），成功后在线程里写某个字段；调用方在发起它之后紧接着在主线程同步写同一字段（如先发起加载、再把该字段清零）。目标把这段后台工作改成事件循环内的同步执行，或规格按代码书写顺序推导可观察结果。也包括反方向：源端发起函数内同步执行的回调先写字段（如启动时“计数为 0 才按偏好初始化”），调用方在发起返回后再写同一字段（如递减剩余次数）；目标把发起改成 Promise 链，回调要等异步完成才执行。 也包括 JS/TS 源端未 await 的 async 赋值与随后同步执行的初始化并存：如 i18n 初始化时设备语言的异步分支尚未返回，init 读到空值、由检测插件（navigator.language）裁决；规格可能把这条落败分支当作“文档化意图”写进契约。
- [源端在构造期同步完成 initialize 的客户端，目标设显式就绪门禁：未就绪按源端返回未初始化错误，逐次守卫里不顺手自行初始化](lesson-9b880b43ef451669814e.lesson.md)
  - 时机：服务层实现阶段，把构造函数里 runBlocking { initialize() } 的客户端改成 ArkTS 异步 initialize，并为各业务方法与后台入口编写就绪判断时
  - 情境：源端客户端构造即完成初始化，业务方法经 safeBlock 一类守卫在未就绪时返回固定错误码（如 1001），不发请求；目标改为异步 initialize，界面、后台作业等多个入口都会调用客户端。
- [源端连续的同步平台调用（先取消再振动、先停止再启动）映射到返回 Promise 的 API 时，在网关内串行发出或改用同步变体，不各自 fire-and-forget](lesson-ba0cb144aa48f9584060.lesson.md)
  - 时机：功能实现阶段封装平台能力网关，把源端依赖先后生效的连续同步系统调用映射为返回 Promise 的目标 API 时；规格提取阶段为这类映射写契约时
  - 情境：源端在同一方法里依次同步调用两个平台方法且后者依赖前者已生效（如 Vibrator.cancel() 后立刻 vibrate(pattern)）；目标 API（如 vibrator.stopVibration/startVibration）返回 Promise，网关接口按规格声明为 void，调用方仍按源顺序逐个调用。
- [源端阻塞到完成才返回的 void 方法（排空队列、关闭设备、停录）改为 Promise 签名并逐层 await，销毁、重启、重开排在完成之后](lesson-b1991f633e5307abdc4d.lesson.md)
  - 时机：规格提取写接口清单、跨切片 seam 设计、实现与接线阶段，把源端阻塞式等待或同步关闭/停止映射为 ArkTS 异步实现，并决定签名与调用方是否 await 时
  - 情境：源端 void 方法内部阻塞到工作完成（waitUntilDone 排空保存队列、后台线程同步 stop+release 后才置 CLOSED、MediaRecorder 同步 stop/release），验收要求“X 先于 Y”（保存先于销毁或重启、关闭完成才回调或重开）；目标对应接口返回 Promise，规格接口表或占位 seam 照搬 Java 的 void 签名，页面生命周期回调（aboutToDisappear）不能 await。UIAbility.onDestroy 不在此列：它可以返回 Promise，平台等它完成后才继续后续生命周期，落在这里的序列直接 await，不必按做法第 2 步只发起；onWindowStageDestroy、onBackground 和 aboutToDisappear 一样只返回 void。
  - 例外：源端本身就是异步完成且调用方不等待（回调、未 join 的 Future）时，按源端时序迁移，不额外补等待或取消 - 源端的等待设了上限（如销毁时最多等关闭任务若干毫秒）时，目标保留同样的上限，到时按源端超时后的路径继续，不改成无限等待
- [用 Promise 泵复刻带容量和溢出策略的 Kotlin Channel 任务队列时，空闲时已启动泵但还没取走的首任务不占容量](lesson-5a0feb417d320792ea33.lesson.md)
  - 时机：实现阶段，为 Kotlin Channel 或基于它的有界任务队列、协程执行器写 ArkTS 等价物，决定队满判断与丢弃位置时
  - 情境：源端队列带容量和 BufferOverflow 策略（DROP_OLDEST、DROP_LATEST、SUSPEND），有挂起等待的消费者；目标用数组加异步泵模拟，泵先让出一次事件循环才取首个任务，enqueue 立即返回。
  - 例外：源端是无限容量队列，或提交会清空队列只保留最新任务（replace 语义）
- [缓存 Promise 做单飞的入口方法不声明 async，直接返回缓存的实例：async 每次返回新的包装 Promise，只保证结果相同、不保证实例相同](lesson-24a6af9f04763e8cda90.lesson.md)
  - 时机：服务层或 ViewModel 实现阶段，为一次性异步入口（启动恢复、首次加载）写单飞防重并确定方法签名、且契约或注释要求重复调用返回同一 Promise 实例时
  - 情境：规格要求返回 Promise 的入口重复调用只执行一次；实现用静态或成员字段缓存首次的 Promise，并在注释或契约里声称重入共享同一 Promise；同类其他方法多写成 async。
  - 例外：契约和测试只要求工作只执行一次、不要求同一实例时，已写成 async 的入口不算错，不为此改签名。；去掉 async 后，入口里在返回缓存之前同步抛出的异常会直接抛给调用方，不再变成被拒绝的 Promise；入口只做取缓存和存缓存，可能抛错的逻辑全部放进被缓存的私有 async 工作函数。
- [需授权、需初始化或依赖定位坐标的仓库方法，前置条件缺失时按源端分支处理（改走其他查询，或走与声明一致的错误通道），不静默返回空集合](lesson-5c703b4b1128e37dbef5.lesson.md)
  - 时机：数据层实现阶段，为依赖上下文与运行时权限的枚举、查询类仓库方法编写前置失败分支（上下文未初始化、未授权、枚举失败）时；为依赖定位的附近列表确定无坐标、未授权时的查询分支与结果状态时
  - 情境：仓库方法依赖 UIAbilityContext 与运行时权限（如媒体读取）；规格或源端要求失败时由调用方显示错误提示，调用方靠捕获异常区分“出错”与“确实为空”的空态引导；方法还会把结果写入缓存。也包括依赖定位的附近列表：源端有权限且有坐标时按坐标加半径搜索，无权限或坐标未知时仍按当前城市查询；目标坐标可能未知，决策要求失败保持显式错误、不伪造空成功，页面只有加载中、错误信息与列表三个状态，空列表落入预写的“附近无站点”空态。
