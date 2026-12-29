# 源控件自带 ScrollView、目标弹窗外壳已用 Scroll 包内容时，同一段内容只留一层竖向滚动

ID：`lesson-737e3c9fb210c57d4e8b` · 版本：1

[本主题](index.md)

## 何时使用

界面实现阶段，移植放进对话框、自身带 ScrollView 的自定义控件，或向默认滚动的公共弹窗放入自带滚动的内容，决定由哪一层滚动时

## 适用情境

源自定义 View 内部用 ScrollView 包住内容、只作为对话框 contentView 使用；目标公共弹窗默认用 Scroll 包内容。

## 原因

两层同向 Scroll 嵌套时内层接走手指拖动；内层内容没有超出时它滚不动、外层也不跟手，超出弹窗的部分滚不到。

## 做法

1. 外壳默认滚动时，内容控件只写 Flex、Column 等不滚动的容器，去掉照搬来的 Scroll。
2. 要保留内容自己的 Scroll 或 List 时，给外壳传关闭滚动的开关（如 scrollContent: false），并给内容确定高度上限。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-96803f31f230c4488b2e](../../../../store/cases/case-96803f31f230c4488b2e/8bbbf401ee74786bbee36f12955277f1ff4651ec176baa8b8f0b9fcbbf95726b.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`8bbbf401ee74786bbee36f12955277f1ff4651ec176baa8b8f0b9fcbbf95726b`
