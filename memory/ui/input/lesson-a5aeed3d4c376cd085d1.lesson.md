# 金额类输入可含小数时不用 InputType.Number：按源端解析函数选择允许小数点的输入方式

ID：`lesson-a5aeed3d4c376cd085d1` · 版本：4

[本主题](index.md)

## 何时使用

界面实现阶段，把源端输入弹窗的 EditText 转成 ArkUI TextInput 并确定输入类型时

## 适用情境

源端 EditText 未设数字 inputType（或为 numberDecimal），保存时用 toDoubleOrNull 一类解析允许小数；目标 TextInput 准备用 InputType.Number。源端只收非负整数（inputType 为 number 且不带 numberDecimal、numberSigned，按 toIntOrNull 一类解析）时，InputType.Number 本来就对，不在这条范围。

## 原因

InputType.Number 按纯数字输入处理，小数点无法输入；源端能输入 66.2、22.63 的金额在目标端被截成整数。来源中写者读到 toDoubleOrNull 与无数字限制的 EditText，只参照工程里其他数字输入写法就用了 Number；先加的输入规范化没有解决，最终改为普通文本输入加 onChange 规范化后用户反馈消失。

## 做法

1. 先从源端读输入约束（inputType、maxLength）与解析函数（toDoubleOrNull/toIntOrNull）确定允许字符；可含小数时用支持小数点的类型（如 InputType.NUMBER_DECIMAL，API 11 起提供，只允许数字和一个小数点、不支持负数，源端允许负数时改用 inputFilter）；源端 inputType 本就没限定数字时也可用普通文本加 onChange 规范化（单个小数点、限定小数位、去多余前导零），源端写了 numberDecimal 的框保留数字键盘类型，不退回 InputType.Normal；同时允许负数的仍用 InputType.NUMBER_DECIMAL、另设放行数字、小数点和负号的 inputFilter（设了 inputFilter 且内容非空时 type 自带的文本过滤失效，只许一个小数点、负号只许一个且只能在首位都要另行校验保证），并在框旁给切换正负号的入口（键盘带不带负号键声明和文档都没写）。

## 可选检查

- 需要确认时，在真机键入 66.2、22.63 一类值确认小数点可输入。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-0d37e50dbb1a2e0a9bee](../../../store/cases/case-0d37e50dbb1a2e0a9bee/b78601f2246c922ec863192d1614a57824ae4fc3d848f26c9cff76d55e0d0f54.json) · 结论：diagnosis, recommendation:1
  卡片版本：`b78601f2246c922ec863192d1614a57824ae4fc3d848f26c9cff76d55e0d0f54`
- [case-4d0b7b330e14aa2573f3](../../../store/cases/case-4d0b7b330e14aa2573f3/2af884b26e5195750c5eae205f86cada8f0aff6697341a8e2b611b697401e65b.json) · 结论：recommendation:1
  卡片版本：`2af884b26e5195750c5eae205f86cada8f0aff6697341a8e2b611b697401e65b`
