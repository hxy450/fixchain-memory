# Room 迁 RDB 手写建表和插入时，按起始版本配 DDL，按生成规则传主键

ID：`lesson-bfe9cd102f3d541d045b` · 版本：4

[本主题](index.md)

## 何时使用

手头有 Room 各版 schema、列清单、迁移链或首建种子。目标用最终实体建基线表又逐级 ADD COLUMN、只靠 CREATE TABLE IF NOT EXISTS 或 `COUNT(*)=0` 判断首建、裸拼表列名，或在手写插入中传了 Room 用作未赋值的自增主键。

## 适用情境

用于 Room 到 SQLite RDB 的建库、升级和业务复制，也包括同源 Room DAO 的自增键批量插入。

## 例外与边界

- 源仅有当前 schema 时按已知结构首建，旧库存在时先按历史版本和表形状恢复。已有等效 SQL 标识符、版本链、首建动作及键分配时沿用。

## 原因

最终 schema 包含后续迁移的列，重复 ADD COLUMN 会让初始化中途失败。缺标识符引号会让 SQL 解析报错。整型生成键的 Room 哨兵直接写入 SQLite 会变成真键，重复键可能覆盖同批其他行。

## 做法

1. 核对 `Room.databaseBuilder` 的持久库名、`@Database(version=…)`、各版 schema、迁移入口、首建回调和 DAO 的自增键契约。发现空库按最终列 CREATE 后还跑迁移时，选择当前版直建并标最终版本，或按首版 DDL 建立后逐级迁移，手写 INSERT 把生成键哨兵当真键时走第 5 步。
2. 需保留库名时沿用源持久库名。用起始版本导出 schema 的 `createSql` 和索引 SQL，将 `${TABLE_NAME}` 换成带有效引号的实际表名，保留 notNull、主外键、索引和真实 DEFAULT。若只能手拼，用双引号包表名、列名、索引名及对应引用，名称内双引号写两次，值参数仍绑定，重命名、复制和丢弃的中间表只在各自迁移段存在。
3. 串行初始化时先读版本和表形状。空库直建当前结构时完成源首建动作并写最终版本，必须重放迁移时用首版导出结构或按已确认的历史 DDL 还原首版，将后续才新增的列、表和索引留在各自迁移并把首建动作放在其依赖满足的时点。旧库即使为空也从实际版本继续，无版本或部分表按已知形状恢复，已是正常当前版直接打开。
4. 按登记的起止版本在事务中执行首建、升级或批准回退。API 14 起用 `RdbStore.createTransaction()`，同一事务读写 `PRAGMA user_version`，对应 DDL 和数据成功后才写正整数版本并提交，失败回滚，API 10 起可用 `RdbStore.version` 查询最终版本。要求整批原子恢复时让本次导入共用一个事务。
5. 首建固定键和关联键按源写入 `ValuesBucket`，业务插入时遇 `@PrimaryKey(autoGenerate = true)` 的普通 INSERT、`INSERT OR REPLACE`、批量写和 `copy(id = 0)` 复制分支，`INTEGER PRIMARY KEY AUTOINCREMENT` 列遇 Room 非空整型的 0 或可空包装整型的 null 时省略该列和值，或在绑定时明确使用 SQL NULL，源确实提供的实际键原样绑定。各支单独构造值并标注生成分支，保留源的主键及 UNIQUE 冲突策略，子记录使用实际生成的父键。
6. 源对话框每次打开都列出内置目录并重新选择时，展示全目录且重置选择。确认只处理本次选择，已有同名记录时按源规则复制。

## 可选检查

- 在空库及每个需支持的旧库上顺序执行实际 DDL，核最终版本、索引、临时表移除和带引号列的读写，模拟失败核对回滚，核新库的预置 ID 和关联、删空重开后仍为空。
- 同组插入两条应生成不同键的记录再读回，另用显式已存在键检查源冲突策略，核手选复制遇同名时仍生成新 ID。

来源支持：5 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-648559f22685378197cb](../../../store/cases/case-648559f22685378197cb/3891c0b42c13a8ce5588b5bf3319bfda1753edd80a7e28c6299d19a8221c4120.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`3891c0b42c13a8ce5588b5bf3319bfda1753edd80a7e28c6299d19a8221c4120`
- [case-69e9fe864e45c19bce9d](../../../store/cases/case-69e9fe864e45c19bce9d/3a478cf77040c1f346a0d54db4be4ea9279279d86235d91f729ea7f0bac8c376.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`3a478cf77040c1f346a0d54db4be4ea9279279d86235d91f729ea7f0bac8c376`
- [case-a3f7f5fbc8635b723b96](../../../store/cases/case-a3f7f5fbc8635b723b96/db06b3443dfb147c6aed023ab8cf7e16ef466b9f387d0f0fb5d1b554f7ad09a6.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`db06b3443dfb147c6aed023ab8cf7e16ef466b9f387d0f0fb5d1b554f7ad09a6`
- [case-b2793695ef65617c820a](../../../store/cases/case-b2793695ef65617c820a/9c30f15ba64082b90317b9cb20aa187c32cf5f93197443b2a9a78fe723ec3a47.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`9c30f15ba64082b90317b9cb20aa187c32cf5f93197443b2a9a78fe723ec3a47`
- [case-db65a2776f5a1a45dbe4](../../../store/cases/case-db65a2776f5a1a45dbe4/7086ee950223767154b80b9dd74f0b096cc5bffcd029b27f2aa0e0be9b090aa6.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`7086ee950223767154b80b9dd74f0b096cc5bffcd029b27f2aa0e0be9b090aa6`
