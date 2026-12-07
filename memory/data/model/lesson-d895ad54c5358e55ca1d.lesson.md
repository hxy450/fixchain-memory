# 源端 Room TypeConverter 以显式 dbValue 表存枚举时，目标编解码照抄该映射，不用枚举序号或 as 恒等转换

ID：`lesson-d895ad54c5358e55ca1d` · 版本：1

[本主题](index.md)

## 何时使用

数据层实现阶段，为枚举字段写数据库读写转换（TypeConverter 的等价函数）与 DAO 写入，或接入另一任务产出的模型枚举时

## 适用情境

源端枚举在库里存的是转换器里单独定义的旧编码（dbValue），与枚举声明顺序不同；目标模型枚举由另一个并行任务产出，其数值是否等于库值在写数据层时未经核实。

## 例外与边界

- 源端转换器直接存 ordinal 或 name 时按其实际存法；枚举的线上序列化形态另按 SDK 序列化器处理。

## 原因

用 as number 或枚举序号写库，与源端旧数据和其他读写点的码值错位：已完成的状态被读成别的状态，展示和业务判断随之出错；并行任务的“枚举数值等于库值”只是假设，接线时只改 import 不会暴露它。

## 做法

1. 目标转换函数写出与源端 TypeConverter 相同的显式映射（或调用模型层已有的 dbValue/fromDbValue），让模型枚举数值与库值解耦；不写 as number / as Enum 的恒等转换。
2. 接入并行任务的模型文件时，逐项核对回执里列出的契约假设（如“枚举数值 = dbValue”），不一致就改转换器；grep 同一列的全部读写点（DAO 插入、后台任务更新、实体解析、业务判断），统一按 dbValue 判等，不用 >= 一类阈值。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-cf9621d21d07f43ecbfc](../../../store/cases/case-cf9621d21d07f43ecbfc/87a7a5d662aa5dbe40c1551f4fb6f3d668b9c3a3cdf4e07e9f6224d50b35fc78.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`87a7a5d662aa5dbe40c1551f4fb6f3d668b9c3a3cdf4e07e9f6224d50b35fc78`
