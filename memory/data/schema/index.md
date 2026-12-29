# data/schema

Room 到 relationalStore 的库名、schema 版本、建表语句（含标识符加引号与关键字列名）与升级路径（基线建表与迁移重放一致），以及手写插入语句对自增主键的处理；SQLiteOpenHelper 的建库时机与打开契约（版本分派、失败后重试），Cursor.getString 读数值列的文本形态；relationalStore 共享写入口的单语句执行与事务接口选择（事务体含 await 时用 Transaction 对象）；DAO 受影响行数取 update/delete 返回值；自写多表写操作及其撤销的事务范围

[上一级](../index.md)

## 本级经验

- [Room 外键与级联落到 RdbStore 时用随库保存的触发器实现：PRAGMA foreign_keys 只对执行它的连接生效，不作打开库或事务的硬校验](lesson-4a111f31ed80f2250c08.lesson.md)
  - 时机：数据层实现阶段，把 Room 的 ForeignKey/CASCADE（或 SQLiteOpenHelper 每次打开时开启的外键约束）落到 relationalStore RdbStore 的打开、建表与事务封装时
  - 情境：源端实体声明 ForeignKey(onDelete/onUpdate = CASCADE)，写入用 OnConflictStrategy.REPLACE 并依赖父行被替换时级联删除子行；目标用 getRdbStore、executeSql、querySql 与 createTransaction 实现打开库、查询和整批导入事务，准备用 PRAGMA foreign_keys=ON 开启外键并读回校验。
  - 例外：源端没有外键约束、关系完整性由应用代码维护时，不另加触发器
- [Room 数据库落成 relationalStore 时保留库名、schema 版本与显式升级路径；基线建表与版本重放方式一致，迁移代码里的 xxx_new 是临时表](lesson-a6f300f9295ba538f23b.lesson.md)
  - 时机：数据层实现阶段，把 Room 数据库落成 relationalStore，确定库名、schema 版本、建表语句与升级路径时；以及评审或修复分诊缺表、重复列问题时
  - 情境：源端 Room @Database 声明 version，配 addMigrations/AutoMigration 与 fallbackToDestructiveMigration，迁移代码可能 ALTER TABLE ADD COLUMN、CREATE TABLE 或用 xxx_new 临时表重建后 RENAME；实体类只给出最终版本的表结构；规格要求显式版本化迁移、保留源 schema 历史与字段可空性。
  - 例外：schemas/&lt;Database&gt;/&lt;version&gt;.json 只在源端开启 schema 导出（@Database 的 exportSchema 为 true 且配置了 room.schemaLocation）并提交了产物时才有；没有这些文件时，列定义按实体注解和各 Migration 的 DDL 推出，并在报告里写明不是取自导出文件。；某段旧版本源端没有对应 Migration、靠 fallbackToDestructiveMigration 处理的，这一段照源端删表后按当前结构重建，不另编源端没有的增量迁移脚本。
- [SQLiteOpenHelper 构造不建库，首个 getReadable/WritableDatabase 才建：目标不在启动 init 里预建库，依赖“库文件是否存在”的流程（备份失败、恢复建库）按源路径保留](lesson-519f6769ca714500d9c3.lesson.md)
  - 时机：规格提取与数据层实现阶段，把继承 SQLiteOpenHelper 的 helper 与其调用方映射为 relationalStore 初始化时（源端启动路径只构造 helper、不调用 getReadable/WritableDatabase）
  - 情境：源 helper 继承 SQLiteOpenHelper，构造只调 super，启动路径只 new helper，DAO 可能没有调用方；目标准备在入口或服务构造里 getRdbStore/init 建库，备份读写依赖库文件是否存在。
  - 例外：源端启动路径本来就调用了 getReadable/WritableDatabase（或启动时就有 DAO 查询、写入）的，库在启动时就已创建，目标在同一时机打开库，不为套这条推迟建库；推迟只针对源端确实没有打开调用的路径。
- [relationalStore 事务体含 await 时用 createTransaction，不用 beginTransaction；单语句直接 await](lesson-a078efd3361b4abe58e3.lesson.md)
  - 时机：数据层实现阶段，为 relationalStore 普通（非向量）库的 DAO 共享写入口选择单语句执行或事务接口时
  - 情境：ArkTS 用 @kit.ArkData relationalStore 普通（非向量）关系库，DAO 的单条 INSERT/DELETE 经共享写入口执行；规格要求“写完才返回、失败不留半条记录、异常回滚”；SDK d.ts 中同时有 beginTransaction()/commit()/rollBack() 与 beginTrans(): Promise&lt;number&gt;、execute(sql, txId, args)、commit(txId)、rollback(txId) 两套事务写法，后者列出 801（Capability not supported）；data-layer skill 参考只给出前一套（API 14+ 另有 createTransaction()）。也包括事务体内要多次 await 异步写接口（insert/update/delete 或其他 DAO 方法），而同一 store 上可能同时有其他异步库操作或同一流程的并发调用。
  - 例外：单语句直接 await 只针对写入口本身：源端用 Room @Transaction 方法或 runInTransaction 把多条写入包成一体的，外层事务照留（按第 2 步用事务对象执行），不因每条语句各自原子就拆掉。；StoreConfig 配置 vector 为 true 的向量库上，beginTrans() 与带事务 ID 的 execute、commit、rollback 是文档支持的写法，不在这条的替换范围内。
- [relationalStore 写操作返回受影响行数时取 update/delete 的返回值，不在 executeSql 后另查 changes()](lesson-4ada94833c1fdf169dfe.lesson.md)
  - 时机：数据层实现阶段，为 UPDATE/DELETE 编写 DAO 方法或共享写入 helper，并决定受影响行数从哪里取时
  - 情境：源端 Room @Query UPDATE/DELETE 返回 Int，或目标 DAO 签名承诺 Promise&lt;number&gt; 受影响行数；目标 relationalStore 的 executeSql 返回 Promise&lt;void&gt;，update(values, predicates) 与 delete(predicates) 返回 Promise&lt;number&gt;。
- [relationalStore 手写或 ValuesBucket 插入时省略 Room autoGenerate 主键列：默认 0 是未赋值，写入即按主键冲突](lesson-5c101b4b3f08ab317202.lesson.md)
  - 时机：数据层实现阶段，把 Room 实体与 @Insert 方法翻译成 relationalStore 手写 INSERT/INSERT OR REPLACE SQL 或 ValuesBucket 插入（insert、batchInsert 带冲突策略）、决定自增主键列是否写入时
  - 情境：源 Room 实体用 @PrimaryKey(autoGenerate = true) val id = 0，行由映射函数新建且 id 保持默认 0，再经 @Insert(onConflict = REPLACE 或 IGNORE) 单条或批量写入；目标用 executeSql 手写插入，或把行装成 ValuesBucket 交给 insert/batchInsert，插入与更新共用一个按标志决定是否放入主键的 bucket 构造函数；行接口保留 id 字段。
  - 例外：源端确实为该行指定了非 0 的真实主键（如按固定 id 播种），此时照源端写入该值；主键声明为可空的 Long?/Int?（默认 null）时，Room 把 null 而不是 0 当作未赋值：值为 null 的新行同样省略该列，非 null 的值（含 0）照源端写入
- [手写 relationalStore 建表 SQL 时给表名与列名统一加引号，关键字列名尤其不能裸写](lesson-c55c56444f5271471a64.lesson.md)
  - 时机：数据层实现阶段，把 Room 实体或列清单手写成 relationalStore 的建表与索引 SQL 字符串时；规格或侦察阶段为实现者整理表结构列清单时
  - 情境：源端表结构由 Room 注解生成，Room 导出的 createSql 会给表名、列名加反引号；目标端用字符串数组手写 DDL 并在 init 中顺序执行，实体列名可能是 to、order、group、index、default、key 一类 SQL 关键字；SQL 写在字符串里，ArkTS 编译不检查。
- [源端交给 Room @Update 回写的实体主键为空（调用点传插入前的对象）时回写不生效：规格按实际效果写，目标不传带 id 的记录](lesson-a33df82e95dcdf1eff27.lesson.md)
  - 时机：规格提取阶段，把源端服务方法里的数据库回写写成验收条目时；实现阶段决定把插入前的对象还是插入后带 id 的记录传给会回写数据库的服务方法时
  - 情境：源端服务方法在成功分支用 entity.copy(字段 = …) 交给 Room @Update（或 @Delete）回写，例如凭据校验成功后用服务端返回的用户名改记录名；调用点先 insert 得到带 id 的新记录，却把插入前、主键仍为默认 null 的原对象传进这个方法；目标的更新接口按 id 写库，调用方手里是已入库、带 id 的记录。
  - 例外：调用点传入的实体已带主键（从库里读出，或用插入返回的 id 构造）时，回写照常生效，按源端实现
- [源端以 Cursor.getString 读数值列时复刻 CursorWindow 的文本转换（REAL 按 %g），不直接换成 getString](lesson-58deb5f78fd00dfe7a3b.lesson.md)
  - 时机：数据层实现阶段，把 SQLite Cursor 读取（尤其以 cursor.getString 读数值列）转成 relationalStore ResultSet 读取时
  - 情境：源端以 cursor.getString(i) 读取 REAL 或 INTEGER 列，再交给模型的 String 入口解析或直接显示；目标准备一对一改成 resultSet.getString(columnIndex)。
  - 例外：源端 getString 读到 NULL 字段返回的是 null：共享读取函数先用 isColumnNull 判空并原样返回 null，不把 NULL 格式化成 '0'、'0.0' 或空串；源端用 getDouble、getInt 等数值方法读的列不在这条范围内，照原方法迁移。
- [用 relationalStore 重写 SQLiteOpenHelper 子类时补齐基类打开契约：按版本号分派建表、升级与降级报错，打开失败后下次取库重试](lesson-65358a02b1bf9ef652d3.lesson.md)
  - 时机：数据层实现阶段，用 relationalStore 重写 SQLiteOpenHelper 子类的打开、建表与版本处理时；规格写“升级路径不迁移”“onCreate 即唯一入口”一类决策时
  - 情境：源 helper 以 super(context, name, factory, VERSION) 构造并覆写 onCreate/onUpgrade，DAO 每次经 getWritableDatabase/getReadableDatabase 取库；目标用 getRdbStore 单例、store.version 与缓存的初始化 Promise 实现。
  - 例外：源 helper 还覆写了 onConfigure 或 onOpen（如开启外键约束、WAL、执行 PRAGMA）时，基类在每次打开时都会调用它们（onConfigure 在版本比较之前、onOpen 在版本处理之后）；按这条补分派骨架时把这些每次打开都要做的设置一并保留，不只留建表和升级。其中外键约束在 SQLite 里逐连接生效：安卓 setForeignKeyConstraintsEnabled 由连接池应用到每条连接，onConfigure、onOpen 里 execSQL 的 PRAGMA foreign_keys 落在执行写语句和读写事务的主连接上；RdbStore 没有库级的外键开关，查询与事务走其他连接，打开时用 executeSql 执行一次 PRAGMA 覆盖不到它们，外键与级联改用随库保存的触发器保留（见本主题 Room 外键落到 RdbStore 的经验）。源端构造时另传了 minimumSupportedVersion 的，库内版本大于 0 且低于它时基类先删库再按版本 0 重新建表，这一支也照源端保留。
- [目标写出的库文件还要交给源端 Room 应用打开时，建库和升级同一事务写入当前版本的 room_master_table 身份哈希](lesson-6e76382c8048bb36f173.lesson.md)
  - 时机：数据层实现阶段，为替代 Room 的目标库写建库与版本升级路径，且库文件会经备份、导出交回源应用打开时
  - 情境：源应用用 Room（@Database(version=N)）并把库文件原样打进备份；目标用 relationalStore 重写建表与逐版迁移，备份要与源应用互通，包括旧版源备份在目标升级后再导出给源应用。
  - 例外：目标库文件不会交给源端 Room 打开（只做目标端自用，或互通走 JSON/CSV 等逻辑格式）
- [绕开已移植的 DAO/Manager 方法自写数据操作时，按源方法体追到 DAO，补齐多表回退、附带列、先删后插与联动清理](lesson-f475e1fbb8f0b6658b4b.lesson.md)
  - 时机：功能切片与数据层实现阶段，为播放、队列、归档等业务写按 ID 查询、写回进度、插入或状态变更时，尤其是改用自写 SQL、内存数组操作，或新建、包装与源端同名的门面方法时
  - 情境：源端业务操作经 Manager 到 DAO 层层委托：按 ID 查询先查主表、查不到再查另一实体表；写进度时另写交互时间等其他功能依赖的列；队列插入先按 ID 删除再插入；归档等状态变更在私有 helper 里取消下载、删副本、移出队列。目标端已有部分 DAO 或基础层移植，实现者却按本切片直接用到的表自写 SQL 或整表重写。
- [自写替代整体提交的多表写操作及其撤销时，同一事务写入全部表；撤销记录保存每处写入的逆操作并在一个事务里回放，不只存主记录快照](lesson-d3c946854646e63a0228.lesson.md)
  - 时机：数据层实现阶段，用本地数据库自写源端由后端或框架整体完成的多表写操作（如一次评分同时写卡片、复习日志与当日计数），并实现它的撤销与重做时
  - 情境：源端一次操作在一个事务里写多张表，撤销由后端的可撤销操作（undoableOp 一类）整体回滚；目标在 relationalStore 上自建写入与撤销栈，主实体有前后快照，日志表与计数表另行写入。
