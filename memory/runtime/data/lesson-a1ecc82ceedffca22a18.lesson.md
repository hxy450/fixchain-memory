# 源 Java List.remove 按对象删除且列表有别名时，原地移除首个相等元素

ID：`lesson-a1ecc82ceedffca22a18` · 版本：1

[本主题](index.md)

## 何时使用

源对共享 Java List 调用 remove(Object)，目标用 filter 生成新数组或把全部相等值一起移除；也可能把整数对象误作索引。

## 适用情境

用于迁移调用者或多处组件持有同一列表的单项删除，保留对象相等性、取值约定及返回结果。

## 例外与边界

- 源确实创建新集合或使用 removeIf 批删时走对应原契约。

## 原因

List.remove(Object) 查找首项并改变原容器，别名持有者会观察同一列表的变化。删除全体相等项或替换容器会改变其他消费者拿到的内容。

## 做法

1. 先从调用签名区分对象与索引。按对象删除时，从头按源 equals 或原引用身份查找第一个匹配项，找到就 splice 一项并返回已移除，找不到则按原返回 false。按索引删除时原地移除该位置，按源返回被移除值及处理越界。

来源支持：1 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-e9189514e875ef00f96f](../../../store/cases/case-e9189514e875ef00f96f/70962a835201462f5cdf9dc9d03b341d51dc0e830922cf32d7761f935762ea1b.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`70962a835201462f5cdf9dc9d03b341d51dc0e830922cf32d7761f935762ea1b`
