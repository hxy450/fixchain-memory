# 源端用 is 标记接口决定是否生成某节内容时，目标换成判定函数或实现类判断，不因无法 instanceof 省掉

ID：`lesson-dde5f943029f07effe79` · 版本：1

[本主题](index.md)

## 何时使用

界面与业务实现阶段，把按传感器或对象类型拼装内容的源函数翻译到 ArkTS 时

## 适用情境

源函数首部或分支用 if (x is 某标记接口) return（Kotlin 空 interface）决定是否生成某一节；目标语言不能对接口做 instanceof，按 class 名检索也找不到承接物。

## 原因

找不到同名类时这类判断容易被静默省掉；不影响编译，只在该类型的对象上多出源端不显示的内容。

## 做法

1. 按接口名本身全工程检索（不只搜 class 名），找到目标里的判定函数就复用；没有就按源端实现该接口的类清单写一个判定函数。
2. 早返回只决定某一节时，调用方在该节之后仍执行的拼接（如空行）照源端保留。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-d9e6a4b0c5f9317a5114](../../../store/cases/case-d9e6a4b0c5f9317a5114/dcaa71a6dde74e8505dee4faf883f3d255c6f924321bd83f2835525d183cfa9c.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`dcaa71a6dde74e8505dee4faf883f3d255c6f924321bd83f2835525d183cfa9c`
