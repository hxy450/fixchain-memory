# app/contacts

系统联系人的读取（Contact Kit）：查询条件构造、姓名字段缺失与拆分、事件日期类型编号

[上一级](../index.md)

## 本级经验

- [用 contact.queryContacts 读系统联系人时：查询条件写类型化对象字面量，不 new ContactAttributes](lesson-71d0bf152c931a386146.lesson.md)
  - 时机：数据层实现阶段，为系统联系人查询构造参数对象、决定请求哪些属性时（尤其禁止编译、上机的批次）
  - 情境：源端从系统联系人读姓名、头像和事件日期；目标用 contact.queryContacts 加 contact.ContactAttributes；@ohos.contact.d.ts 把 ContactAttributes 声明为 class。
  - 例外：拉起系统联系人编辑器的 contact.Contact 入参按 addContactViaUI 的做法处理，构造行为不从本条推广
- [读系统联系人姓名时可能只有 fullName：缺 givenName、familyName 就从 fullName 取，不丢记录](lesson-bf7977d0069d78c5ee58.lesson.md)
  - 时机：规格提取与实现阶段，把源端按名、姓列读取和匹配系统联系人的逻辑映射到 Contact Kit 时
  - 情境：源端读 ContactsContract StructuredName 的 GIVEN_NAME、FAMILY_NAME（以 getColumnIndex 小于 0 作保护，值空时回退占位文字）并按名和姓匹配；目标 contact.queryContacts 的 Name 中 fullName 必填、givenName 与 familyName 可选。
- [读系统联系人日期类型时：系统应用写入的 labelId 与 contact.Event 常量不对应，按实际值映射](lesson-4df4665357b70c76e08e.lesson.md)
  - 时机：规格提取与数据层实现阶段，把源端按 TYPE 数值分支读取系统联系人日期（生日、纪念日）的逻辑映射到 Contact Kit 时
  - 情境：源端读 ContactsContract 事件行按 TYPE 数值分类；目标读 contact.queryContacts 返回的 events\[\].labelId，SDK 声明 CUSTOM_LABEL=0、EVENT_ANNIVERSARY=1、EVENT_OTHER=2、EVENT_BIRTHDAY=3，数值与安卓相同。
  - 例外：要读的数据确定由本应用代码按 contact.Event 常量写入时，按写入所用的常量读
