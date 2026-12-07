# 绕开已移植的 DAO/Manager 方法自写数据操作时，按源方法体追到 DAO，补齐多表回退、附带列、先删后插与联动清理

ID：`lesson-f475e1fbb8f0b6658b4b` · 版本：1

[本主题](index.md)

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

## 来源（按需复核）

- [case-2914c47e585d1108a260](../../../store/cases/case-2914c47e585d1108a260/bacd11d1b09ced6156b2022b3e697a326cf59c845cfd3375fa8264e1d4d3ace9.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`bacd11d1b09ced6156b2022b3e697a326cf59c845cfd3375fa8264e1d4d3ace9`
- [case-4eb66ba03b5f88ae5f60](../../../store/cases/case-4eb66ba03b5f88ae5f60/b4c47ba44ba02a7e89a35d4898a116d93640a463f35e31a13db76e429cb1f6b5.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`b4c47ba44ba02a7e89a35d4898a116d93640a463f35e31a13db76e429cb1f6b5`
- [case-83b5992e3926e448cc59](../../../store/cases/case-83b5992e3926e448cc59/2b3ede0f8d0eb9b0c01cc71bd5dfe6ae13f91505e21c93d8f9a62ee635ede6b9.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`2b3ede0f8d0eb9b0c01cc71bd5dfe6ae13f91505e21c93d8f9a62ee635ede6b9`
- [case-cd5fcea8739b12795ac3](../../../store/cases/case-cd5fcea8739b12795ac3/640a8eabd09cf8606a4411065952ea6f238acc000bf6a6546292c68a4425368b.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`640a8eabd09cf8606a4411065952ea6f238acc000bf6a6546292c68a4425368b`
