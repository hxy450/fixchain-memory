# Java long 常量进入 SQL 或字符串时检查 JS 安全整数范围

ID：`lesson-5f669c379cfcdb14ad10` · 版本：2

[本主题](index.md)

## 何时使用

实现阶段，把 Long.MAX_VALUE 等 Java long 哨兵移植到 SQL 拼接、比较或字符串时

## 适用情境

源把 long 常量拼进 SQL；目标准备以 number 常量声明再拼接。

## 原因

超出 Number.MAX_SAFE_INTEGER 的 number 字符串化后数值改变（9223372036854775807 变为 9223372036854776000），SQLite 按 REAL 存储，回读与比较出错。

## 做法

1. 超出范围的常量用字符串字面量拼接（或 bigint），不声明成 number。只换进入 SQL、字符串的那一处：另加一个专供拼接的字符串常量，同一常量在代码里参与数值比较、运算的地方不跟着改成字符串。

## 可选检查

- 不确定拼接结果的存储类型时，用 SQLite typeof() 确认仍为 INTEGER

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-bdbb705b26462605b1c3](../../../store/cases/case-bdbb705b26462605b1c3/7544bdc261d99e654edcbd491b4cb7fe8aa136d024ee8acee3195588f3aeff3d.json) · 结论：recommendation:3
  卡片版本：`7544bdc261d99e654edcbd491b4cb7fe8aa136d024ee8acee3195588f3aeff3d`
