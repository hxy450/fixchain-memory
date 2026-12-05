# “不搬运设备旧数据”不覆盖应用自有的备份与原始库导入：源备份是普通 SQLite 时按源格式只读读取，不另造快照格式

ID：`lesson-b8d83026cb8503c93fcd` · 版本：2

[本主题](index.md)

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

## 来源（按需复核）

- [case-8976a180b0e9eb241269](../../../store/cases/case-8976a180b0e9eb241269/7e1c686bd8218f083b903e4e026d09c0a060100903cee924b4659efa93e049fb.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`7e1c686bd8218f083b903e4e026d09c0a060100903cee924b4659efa93e049fb`
