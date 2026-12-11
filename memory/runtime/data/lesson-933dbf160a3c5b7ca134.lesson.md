# 源 ZonedDateTime.parse 失败会保留旧值时，按带偏移 ISO 输入校验后再转时间戳

ID：`lesson-933dbf160a3c5b7ca134` · 版本：1

[本主题](index.md)

## 何时使用

源用默认 ZonedDateTime.parse 解析外部时间，失败回退旧时间、当前时间或 null，目标直接 Date.parse，或用只验形状的正则接受不存在的日期。

## 适用情境

用于默认 ISO_ZONED_DATE_TIME 迁到 ArkTS。保留非法输入仍走既有回退，带区域的输入仍得到同一时间点。

## 例外与边界

- 源有自定义 DateTimeFormatter、纯本地日期或 epoch 输入时按各自的格式。目标已有接受域和毫秒值等效的解析器时沿用。

## 原因

默认解析器以严格 ISO 日期和时间配必需偏移构造时刻。宽松 Date.parse 能把纯日期当可用时间，导致既有时间被错误覆盖。

## 做法

1. 看到默认 ZonedDateTime.parse 和直接 Date.parse 时，把整串解析收在默认 ISO_ZONED_DATE_TIME 合同内。验证实际年月日、时间、偏移和可选方括号区域标识。纯日期或没有偏移的输入进原失败分支，区域标识单独也不能代替偏移。
2. 通过校验后按偏移求 epoch 毫秒。源协议只允许常见的 ISO 年月日、时分秒和 Z 或 ±HH:MM 时，可在严格校验后转换成目标解析器的这一形式。源允许可选秒、小数、其它有效偏移形态或区域后缀时由等效解析器处理并保留时间点，按源毫秒精度取值。

## 可选检查

- 用纯日期、缺偏移、非法日历日期及带有效偏移的日期时间验证接受域，校验失败仍保留旧值或按源取当前时间。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-7eb907f6ed073fe3b558](../../../store/cases/case-7eb907f6ed073fe3b558/6cf1c95e0322499dbba90a974bba505f9f4fc45aabf6eacc8c9c824a359dc2d2.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4
  卡片版本：`6cf1c95e0322499dbba90a974bba505f9f4fc45aabf6eacc8c9c824a359dc2d2`
