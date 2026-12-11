# 迁移 SQLiteOpenHelper 的延迟开库或版本回调时，分开构造、打开、版本分派和失败重试

ID：`lesson-dca96191a5db85b8fae6` · 版本：2

[本主题](index.md)

## 何时使用

源启动只 new SQLiteOpenHelper，随后首次访问才调 getReadableDatabase/getWritableDatabase，另有备份从现有文件读取。目标在 helper、首启服务或备份初始化时调用 getRdbStore，提前造出空库。 源 helper 还通过构造参数指定数据库版本时，目标打开后总调建表、接受过高版本或永久缓存失败 Promise，也适用。

## 适用情境

用于 ArkData RDB 的初始化、实际 DAO 首次访问与既有库备份。把文件是否存在、库是否通过初始化和版本是否受支持分开处理。

## 例外与边界

- 源确实在启动通过 DAO 或显式打开建立库时保留该入口。源库名为 null 时按内存库契约处理。已有库存在、可导出的判断与源等效时沿用。

## 原因

SQLiteOpenHelper 在实际打开后才比较版本，完成相应初始化才缓存连接。过早创建会让缺库导出误报成功，无条件建表会绕过升级或降级保护，缓存拒绝会让一次开库失败持续阻断读写。

## 做法

1. 从源构造和实际 getReadableDatabase/getWritableDatabase 的调用分开只构造、允许建库的访问与仅访问现有库。源无实际启动打开路径时，构造和首启只保存配置。已有打开逻辑把所有旧版本都送去建表或将拒绝永久缓存时，改走以下分支。
2. 在允许建库的实际入口调用 relationalStore.getRdbStore。目标 API 10 起读取 RdbStore.version 一次：0 走新建，已有较低正版本走受支持的升级路径，同版本复用，较高版本走源明确允许的降级路径或默认报错。显式批准不迁历史升级脚本时，可升级范围以裁决为准，其它旧库返回不支持。
3. 有 onConfigure 或 onOpen 的可见作用时，分别接在可写版本处理前和成功打开后。普通库在 API 14 起把需原子提交的建表或升级与 PRAGMA user_version = 目标版本放在同一 Transaction，提交成功才公布已就绪连接。使用 store.version 的路径只在本次变更成功后赋值，也要为中断后的重入保留可恢复边界。
4. 并发调用共用本次初始化 Promise。打开、建表或升级失败时传播原错误，释放本次未就绪连接并清除该次缓存，让下一次访问重新尝试。
5. 源备份缺文件就失败时，读目标实际库路径，区分缺文件、确有空库和打开错误。API 18 起对可用 rootDir/customDir 表达的已有库用只读路径打开，路径缺失按原分支失败；其余走实际的现存文件读入路径并传播打开失败。恢复端按照源是否允许创建决定何时打开和写入。

## 可选检查

- 分别走从未打开数据库、已创建空库、有数据、文件存在但无法打开四条路径。
- 用同一 helper 跑新库、低版本、同版本、高版本及一次开库失败后的再次访问。核升级失败时没有标成目标版本。

来源支持：2 张卡 · 已知 1 次迁移（部分未记录） · 已知 1 个应用（部分未记录）

## 来源（按需复核）

- [case-ad0ab84cef0e7cbc3696](../../../store/cases/case-ad0ab84cef0e7cbc3696/b67e5270653520686cfc682fd7a954c250b884a3978419e2129673ba05bb9202.json) · 结论：diagnosis, recommendation:2
  卡片版本：`b67e5270653520686cfc682fd7a954c250b884a3978419e2129673ba05bb9202`
- [case-bbb6bcf0a09493406de9](../../../store/cases/case-bbb6bcf0a09493406de9/21a32e8e2f659dec5dc8a1982ba4cec150ff0dddab1577f972cec3d0a8b6d17a.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`21a32e8e2f659dec5dc8a1982ba4cec150ff0dddab1577f972cec3d0a8b6d17a`
