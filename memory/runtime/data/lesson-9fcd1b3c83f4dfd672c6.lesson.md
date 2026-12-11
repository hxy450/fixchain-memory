# 源 Cursor.getString 读取 SQLite 数值列时，分实际列类型复刻文本后再走领域解析

ID：`lesson-9fcd1b3c83f4dfd672c6` · 版本：1

[本主题](index.md)

## 何时使用

Android 从窗口化 SQLite Cursor 的 getString 读可能存为 REAL、INTEGER、TEXT 或 NULL 的列，再把该文本交给解析器或用于比较。目标照抄 ResultSet.getString，或把只为读入解析的文本反向作为数值列写入时适用。

## 适用情境

用于保持依赖 SQLite 实际单元存储类型的读回、显示和计算合同，包括同列混存历史空串和数值的情况。

## 例外与边界

- 源直接 getDouble/getLong 取值时保留数值读取及空值行为。查询用 CAST(... AS TEXT) 时以实际 SQL 文本输出为准。已有兼容层对不同单元类型输出等效时沿用。

## 原因

Android CursorWindow 对 INTEGER 和 REAL 有各自的文本格式，REAL 的 %g 会舍入。另一侧直接取 String 或直接取完整浮点会改变解析后的值，反向绑定空串还会改变列的存储类型。

## 做法

1. 按实际 SELECT 和 Android 最终 getter 记录哪些列的文本会再解析或被直接消费。用实际单元类型分支，Stage API 18 起用 ResultSet.getColumnTypeSync 同步读，异步链可用 getColumnType 并等结果。按边界明确 NULL、TEXT、INTEGER、REAL 和源 BLOB 错误。
2. 源窗口化 Cursor.getString 读 NULL 返回 null，TEXT 原样。INTEGER 写完整十进制文本，值可能超过 JS 安全整数时用支持精确整数的读取方式或在同一查询用 CAST(该 INTEGER 值 AS TEXT) 取十进制文本。REAL 用 getDouble 后复现 C 默认精度 %g 的 6 位有效数字、科学记数切换和尾零删除，再按实际源 setter 解析。BLOB 走源 SQLiteException 对应的错误出口。低于 API 18 且需要区分混合存储类型时可随同一 SELECT 取 SQLite typeof(同一表达式) 并按该结果读取。
3. 源通过数值 getter 绑定数据库时以相同数值类型绑定。源可空数值解析失败为 null 时落 SQL NULL，已有历史 TEXT 走原解析器。保留源对空串、非数字、精度和解析失败的不同结果。

## 可选检查

- 夹具混入 NULL、空串、整数、大整数、超过六有效位的 REAL 及切换科学记数的值，分别核读回文本、解析结果和重新绑定的单元类型。

来源支持：1 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-5e7f81b1b1ef0753d249](../../../store/cases/case-5e7f81b1b1ef0753d249/203ae9a24100267c1011c082352849d2f6596b184a230d8213699ec0075fa03b.json) · 结论：diagnosis, recommendation:5
  卡片版本：`203ae9a24100267c1011c082352849d2f6596b184a230d8213699ec0075fa03b`
