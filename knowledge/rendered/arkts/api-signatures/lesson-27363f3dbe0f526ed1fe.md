# Kit 入参类型在 d.ts 里是无构造函数的 class 时写类型化对象字面量，不 new

## 何时使用

功能实现阶段，给 HarmonyOS Kit 的查询或操作接口构造 d.ts 声明为 class 的参数对象时

## 适用情境

要传给系统 Kit 接口的参数类型只含数据字段，d.ts 在命名空间里写作 class、没有声明 constructor（如 contact.ContactAttributes）；生成阶段只能编译、不能上设备运行。

## 例外与边界

- 声明里有 constructor，或接口参考示例用 new 构造的类型，按声明与示例写

## 原因

这种 class 声明不保证运行时导出构造函数，new 能过编译，运行到这行才抛错。

## 做法

1. 写成以该类型标注的对象字面量（例：const attrs: contact.ContactAttributes = { attributes: [...] }），不要 new 后逐字段赋值。
2. 构造方式以接口参考里该类型或该方法的示例写法为准（示例用对象字面量就照字面量写）；d.ts 只用来确定字段名、类型和重载。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕contact.ContactAttributes 在 SDK 的 d.ts 里写作 class ContactAttributes { attributes: Attribute[]; }：只有这一个字段，没有声明 constructor，也没有静态成员；contact 命名空间里的类都没有声明 constructor
- 〔原因〕对 contact.ContactAttributes 写 new contact.ContactAttributes() 再给 attributes 赋值，编译通过，设备上执行到构造这一步抛错，错误信息是 Constructor is false
- 〔做法第 1 步〕接口参考对 ContactAttributes 只给“通过JSON格式创建数据”这一种示例：let contactAttributes: contact.ContactAttributes = { attributes: [contact.Attribute.ATTR_EMAIL, contact.Attribute.ATTR_NAME, contact.Attribute.ATTR_PHONE] }
- 〔做法第 1 步〕ArkTS 里对象字面量要能确定类型（变量、形参等处标注或可由上下文推断），否则编译错误 10605038（arkts-no-untyped-obj-literals）；迁移指南列出不支持用字面量初始化的情形：any、Object、object 类型，带方法的类或接口，自定义了带参构造函数的类，带 readonly 字段的类（SDK 声明的 contact.Holder 含 readonly 字段，接口参考仍给字面量示例）
- 〔例外与边界〕接口参考对 contact.Email、Event、ImAddress、PhoneNumber、PostalAddress、Relation、SipAddress 同时给了字面量和 new（如 new contact.Email() 后赋 email.email）两种示例，它们的 d.ts 声明同样没有 constructor；对 Contact、ContactAttributes、Name、NickName、Note、Organization、Group、Website、Holder 只给字面量示例
- 〔适用情境〕contact.queryContacts 的 Promise 形式是 queryContacts(context: Context, holder?: Holder, attrs?: ContactAttributes): Promise<Array<Contact>>（API 10 起，不带 context 的重载自 API 10 废弃），attrs 是第三个参数、不传时查询全部联系人属性，需要 ohos.permission.READ_CONTACTS；(context, attrs) 两个实参再加回调的是 callback 形式
