# 读系统联系人的姓名与日期类型时以 fullName 兜底，labelId 按实测编号映射

ID：`lesson-ececed1f091bed39b34a` · 版本：2

[本主题](index.md)

## 何时使用

实现阶段编写读取系统联系人的姓名与重要日期类型的映射时

## 适用情境

源端从 ContactsContract 的 StructuredName 行取名和姓、按 Event.TYPE 归类日期；目标用 @ohos.contact 的 queryContacts 读取系统联系人应用录入的联系人。

## 原因

系统联系人应用录入的联系人可能只有 fullName（namePrefix 还会重复全名），事件 labelId 的存值与 SDK 常量、Android Event.TYPE 的编号不对应；按 givenName 与常量映射会丢联系人、分错类型。

## 做法

1. 姓名以必填的 name.fullName 兜底：结构化字段有值按源端规则拼装，只有 fullName 时按安卓端对同一姓名实际写入的 GIVEN_NAME/FAMILY_NAME 拆出名和姓（末词为姓、“姓, 名”逗号形式、中日韩姓在前）；不以 givenName 缺失作为丢弃联系人的条件。
2. 日期类型按实测编号映射 labelId：API 23 模拟器的系统联系人应用存 0=重要日期、1=生日、2=农历生日、3=纪念日；这组编号与系统联系人应用源码（OpenHarmony 3.2 到 7.0 各 Release 分支）的日期类型定义一致，也与 API 26.0.1 起的 SignificantDateType 取值一致，按它写映射，不按 contact.Event 常量。

## 可选检查

- 不能上设备时把姓名与各日期类型的映射登记为设备待验项，不在注释里写成与 SDK 常量一一对应。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-5d22e28667b9a6e6c734](../../../store/cases/case-5d22e28667b9a6e6c734/e99aea8ad2115fecb04f0c3275dc3017ab7abf4fb1f554f4ba94e980c3234703.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`e99aea8ad2115fecb04f0c3275dc3017ab7abf4fb1f554f4ba94e980c3234703`
