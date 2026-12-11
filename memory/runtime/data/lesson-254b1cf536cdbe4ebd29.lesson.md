# 源实体继承二进制模型基类时，从实际继承链分别还原构造默认值、存储类型和访问器

ID：`lesson-254b1cf536cdbe4ebd29` · 版本：1

[本主题](index.md)

## 何时使用

源实体 extends 外部依赖的基类，仓内只见 Parcel、setter 重载或样例 JSON。目标把装箱数值改为 string、构造 null 改为空串、把构造初值推给数据库，或未迁 equals、isChanged、toString 时适用。

## 适用情境

用于实体规格和实现，在数据库、Parcel、备份等各适配层之外建立统一领域模型。

## 例外与边界

- 源本来用文本字段或显式以空串代替 null 时按实际定义。源分别定义了数据库、备份和界面的空值与输出形态时保留各自转换。

## 原因

字段的真实值域与传输时的文本形式可以不同，继承的构造和对象方法也参与运行。照可见写法猜基类会让空值合并、字段默认丢失、对象比较及界面标题变样。

## 做法

1. 看到只有子类、构造 super() 或重载 setter 时，用生效依赖版本的源码、sources 包或class 反汇编取签名和实现。把字段实际类型、构造分支与初值、访问器、比较和文本输出逐项写在规格。依赖取不到时将缺项标未知并保留已明确的类型和显式参数。
2. 源用装箱 Double 或 Long 时，目标保留可空数值模型和所需的精度，Parcel 或 String setter 只在入口转换。源明确用 Double.parseDouble 并捕获 NumberFormatException 为 null 时复现其解析及异常分支，有文本输出的消费者单独按源 Double.toString 格式提供。保留真实默认值和赋值时点，构造器取当前毫秒时在每次构造求值。
3. 源构造路径传 null 时用 T | null 承载，空串用空串。属性或调用方读取有专用展示值时从原值派生。按源对象方法实现 equals/isChanged/toString，使调用者继续获得原来的比较字段、空值和文本结果。

## 可选检查

- 对每个构造入口、空串/null、合法/非法文本数值和比较方法跑固定输入，分别核领域对象和各适配层。

来源支持：1 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-5e7f81b1b1ef0753d249](../../../store/cases/case-5e7f81b1b1ef0753d249/203ae9a24100267c1011c082352849d2f6596b184a230d8213699ec0075fa03b.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`203ae9a24100267c1011c082352849d2f6596b184a230d8213699ec0075fa03b`
