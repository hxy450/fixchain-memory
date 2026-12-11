# Room 外键和 REPLACE 依赖级联而 ArkData 写入跨连接时，把约束落进持久 schema

ID：`lesson-cdfdae4b542bfb807d01` · 版本：1

[本主题](index.md)

## 何时使用

源 Room 或 SQLite schema 声明外键并依赖检查、更新或删除级联，尤其是 REPLACE 隐式删父行。目标普通 RdbStore 仅由 executeSql 打开 foreign_keys，之后让 querySql 或 createTransaction 读回并用结果拦住开库或首次导入。

## 适用情境

适用于普通可写库的多连接、独立事务和保留旧数据的升级。触发器方案覆盖跨表、立即校验、写入子行时父行已经存在且无循环级联的 ON UPDATE／DELETE CASCADE。

## 例外与边界

- 所有实际写连接均能在开始事务前启用并有运行验证时，可以使用源等效的原生外键。
- 自引用、循环依赖、同一语句后段才建立父行，以及延迟检查、SET NULL、SET DEFAULT 或限制动作按源语义分别处理。

## 原因

foreign_keys 只设置本连接，已开始的事务里切换无效。将一个连接的读值当全库保证，可能使启动报错，或让写入遗留孤儿和未按源级联的旧子行。

## 做法

1. 对照源 DDL、REPLACE 写点和目标开库、普通写与 createTransaction 调用链。如果目标只给某次连接设置或读回 foreign_keys，取消这类启动和每事务硬门，选随 schema 持久生效的约束，单连接替身只验证 SQL。
2. 立即约束和 CASCADE 用常驻表的非 TEMP 触发器。子表 BEFORE INSERT／UPDATE 校验旧外键定义要求的父键存在，用父列的亲和性、排序规则和组合列匹配，按源可空约定让带 NULL 的子键通过。不匹配用 RAISE(ABORT, ...) 拒绝语句。
3. 为源配置了级联的父键分别写 AFTER DELETE 删匹配旧键的子行，AFTER UPDATE 在父键确实变化时把匹配旧键的子行更新为新键。保留源的 REPLACE。依赖隐式删除触发级联时，先在执行实际 REPLACE 的同一连接启用 recursive_triggers，使用事务对象的入口在首条业务写入之前调用 Transaction.execute('PRAGMA recursive_triggers=ON')。
4. 新库建表即安装触发器，既有库按 schema 版本升级并保留数据。Stage API 14 起在 createTransaction 返回的同一 Transaction 读取 PRAGMA user_version，执行适用的 DDL 并写新版本，一起 commit，失败 rollback。有并行开库路径时用 TransactionType.IMMEDIATE 取得写事务后再读取版本。
5. 给升级夹具和正常写入口覆盖拒绝孤儿、父键改值、删除父行、冲突 REPLACE 与失败回滚。独立查询、普通写和事务用不同连接模拟，用原生链确认开库与首次导入均通过，未执行原生部分标待验。

## 可选检查

- 升级含历史数据的同一 schema，核原记录保留、已装触发器及既定孤儿处理，并覆盖事务回滚后旧数据和旧版本一起保留。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-aef75f4e761b1d5cc7c0](../../../store/cases/case-aef75f4e761b1d5cc7c0/0ba479c3d9c28c63992e7bf57b0929adfb0ad3b08ad727ca8178dd2cda0088fe.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`0ba479c3d9c28c63992e7bf57b0929adfb0ad3b08ad727ca8178dd2cda0088fe`
