# 绕开已移植的 DAO/Manager 方法自写数据操作时，按源方法体追到 DAO，补齐多表回退、附带列、先删后插与联动清理

## 何时使用

功能切片与数据层实现阶段，为播放、队列、归档等业务写按 ID 查询、写回进度、插入或状态变更时，尤其是改用自写 SQL、内存数组操作，或新建、包装与源端同名的门面方法时

## 适用情境

源端业务操作经 Manager 到 DAO 层层委托：按 ID 查询先查主表、查不到再查另一实体表；写进度时另写交互时间等其他功能依赖的列；队列插入先按 ID 删除再插入；归档等状态变更在私有 helper 里取消下载、删副本、移出队列。目标端已有部分 DAO 或基础层移植，实现者却按本切片直接用到的表自写 SQL 或整表重写。

## 原因

这些行为不在方法名和验收条目里，只在源方法体与 DAO 实现里；自写实现只覆盖主路径时，导入的另一类实体查不到、依赖附带列的列表为空、同一项重复入队、归档后副本与队列残留，而且都不报错。

## 做法

1. 动手前沿源端调用链读到 DAO 层，列出被替代方法覆盖的实体表、每次写入的全部列、写前删除或去重、私有 helper 里的联动副作用；目标已有该方法的移植就直接调用，确需绕开时把清单逐项写进新实现，所有表都查不到才返回空。
2. 写完检索其他功能依赖的列（如历史列表按交互时间查询）和已移植 DAO 写方法的调用方：生产路径上没有写入者、调用方为零即为断链；同一存储里写同一集合的方法（插到下一项、追加、批量添加、恢复快照）用同一条去重规则。
3. 整表重写时核对表结构：主键为自增 ID、业务 ID 无唯一约束时，INSERT OR REPLACE 不会合并重复的业务 ID，去重在写入前完成。

来源支持：4 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1（android.database.sqlite.SQLiteDatabase）；AOSP platform/external/sqlite（android-11.0.0_r48 的 SQLite 3.28.0，android-16.0.0_r1 的 3.44.3、3.44.4）；androidx.room room-common 2.0.0、2.8.5 源码包（取自 Google Maven）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 3 步〕安卓 SQLiteDatabase 以 CONFLICT_REPLACE 写入时（insertWithOnConflict 拼出 INSERT OR REPLACE，replace() 也走它）：发生 UNIQUE 约束冲突，先删除造成冲突的已有行再插入或更新当前行，不报错；NOT NULL 冲突时把 NULL 换成该列定义的 DEFAULT 值，列没定义 DEFAULT 则按 ABORT 处理（这时 insertWithOnConflict 抛 SQLException，replace() 捕获后记日志、返回 -1）；CHECK 约束冲突时，CONFLICT_REPLACE 的注释写按 IGNORE 处理（跳过这一行、不报错），但安卓自带的 SQLite 实现（Android 11 的 3.28.0，Android 16 的 3.44.3、3.44.4）和 SQLite 官方文档都按 ABORT 处理，以实现为准：同样抛 SQLException、replace() 返回 -1，这一行不写入；为满足约束删行时，注释写不触发这些行的删除触发器，实现和官方文档是只在打开 PRAGMA recursive_triggers 时才触发（SQLite 默认关闭，安卓没改这个默认），没打开时不触发。这些处理只在出现约束冲突时发生：业务列既不是主键也没有 UNIQUE 约束（只有普通索引或没有索引）、写入的行也没带已存在的主键值时，不会冲突，旧行不被删除，同一业务值每写一次就多一行。
- 〔做法第 3 步〕relationalStore 的 ConflictResolution（API 10）有 ON_CONFLICT_NONE=0、ON_CONFLICT_ROLLBACK=1、ON_CONFLICT_ABORT=2、ON_CONFLICT_FAIL=3、ON_CONFLICT_IGNORE=4、ON_CONFLICT_REPLACE=5，文档要求用枚举名而不是数值；ON_CONFLICT_REPLACE 表示冲突发生时在插入或更新当前行之前删除导致约束违例的已有行、命令继续执行，ON_CONFLICT_IGNORE 表示跳过违反约束的行、继续处理后续行；各模式的说明都只针对冲突发生时。带冲突模式的写入接口：RdbStore.insert(table: string, values: ValuesBucket, conflict: ConflictResolution): Promise<number>（API 10，成功返回行 ID，否则返回 -1）、insertSync(table, values, conflict?)（API 12）、batchInsertWithConflictResolution(table: string, values: Array<ValuesBucket>, conflict: ConflictResolution): Promise<number>（API 18）、Transaction.insert(table, values, conflict?)（API 14）；import { relationalStore } from '@kit.ArkData'。
- 〔做法第 3 步〕Room（room-common 2.0.0 与 2.8.5 注释一致）：@PrimaryKey(autoGenerate = true) 让 SQLite 生成唯一 id，Insert 时非空整数字段为 0、可空整数字段为 null 视为未设（没写 autoGenerate 时为 false，不自动生成）；@Index 没写 unique 时是普通索引，unique = true 才拒绝重复；@Insert 没写 onConflict 时为 OnConflictStrategy.ABORT（冲突时中止事务，2.8.5 的注释写明事务回滚），@Insert(onConflict = OnConflictStrategy.REPLACE) 的说明是替换旧数据并继续事务，2.8.5 的注释另写：返回行 id 的 Insert 方法在 REPLACE 下不会返回 -1，在 IGNORE 下没插入的行返回 -1。
- 〔适用情境 / 做法第 1 步〕Room 的 @Transaction 用在抽象 Dao 的非抽象方法上时，生成的实现在一个数据库事务里执行原方法体，方法体不抛异常就标记事务成功，方法体里的删除和插入一起提交；@Insert、@Update、@Delete 方法本身总在事务里执行，加 @Transaction 没有影响；2.8.5 的注释另写 Room 同一时刻最多执行一个事务，其余排队、先来先执行。
- 〔做法第 1 步〕relationalStore 事务：RdbStore.createTransaction(options?: TransactionOptions): Promise<Transaction>（API 14）创建一个事务对象并开始事务，没传 options 时为 DEFERRED；Transaction 上有 insert、delete(predicates: RdbPredicates)、update、commit()、rollback()；不同事务对象之间相互隔离；用事务对象做的插入、删除、更新不会被 on('dataChange') 监听到；一个 store 同时最多存在四个事务对象，超过返回 14800015；文档写明优先用 createTransaction。旧接口 beginTransaction()、commit()、rollBack()（API 9）不允许嵌套事务，也不支持在多进程或多线程中使用。
- 〔做法第 1 步〕relationalStore 判断查询有没有命中：RdbStore.query / querySql 返回的 ResultSet 在结果集为空时 goToFirstRow(): boolean 返回 false（声明注释，import { relationalStore } from '@kit.ArkData'，API 9；同一声明另列错误码 14800012「ResultSet is empty or pointer index is out of bounds」）；rowCount 是结果集的行数；ResultSet 用完要调用 close()，不关闭可能引起 FD 泄漏和内存泄漏。
- 〔适用情境 / 做法第 1 步〕request.agent.remove(id: string): Promise<void>（import { request } from '@kit.BasicServicesKit'，API 10）移除属于调用方的任务：任务正在处理时被强制停止，调用后任务对象和它的回调被释放，任务已移除或不存在报 21900006；文档对 remove 的说明只涉及任务本身，没有提到删除已写出的文件。删除文件的接口是 fileIo.unlink(path: string): Promise<void> 或 unlinkSync(path: string)（import { fileIo } from '@kit.CoreFileKit'，API 9）。
