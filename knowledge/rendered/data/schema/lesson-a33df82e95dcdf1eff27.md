# 源端交给 Room @Update 回写的实体主键为空（调用点传插入前的对象）时回写不生效：规格按实际效果写，目标不传带 id 的记录

## 何时使用

规格提取阶段，把源端服务方法里的数据库回写写成验收条目时；实现阶段决定把插入前的对象还是插入后带 id 的记录传给会回写数据库的服务方法时

## 适用情境

源端服务方法在成功分支用 entity.copy(字段 = …) 交给 Room @Update（或 @Delete）回写，例如凭据校验成功后用服务端返回的用户名改记录名；调用点先 insert 得到带 id 的新记录，却把插入前、主键仍为默认 null 的原对象传进这个方法；目标的更新接口按 id 写库，调用方手里是已入库、带 id 的记录。

## 例外与边界

- 调用点传入的实体已带主键（从库里读出，或用插入返回的 id 构造）时，回写照常生效，按源端实现

## 原因

Room @Update 按主键匹配已有行，匹配不到时不改库、不报错；主键为 null 的实体匹配不到任何行，这次回写在源端从不生效。只读服务方法体就把回写写成无条件验收，实现时再传入带 id 的记录，目标就做了源端从未做过的改写（如把用户设定的名称换成服务端昵称）。

## 做法

1. 规格写到服务方法里的 @Update、@Delete 回写时，逐个打开调用点，确认传入的实体是否已带主键（插入前的对象、用插入返回的 id 构造的副本、从库里读出的记录）；主键为空的路径按“不改任何行”写验收（例：新增后保留创建时设定的名称），不把方法体里的回写写成无条件要求。
2. 实现时保留调用点传入实体的身份：目标接口按 id 写库时，源端这条路径没写到行的，不传带 id 的记录，或给服务方法加开关让这条路径跳过回写；源端传入带主键实体的其他调用点照常回写。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1；room-common 2.1.0、room-common-jvm 2.8.5，room-runtime 2.6.1、room-runtime-android 2.8.5，room-compiler 2.6.1、2.8.5（均为官方仓库的源码包）；AOSP frameworks/base android-16.0.0_r1（SQLiteConnection 的 JNI）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕Room 的 @Update 方法按主键匹配：参数实体在库里已有同主键的行就更新这些行，没有就不改数据库（room-common 2.1.0 与 2.8.5 的注释原文相同）；@Update 方法可以声明返回 Int，取到的是实际更新的行数，匹配不到时为 0，不抛异常
- 〔原因 / 做法第 1 步〕room-compiler 2.6.1 与 2.8.5 给 @Update 生成的语句是 UPDATE OR <冲突策略> `表` SET `列` = ?,… WHERE `主键列` = ?（多列主键用 AND 连接；onConflict 没有另设时为 ABORT，设为 NONE 时不带 OR 子句，是 UPDATE `表` SET …），给 @Delete 生成的是 DELETE FROM `表` WHERE `主键列` = ?（多列主键同样用 AND）；两者都只按主键列定位行
- 〔原因〕Room 给可空的装箱整数字段（Kotlin 的 Int?、Long?）绑定参数时，值为 null 就 bindNull，否则绑定数值（room-compiler 2.6.1、2.8.5 的 BoxedPrimitiveColumnTypeAdapter）；可空自增主键为 null 的实体交给 @Update、@Delete 时，WHERE 里的主键参数绑定成 NULL
- 〔原因〕安卓 SQLiteStatement.executeUpdateDelete() 返回这条 UPDATE、DELETE 实际影响的行数；没有行匹配时返回 0，这不算错误、不抛异常
- 〔原因〕安卓设备上，把可空自增主键仍为 null 的插入前实体（用 copy(name = …) 改了名称）交给 Room 的 @Update 时，库里已插入的那一行名称不变，调用不报错、所在流程照常完成
- 〔适用情境 / 做法第 1 步〕@PrimaryKey(autoGenerate = true) 时，主键字段是 long、int 的，@Insert 把 0 当作未设；字段是 Long、Integer（Kotlin 的 Long?、Int?）的，@Insert 把 null 当作未设，由 SQLite 生成新主键（room-common 2.1.0、2.8.5）
- 〔适用情境 / 做法第 2 步〕单个实体的 @Insert 声明返回 Long 时，Room 只读取传入实体的字段来绑定 INSERT 参数，执行后返回新行的 SQLite rowId，没插入行时（如冲突策略 IGNORE 跳过）返回 -1（2.6.1 取安卓 SQLiteStatement.executeInsert 的返回值，2.8.5 由 Room 先查 changes() 再判断），不把生成的主键写回传入的对象；要带主键的实体得用返回的 id 另行构造
