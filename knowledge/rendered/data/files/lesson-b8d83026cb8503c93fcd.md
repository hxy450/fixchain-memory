# “不搬运设备旧数据”不覆盖应用自有的备份与原始库导入：源备份是普通 SQLite 时按源格式只读读取，不另造快照格式

## 何时使用

规格提取阶段，为备份恢复与原始数据库导入确定交换文件格式及与源格式的兼容边界时；实现导入时遇到规格要求拒收源格式时

## 适用情境

源应用的备份 ZIP 内含源端 Room/SQLite 库文件（本机库可选加密，导出备份前先解密），外部导入也可直接选单独的数据库文件；迁移范围排除设备旧数据搬迁与旧版本迁移向导，但保留面向用户的本地导入导出；目标数据库用 relationalStore。

## 例外与边界

- 交换文件确为未解密的加密库（如 SQLCipher 本机库）时，可划为差异（relationalStore 文档没有写 encrypt 或 cryptoParam 能打开 SQLCipher 生成的加密库），导入时给出明确提示

## 原因

把“不读取设备上的旧数据”扩展到用户自己选择的备份文件，或把“加密选项不兼容 SQLCipher”推成“普通 SQLite 不可读”，目标就只认自造的快照格式：用户用原应用导出的备份与数据库文件被报为无效，两端互通的用户功能丢失。

## 做法

1. 规格里把“不搬运设备旧数据、不做旧版本迁移向导”与“应用自有备份/导入文件格式”分开写：后者按源码的条目名（如数据库文件名常量）、文件类型和 schema 版本保持可读，不另造目标专用格式替代。
2. 声明“源格式不兼容”前，先按源码确认交换文件的字节形态（导出是否先解密、导入是否只读打开普通 SQLite），再核目标能力：把文件拷进应用私有库目录 context.databaseDir + '/rdb/'（StoreConfig 不设 customDir、rootDir 时 getRdbStore 在这里按 name 找库文件），name 取一个和应用自己的库不同的临时文件名（同一进程不能创建两个同名库），用 relationalStore.getRdbStore 以 isReadOnly: true 打开、核对 store.version，复用现有读取得到快照，读完关闭并 deleteRdbStore；只把确证不可读的分支划为差异。
3. 实现时规格要求拒收的正是源码导入实际读取的格式，把冲突交回编排者，不照写拒收分支；原始库导入按文件头（SQLite format 3 加 \0）与其他格式分流。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 源码 android-36.1；room-runtime 2.5.0、room-runtime-android 2.8.4、sqlite-framework 2.4.0（字节码，另看这三版的源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 2 步〕relationalStore.getRdbStore(context: Context, config: StoreConfig): Promise<RdbStore>（从 '@kit.ArkData' 导入 relationalStore，API 9 起）：对应路径下已有数据库文件时打开这个文件，没有时新建；StoreConfig 不设 customDir、rootDir 时，库文件在 context.databaseDir + '/rdb/' 下、文件名就是 StoreConfig.name；name 不能为空串、不能含路径分隔符 /，同一进程里不能创建两个同名的库；securityLevel 必填。路径无效报 14800010，库文件异常报 14800011，SQLite 打不开库文件报 14800030
- 〔做法第 2 步〕StoreConfig.isReadOnly?: boolean（API 12 起）：设为 true 时只允许从库里读，对库做写操作返回错误码 801；不设时库可读写
- 〔做法第 2 步〕StoreConfig.rootDir?: string（API 18 起，默认空串）：设了 rootDir 时，getRdbStore 打开 rootDir + '/' + customDir + '/' + name 这个现成的库文件，这样打开的库是只读的，写操作返回 801；该路径下没有库文件或没有读权限时返回 14800010。不设 rootDir 时，customDir（API 11 起）让库建在 context.databaseDir + '/rdb/' + customDir 下，路径超过 128 字节时开库失败、报 401
- 〔做法第 2 步〕RdbStore.version: number（API 10 起）：设置和读取数据库版本，值为正整数；读取和设置都会占用数据库连接
- 〔做法第 1、2 步〕安卓 SQLiteDatabase.getVersion() 读 PRAGMA user_version，setVersion(v) 写 PRAGMA user_version = v；SQLiteOpenHelper 打开库时，库里的 user_version 和构造时给的版本不同，就在一个事务里按 0 走 onCreate、更低走 onUpgrade、更高走 onDowngrade（onDowngrade 没被覆写时抛 SQLiteException），结束后 setVersion 成构造时给的版本；构造时给了 minimumSupportedVersion（不给时为 0）且库版本大于 0 又低于它时，先删库再重建；库只能以只读方式打开而版本不同时抛 SQLiteException
- 〔做法第 1、2 步〕Room 把 @Database 的 version 存成 SQLite 的 PRAGMA user_version：room-runtime 2.5.0 把它作为 SupportSQLiteOpenHelper.Callback 的 version，经 sqlite-framework 2.4.0 交给安卓 SQLiteOpenHelper、由它 setVersion；room-runtime-android 2.8.4 在 Builder 没设 SQLiteDriver（没调 setDriver）时同样走 SupportSQLiteOpenHelper 这条路，设了 SQLiteDriver 时才在驱动连接上直接执行 PRAGMA user_version = <version>。两版都在库里另建 room_master_table 存 schema 的 identity hash
- 〔做法第 2 步〕卡里鸿蒙设备上，安卓 Room 生成的未加密 SQLite 库文件拷进 context.databaseDir + '/rdb/' 后，relationalStore.getRdbStore 以 isReadOnly: true 能打开它，store.version 读出的是 Room 的 schema 版本，原来的表可以照常查询；读完 close 以后可以用 deleteRdbStore 删掉这份临时库
- 〔做法第 2 步〕RdbStore.close(): Promise<void>（API 12 起）关闭库；relationalStore.deleteRdbStore(context: Context, config: StoreConfig): Promise<void>（API 10 起）按 StoreConfig 删库，另有 deleteRdbStore(context: Context, name: string): Promise<void>（API 9 起）按文件名删；建库时 StoreConfig 设了 customDir 的必须用传 StoreConfig 的那个；删除成功后文档建议把库对象置为 null
- 〔例外与边界〕StoreConfig.encrypt 默认 false（不加密），建库后不能直接改（要用 API 22 起的 rekeyEx 变更）；API 14 起的 StoreConfig.cryptoParam 只在 encrypt 为 true 或密钥非空时生效，可配 encryptionKey、iterationCount（PBKDF2 迭代次数，默认 10000）、encryptionAlgo（默认 AES_256_GCM，另有 AES_256_CBC，API 22 起有 PLAIN_TEXT）、hmacAlgo（SHA1、SHA256、SHA512，默认 SHA256）、kdfAlgo（KDF_SHA1、KDF_SHA256、KDF_SHA512，默认与 hmacAlgo 同算法）、cryptoPageSize（1024 到 65536 之间 2 的幂，默认 1024 字节）；relationalStore 文档没有写能打开 SQLCipher 生成的加密库
