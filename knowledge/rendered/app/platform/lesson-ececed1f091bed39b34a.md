# 读系统联系人的姓名与日期类型时以 fullName 兜底，labelId 按实测编号映射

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 AOSP android-16.0.0_r1 的 ContactsProvider 与 ContactsContract；平台资源 android-36。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕@ohos.contact 的 Name 只有 fullName 必填；familyName、givenName、middleName、namePrefix、nameSuffix 都可缺省。
- 〔适用情境〕contact.queryContacts(context: Context, holder?: Holder, attrs?: ContactAttributes): Promise<Array<Contact>>（API 10，从 @kit.ContactsKit 导入 contact）；holder 传空时查系统联系人应用的数据；只取部分属性时 attrs 写成 { attributes: [contact.Attribute.ATTR_NAME, contact.Attribute.ATTR_CONTACT_EVENT] }。
- 〔适用情境〕queryContacts 需要 ohos.permission.READ_CONTACTS：system_basic 级、user_grant、受限开放，normal 级应用要以 ACL 方式跨级别申请。
- 〔原因〕SDK（API 23）里 contact.Event 的常量是 CUSTOM_LABEL=0、EVENT_ANNIVERSARY=1、EVENT_OTHER=2、EVENT_BIRTHDAY=3、INVALID_LABEL_ID=-1，字段是 eventDate: string、labelId?: number、labelName?: string；声明和文档都没有写系统联系人应用按哪套编号存 labelId。
- 〔做法第 1 步〕安卓 StructuredName 行的 GIVEN_NAME 是 data2、FAMILY_NAME 是 data3、PREFIX 是 data4、MIDDLE_NAME 是 data5、SUFFIX 是 data6；写入方只给 DISPLAY_NAME、不给任何结构化字段时，ContactsProvider 用 NameSplitter 把全名拆进这些列，给了结构化字段则不拆。
- 〔做法第 1 步〕安卓 NameSplitter 拆西文名：按空格、点、逗号分词；首词是已知称谓（前缀）时单独摘出，总词数（含称谓）超过两个时才摘后缀；首词后带逗号时首词为姓，第二个词后带逗号且首词是姓氏前缀时前两词合为姓，否则末词为姓（它前面紧挨着 von、de 一类姓氏前缀时一并归姓）；只有一个词且没有称谓时归 GIVEN_NAME；姓之外还剩两个及以上词时末词归 MIDDLE_NAME、其余归 GIVEN_NAME（剩下不少于三个词且倒数第二个是 and、or、& 一类连词时不分中间名）。称谓、后缀、姓氏前缀、连词表取框架字符串资源（按设备语言选），values/ 里是空串、values-en-rUS 有内容。
- 〔做法第 1 步〕安卓 NameSplitter 对含汉字且不含假名、谚文的全名按系统语言选规则：日语按日文、韩语按韩文、其余语言按中文（汉字夹假名的按日文、夹谚文的按韩文）；中文规则下按空白分段：两段时首段为姓、末段为名，三段及以上时首段为姓、末段为名、中间各段拼进 MIDDLE_NAME；整串没有空白时按长度拆：2 字为姓 1 名 1，3 字为姓 1、MIDDLE_NAME 1、GIVEN_NAME 1（名的第一个字进中间名），4 字为姓 2、中间名 1、名 1，其他长度整串进 GIVEN_NAME。
- 〔做法第 1 步〕安卓 NameSplitter 的日文、韩文规则：有空格时首段为姓、其余为名；不带空格时日文整串进 GIVEN_NAME，韩文取首字（列表内的复姓取两字）为姓、其余为名。
- 〔做法第 1 步〕API 23 模拟器上，系统联系人应用录入的联系人读出来只有 name.fullName（namePrefix 重复全名），没有 givenName。
- 〔做法第 2 步〕系统联系人应用源码里日期类型存为：0=其他（重要日期）、1=公历生日、2=农历生日、3=纪念日（写入数据库的 custom_data 列；OpenHarmony 3.2 到 7.0 各 Release 分支相同）。
- 〔做法第 2 步〕API 26.0.1 起 contact.Event 和 Contact.events 废弃，改用 Contact.significantDates：SignificantDate { dateType: SignificantDateType; dateValue: string; dateName?: string }，DATE_TYPE_OTHER=0、DATE_TYPE_BIRTHDAY=1、DATE_TYPE_LUNAR_BIRTHDAY=2、DATE_TYPE_ANNIVERSARY=3（超出本机 SDK 的 API 23）。
- 〔做法第 2 步〕安卓 ContactsContract.CommonDataKinds.Event 的类型是 TYPE_CUSTOM=0、TYPE_ANNIVERSARY=1、TYPE_OTHER=2、TYPE_BIRTHDAY=3，没有农历生日类型。
