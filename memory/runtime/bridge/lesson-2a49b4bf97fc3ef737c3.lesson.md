# 联系人入口要预填或打开空白表单时，分别构造 addContactViaUI 的数据

ID：`lesson-2a49b4bf97fc3ef737c3` · 版本：1

[本主题](index.md)

## 何时使用

源通过 Android 联系人 Intent 和 extras 打开系统确认页，目标用 addContactViaUI，已写成 new Contact() 加全量数组、始终传空对象，或把没有报错当成已打开。

## 适用情境

用于应用上下文中调用 Contacts Kit 打开新建联系人界面，源可能带可预填名片字段，也可能按原交互打开空白表单。

## 例外与边界

- API 15 以下或设备没有 Contacts 能力时，按已批准的目标通道处理。已有带字段和空白两支均能完成源界面行为时沿用。
- 只有源允许空白创建时才保留空请求。已有联系人更新的入口按其独立契约。

## 原因

系统编辑器依请求的数据形状打开界面。API 23 模拟器中，两种请求用错形状时可没有界面、没有返回也没有异常，用户无法确认添加。

## 做法

1. 源交付姓名、电话、邮箱等 extras 时，把所有能预填的值收成当前请求。在调用前按字段是否有值分支。new 实例加全量数组的有字段请求，以及直接用 {} 的空白请求，分别按下两步处理。
2. 有字段时用 contact.Contact 类型的对象字面量，只写有值的字段。姓名用 { fullName }，电话和邮箱用非空数组里的对象字面量，分别填 phoneNumber 和 email 并按源数据填类型。网址与事件同样只传实际有值的 websites、events；没有源标签就省去 labelId、labelName。
3. 源要求空白表单、且在 API 23 系统联系人环境中没有字段可预填时，用 new contact.Contact() 并给 phoneNumbers、emails、websites、events 写空数组。其它系统联系人实现沿用已经验证能打开空白表单的形状。
4. API 15 起从当前应用 Context 调用 contact.addContactViaUI(context, value)，由用户在系统新建页确认。按 Promise 的联系人 ID、取消或真实失败分别收尾。静态验收记录待确认的是系统编辑器实际显示和预填，缺返回也缺界面时保持待确认。

## 可选检查

- 核当前产物的有字段与空白请求是否走两个构造分支，核有字段请求的非空列表和类型映射。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-e7c6bd8182d61497aa85](../../../store/cases/case-e7c6bd8182d61497aa85/a3d78a6c93be684d19ff5d89bb59454d1ebefddced63f1f1ebb738fa45b421cb.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`a3d78a6c93be684d19ff5d89bb59454d1ebefddced63f1f1ebb738fa45b421cb`
