# 源 HashSet 或 HashMap 的遍历顺序进入输出或尝试链时，复刻实际集合排序

ID：`lesson-23f6a314ef33a8c6fbf1` · 版本：2

[本主题](index.md)

## 何时使用

源 HashSet/HashMap 的 iterator、keySet、toArray 或集合复制直接驱动输出次序、尝试或写入。目标用 JS Set/Map 或 indexOf 保留插入序。

## 适用情境

用于输出文件、用户可见列表或有效尝试顺序需要行为等价的集合。规格把来源版本、实例构造和观察结果写进相关验收。

## 例外与边界

- LinkedHashMap 或 LinkedHashSet 有独立顺序语义，按其直接约定迁移。

## 原因

HashSet 由 HashMap 支撑，Android 的迭代实现按桶和链访问。插入序去重只保住成员集合，跨桶、扩容及冲突时输出可能变。

## 做法

1. 从实际集合构造、插入/删除与消费者契约确定顺序需要。在源迭代后还有显式排序时保留比较器和并列处理。只有消费原遍历顺序的入口才复刻运行版本的集合迭代。
2. 源集合未遇树化的字符串或整数键路径，按 Java 键的 hashCode、HashMap 位混合 h ^ (h >>> 16)、表容量/装载因子、扩容后桶与链顺序走。String 从 0 起按 UTF-16 代码单元迭代 h = 31 * h + codeUnit 并截为有符号 32 位，Integer 的散列取本值。源码构造参数或变更操作改变顺序时一起模拟。
3. 可能树化的桶、非字符串/整数键或不同运行版本，使用对应源 HashMap 完整实现与可复现样本约束，勿套简化桶序。业务若从未消费顺序，保留成员、去重和取值即可。

## 可选检查

- 用同桶碰撞、跨桶、重复与触发扩容的列表比较最终输出顺序。实际调用存在删除或树化时也覆盖。

来源支持：2 张卡 · 已知 1 次迁移（部分未记录） · 已知 1 个应用（部分未记录）

## 来源（按需复核）

- [case-119e8f2945fd9ff1c0c4](../../../store/cases/case-119e8f2945fd9ff1c0c4/e3370da820298f5857bcffd72b523b9be34fe52e69704e2a9d96f25f495035d9.json) · 结论：diagnosis, recommendation:2
  卡片版本：`e3370da820298f5857bcffd72b523b9be34fe52e69704e2a9d96f25f495035d9`
- [case-e9189514e875ef00f96f](../../../store/cases/case-e9189514e875ef00f96f/70962a835201462f5cdf9dc9d03b341d51dc0e830922cf32d7761f935762ea1b.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`70962a835201462f5cdf9dc9d03b341d51dc0e830922cf32d7761f935762ea1b`
