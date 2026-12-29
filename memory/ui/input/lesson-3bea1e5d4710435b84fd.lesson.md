# MaterialButtonToggleGroup 单选切换时只按新选中项改条件，不补一次清空请求

ID：`lesson-3bea1e5d4710435b84fd` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，翻译单选按钮组的 addOnButtonCheckedListener 时

## 适用情境

源端单选模式的 MaterialButtonToggleGroup 监听里有“!isChecked 且 checkedButtonId == NO_ID 时清除条件”一类分支，写者推断从 A 切到 B 会先经过“无选中”。

## 原因

库先更新选中集合再依次派发回调，A 的取消回调里 checkedButtonId 已是 B；按“先清空再选中”翻译会多发一次全量请求，和随后的请求竞争。

## 做法

1. 从 A 切到 B 只按 B 改条件；清除分支只用于点掉当前项、没有任何选中项的情形（material 1.5.0、1.13.0、1.14.0 源码同样如此；A 的取消回调与 B 的选中回调谁先到随库版本和按钮顺序不同，不要依赖先后）。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-9851d814bc82402cb28f](../../../store/cases/case-9851d814bc82402cb28f/8216a28807d81ac2674456f2803163c6830ff6d74d807a56310355334104b50c.json) · 结论：diagnosis, recommendation:3
  卡片版本：`8216a28807d81ac2674456f2803163c6830ff6d74d807a56310355334104b50c`
