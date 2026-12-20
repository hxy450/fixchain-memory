# 自写 XML 扫描器从偏移起用正则查找时：不带 g/y 标志的 exec 忽略 lastIndex，改在后缀上匹配再加回偏移，并校验游标前进

ID：`lesson-d1f67b68bdc7ecc0e9f6` · 版本：1

[本主题](index.md)

## 何时使用

解析器实现阶段，用 ArkTS 自写 XML、RSS/Atom 等格式的标签扫描，查找函数接收起始偏移、调用方按返回位置循环收集条目时

## 适用情境

目标没有源端解析库的等价物，自写扫描器用 RegExp 查开始与结束标签；查找函数带起始偏移参数，实现里把偏移赋给正则的 lastIndex 再调用 exec，正则只带 i 等标志；调用方的收集循环按命中位置推进游标。

## 原因

按 ECMAScript 规则，正则只有带 g 或 y 标志时 exec、test 才从 lastIndex 开始匹配并更新它；不带时 lastIndex 被忽略，每次都从字符串开头匹配。第二轮起查找返回同一位置，游标不前进，循环在主线程上不结束，页面卡死后应用被系统按无响应结束，用同一解析的后台同步也无法完成。

## 做法

1. 查找契约写成：从 from 开始搜索，命中返回全文绝对下标，未命中返回 -1。实现在 text.substring(from) 上匹配，命中返回 from + match.index；或给正则加 g 标志、每次 exec 前设 lastIndex = from（共用的 g 正则对象会保留上一次的 lastIndex；y 标志只认恰在 from 处的命中，不向后搜索）。
2. 收集循环里每个继续扫描的分支只在新游标严格大于旧游标时收集并推进，否则结束循环；自闭合标签从开标签末尾继续。

## 可选检查

- 对扫描结果有疑问时，用含多个条目的样例核对返回条目的数量、顺序与内容，覆盖非零起点和越过最后一个标签后的未命中

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-62bc0c15ed69575751f6](../../../store/cases/case-62bc0c15ed69575751f6/26e49a43a381e9168888baad5dedd80bc198de3204aa0822367f9b17ab02bfcb.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`26e49a43a381e9168888baad5dedd80bc198de3204aa0822367f9b17ab02bfcb`
