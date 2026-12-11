# Room 更新或删除的行数被调用方消费时，从本次 RDB 写入取数

ID：`lesson-fef28521f4c3de5c7623` · 版本：1

[本主题](index.md)

## 何时使用

源 Room 的 UPDATE 或 DELETE 返回 Int，或目标 DAO 已承诺 Promise<number>。目标用 executeSql 后另起 SELECT changes()，或把复杂写入之前的匹配条数直接当成已修改条数。

## 适用情境

用于普通可写关系库的写入契约。包括 RdbPredicates 可表达的修改，以及依赖子查询或原列值的修改。

## 例外与边界

- 源无计数契约且无人消费行数时按原写入出口返回。源约定匹配数时依其定义返回匹配数，已从等效写入取得计数时沿用。

## 原因

changes() 是上一次写入的连接状态，独立查询没有把计数和本次写操作绑定。写入可以成功而界面或同步状态收到零。并发还会令写前匹配数过时。

## 做法

1. 遇到数值返回的写方法，先确认消费者要本次直接影响行数还是匹配数。普通库能用 RdbPredicates 表达时，自 API 9 用 RdbStore.update(values, predicates) 或 delete(predicates) 的返回值。API 14 起已经处于独立 Transaction 时用该对象的 update 或 delete。
2. 源表达式依赖原列时，在同一受保护事务内读旧值并写回等效结果，如 COALESCE 保留原非空，随后汇总相同约束下每次实际写入的计数。子查询可转成等效 ID 集时，在同一事务选 ID 并按原谓词更新或删除，空集返回零。
3. 必须保留整条带子查询的 SQL 时，只有源或已验证路径的契约等于同一 WHERE 的匹配数，且计数和写入间候选不变时，才在同一写边界内先 count(*)，实际写入成功后返回该数。失败沿原错误出口。冲突跳过等会使匹配数与影响数不同的路径，使用能报告本次写入结果的实现。

## 可选检查

- 核零命中、存在命中、原列非空与空、含子查询以及同库交错写入的结果。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-e6ec1491a065e800a4f8](../../../store/cases/case-e6ec1491a065e800a4f8/866b6acfa73b2e7b45da07fdac76965935188499ebe4dcb405fc45af12241fed.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:5
  卡片版本：`866b6acfa73b2e7b45da07fdac76965935188499ebe4dcb405fc45af12241fed`
