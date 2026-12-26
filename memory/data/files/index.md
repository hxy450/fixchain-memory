# data/files

文件系统操作与导入导出：fileIo 建目录、移动与复制在目标已存在时的行为与幂等写法；导入导出按源端运行时与库默认语义实现（OOM 兜底、选择数量上限、zip 压缩方式、picker 显示名解码）；源端后台线程里的拷贝与导入改用异步 IO 或 taskpool；OutputStream 覆盖写改 fileIo 时的 TRUNC、短写与字节视图切片；gzip 损坏识别从抛异常改为魔数校验；原生后端承载的交换文件格式与同步协议在目标无后端时的实现路线（真实格式、N-API 移植或显式占位，不以自拟格式冒充）；zlib.decompressFile 的输出目录前提；安卓存储类型与设备路径前缀判定的移植；RandomAccessFile("rw") 同一句柄写入再回写时 fileIo 的打开访问位

[上一级](../index.md)

## 本级经验

- [OutputStream 覆盖写改成 fileIo：打开加 TRUNC，按 writeSync 返回值写完，字节视图按偏移切出 ArrayBuffer](lesson-4c93cca5dde48080b008.lesson.md)
  - 时机：数据与服务层实现阶段，把 Java FileOutputStream/openOutputStream 加 write(data) 的整文件写入翻译为 fileIo.openSync/writeSync，或把 Uint8Array 字节交给要求 ArrayBuffer 的接口时
  - 情境：源端以非追加方式打开输出流后一次 write(data) 覆盖整个文件；目标照参考示例写 openSync(WRITE_ONLY | CREATE) 加一次 writeSync，示例针对新建文件与字符串内容；要写的字节可能是 subarray 视图（如元数据写入器返回的切片）。
- [fileIo.mkdirSync 对已存在目录会抛 13900015：翻译“确保目录存在”时先判断或只放过该错误码，覆盖写先处理已存在目标](lesson-3f6b5d0b0ea6806a1b0c.lesson.md)
  - 时机：数据与服务层实现阶段，把 Android 的建目录、文件移动/复制落盘步骤翻译成 @kit.CoreFileKit fileIo 调用时
  - 情境：源端用 createOrExistsDir、mkdirs、getExternalFilesDir 保证目录存在，并在同一固定目录内重复下载、复制或覆盖（ignoreFilePathOccupy、exists 后 delete 再 copyTo）；目标用 fileIo.mkdirSync / moveFileSync / copyFileSync 实现同一管线。源端在同名非空文件已存在时直接复用、不再下载的短路分支要照样保留：第 2 步的删旧覆盖只用于源端确实覆盖写入的那一步，不改成每次都删旧重下。
- [zlib.decompressFile 的 outFile 必须是已存在的目录：先用 fileIo.mkdtemp 或建目录再传入，900002 先查输出目录](lesson-488d372172853de6423e.lesson.md)
  - 时机：数据与服务层实现阶段，用 @ohos.zlib 的 decompressFile 实现 ZIP 解压、为它准备输出目录或临时工作目录时；规格把源端按条目解压映射为整包解压时
  - 情境：源端按条目解压（zip4j、ZipInputStream 一类），写出每个条目前自动建父目录；目标改用 zlib.decompressFile 整包解到目标目录或临时目录再拷贝；SDK d.ts 对 outFile 只写“输出路径”，错误码只列 900002 The input destination file is invalid。
- [“不搬运设备旧数据”不覆盖应用自有的备份与原始库导入：源备份是普通 SQLite 时按源格式只读读取，不另造快照格式](lesson-b8d83026cb8503c93fcd.lesson.md)
  - 时机：规格提取阶段，为备份恢复与原始数据库导入确定交换文件格式及与源格式的兼容边界时；实现导入时遇到规格要求拒收源格式时
  - 情境：源应用的备份 ZIP 内含源端 Room/SQLite 库文件（本机库可选加密，导出备份前先解密），外部导入也可直接选单独的数据库文件；迁移范围排除设备旧数据搬迁与旧版本迁移向导，但保留面向用户的本地导入导出；目标数据库用 relationalStore。
  - 例外：交换文件确为未解密的加密库（如 SQLCipher 本机库）时，可划为差异（relationalStore 文档没有写 encrypt 或 cryptoParam 能打开 SQLCipher 生成的加密库），导入时给出明确提示
- [对 relationalStore 库文件做备份、恢复、删除时：文件名就是 StoreConfig.name，不补 .db](lesson-cb592602925b343b0d02.lesson.md)
  - 时机：数据层与界面实现阶段，为备份导出、覆盖恢复、删库等文件级操作确定关系库文件路径时
  - 情境：源应用用 context.getDatabasePath(库名) 直接复制或覆盖 Room/SQLite 库文件做备份与恢复，库名不带扩展名；目标用 relationalStore，并要自己拼库文件路径。
  - 例外：StoreConfig 设置了 customDir 或 rootDir 时按其配置的目录取，不套默认路径
- [文件导入导出按源端运行时与库默认语义实现：OOM 兜底不改成读前大小阈值，无数量上限就取目标 API 最大值，ZipOutputStream 默认 DEFLATED，picker URI 末段解码后作显示名](lesson-8534b92df38e546092fe.lesson.md)
  - 时机：规格提取与数据层实现阶段，把源端导入导出的异常兜底、压缩流、系统选择器返回值与数量限制映射为目标平台实现时
  - 情境：Android 导入导出只在 catch(OutOfMemoryError) 时提示文件过大、没有大小阈值；用 ZipOutputStream 打包且未调用 setMethod；以 getFileName 一类 helper 取 DISPLAY_NAME；选择器用 EXTRA_ALLOW_MULTIPLE 不限数量。目标使用 DocumentViewPicker 返回的 URI，系统 zip API 不能控制 entry 名与时间而改手写容器；规格可能把 OOM 兜底写成“读前长度预检”，派工也写了“文件大小上限校验”。 也包括源端保存对话框允许文件名留空、只补后缀，得到“.json”这类只有扩展名的名字再作为 MediaStore DISPLAY_NAME 写入（安卓落盘为“_.json”），目标改用 DocumentViewPicker.save，以 newFileNames 预填文件名。
  - 例外：确需上限或不同压缩方式时登记为有意偏离，并写明数值来源与可见影响
- [源端 RandomAccessFile("rw") 写入再回写时，fileIo 用 READ_WRITE 打开：CREATE、TRUNC 不给写权限](lesson-01b38feed57828a82ebc.lesson.md)
  - 时机：服务实现阶段，把 Java RandomAccessFile 或其他对同一文件既写又定位回写的句柄（写占位头、追加数据、seek 回写头字段，如流式写 WAV）翻译成 fileIo.openSync 的打开标志时
  - 情境：源端 RandomAccessFile(file, "rw") 打开后 setLength(0) 截断，写占位头（WAV 为 44 字节），用同一句柄追加 PCM，结束时回写头字段；目标同一功能里另有读取或播放端用只读 fd 打开已落盘的文件（如交给 AVPlayer），写入端的打开模式可能照抄成 READ_ONLY | CREATE | TRUNC。
- [源端 takePersistableUriPermission 存下 URI 供以后读写时：选定后持久授权，重启后先激活再访问](lesson-ab44450f9c4d7e2bfeaa.lesson.md)
  - 时机：迁移契约定稿与数据层实现阶段，决定系统选择器返回的 URI 在应用重启后如何继续读写时
  - 情境：安卓源码对系统选择器返回的 URI 调 takePersistableUriPermission 并把 URI 存进偏好供以后读写（如自动备份覆盖上次手动导出的文件）；目标用 DocumentViewPicker 取得 URI。
- [源端交给原生后端的交换文件格式或同步协议，目标没有后端时不用自拟格式或猜测的请求冒充：按上游源码实现真实格式或移植后端，依据取不到就保留显式占位](lesson-b8836938793765a90c23.lesson.md)
  - 时机：架构与规格阶段，为后端承载的导入导出、同步选实现路线时；数据层实现阶段落地导入导出或同步客户端、解除格式或协议占位时；编排收尾阶段处理“后端缺失”类回执时
  - 情境：源端标准交换文件（如 ZIP 内含 SQLite 与媒体的牌组包）或增量、完整同步协议由原生后端读写，Kotlin 层只有薄封装，看不到字节格式；规格要求与源端及其他客户端互通、行为等价，目标工程没有该后端，规格把协议标为未知或待抓包。
- [源端在后台线程执行的文件拷贝与导入改用异步 IO 或 taskpool：async 函数里调用 *Sync 接口仍阻塞主线程](lesson-ff5e8fbfb9ed491d99ee.lesson.md)
  - 时机：服务层实现阶段，把源端 AsyncTask、线程池或后台线程里的文件拷贝、读写与批量导入翻译为 ArkTS，并核对规格要求的并发或后台执行时
  - 情境：源端在 AsyncTask.doInBackground、executeOnExecutor(THREAD_POOL_EXECUTOR) 或 Executor 中拷贝附件、读写大文件，多个 URI 并行处理；规格或附录写明目标用 taskpool 并发、主线程只收束结果；实现者手里有 fileIo.copyFileSync、openSync/readSync 等同步接口。
- [源端提交下载前建暂存子目录时，目标在 request.agent.create 之前同样建好保存路径的父目录，不假定下载代理补建](lesson-3622a35655701020948d.lesson.md)
  - 时机：下载服务实现阶段，为下载任务构造保存路径（saveas）并确定目录初始化顺序时
  - 情境：源端下载入口在指定目标文件、提交任务前检查应用专属的暂存子目录，不存在就 mkdirs；目标把保存路径设在应用缓存目录下的子目录，直接调用 request.agent.create。新装或缓存被清理后，子目录可能不存在。
- [用 zlib 替代 GZIPInputStream 识别损坏数据时先校验 gzip 魔数：gzopen 'rb' 对非 gzip 输入不抛错](lesson-3d6d1981a3055c9a298b.lesson.md)
  - 时机：数据层实现阶段，把依赖 GZIPInputStream 抛异常识别损坏或非 gzip 数据的读取路径改写为 HarmonyOS zlib 时
  - 情境：源端读取 gzip 压缩的正文、缓存或备份文件，损坏或非 gzip 数据由 GZIPInputStream 抛 ZipException/EOFException 落入失败分支（如显示加载失败）；目标用 @ohos.zlib 的 gzopen(path, 'rb') 一类接口读取。
  - 例外：魔数校验只挡住非 gzip 输入；源端对头部正确、但正文截断（EOFException）或尾部 CRC、长度不符（ZipException）的数据同样走失败分支。加了魔数校验后，原有对读取或解压抛错的 catch 要保留并接到同一失败分支，不因有了魔数判断就删掉。
- [移植“所选文件 uri 含某子串才放行”的校验时：按源端实际放行范围改写，不照抄地址结构字面量](lesson-bd275f234cf367462a31.lesson.md)
  - 时机：规格提取与实现阶段，移植按文件 uri 或路径里的关键字放行、拒绝用户所选文件的校验时
  - 情境：源端对系统文档选择器返回的 uri.path 做子串判断（如 contains("document") 或文件名关键字）；目标改用 DocumentViewPicker 返回的 file://docs/… 地址。
- [移植安卓按存储类型或设备路径前缀判定的受限目录、root 分支时，不改写成鸿蒙绝对路径前缀：应用沙箱本身就在 /data/storage/ 下](lesson-698077e830e5461eb162.lesson.md)
  - 时机：功能实现与页面转换阶段，把源端受限目录、root 或“路径可访问”判定辅助函数，以及按存储类型分派的分支，翻译成目标侧的目录检查和按钮可用条件时
  - 情境：源端按文件对象携带的存储类型字段判定禁建目录（如经 SAF 访问的 Android/data、Android/obb），或用硬编码的安卓设备路径前缀（/storage、/mnt/media_rw 一类）判定 root、不匹配即要求 root 权限并禁用确认；目标应用实际浏览的是应用沙箱（context.filesDir 等，路径形如 /data/storage/el2/base/...）和用户授权的位置。
