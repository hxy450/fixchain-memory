# 裸 EditText 只做密码掩码时，保留输入类型并关闭 ArkUI 默认显隐图标

ID：`lesson-fbad2829cbf37290969c` · 版本：2

[本主题](index.md)

## 何时使用

源使用裸 EditText 的 android:password、textPassword 或 numberPassword，本字段没有生效的 TextInputLayout 切换或自绘按钮。目标用 Password、NUMBER_PASSWORD 或 NEW_PASSWORD 模式但尾部多了显隐图标。

## 适用情境

用于迁移只有掩码的单行文字、数字密码或带掩码的数字验证码。核对实际包裹控件和生效的尾部动作。

## 例外与边界

- 源确有可见性切换入口时，按源位置、图标、切换和掩码状态保留该入口。已有等效掩码和尾部外观的目标沿用。

## 原因

Android 掩码来自文本变换。ArkUI 密码输入模式还可以显示并绑定尾部显隐切换。只迁输入类型会在字段右侧增加用户原本没有的动作。

## 做法

1. 看到源只有掩码而目标已用密码输入模式时，自 API 9 在该 TextInput 上设 showPasswordIcon(false)。目标原本已经选择了匹配源字符和掩码的类型时沿用该类型。
2. 迁移源仅允许数字的掩码字段时，Stage API 11 起用 InputType.NUMBER_PASSWORD 并关图标。API 9–10 可用 Password 加 inputFilter 保留掩码并明确限制为数字；低于 API 9 无法用 showPasswordIcon 时，用能分别保证掩码与尾部外观的已有输入实现。
3. 同批有多个密码框时，写脚本列出本次迁移的密码模式字段，只处理源无生效切换动作且目标尚未关闭尾部图标的字段。

## 可选检查

- 关注实际渲染的尾端与掩码状态，源限定数字时另核字母输入、粘贴和数字输入。

来源支持：2 张卡 · 已知 1 次迁移（部分未记录） · 已知 1 个应用（部分未记录）

## 来源（按需复核）

- [case-403ea87fd461ab4a0ad8](../../../store/cases/case-403ea87fd461ab4a0ad8/396b6254f2aabefa36741250da14adee7db9fc436d214e603f984286e8c606b2.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4
  卡片版本：`396b6254f2aabefa36741250da14adee7db9fc436d214e603f984286e8c606b2`
- [case-9174c62c22f8d979372e](../../../store/cases/case-9174c62c22f8d979372e/eec4229b6f305745c835a372c2d8c2fb44e5a7937fa2f43696c8ce7707fe1efa.json) · 结论：diagnosis, recommendation:1
  卡片版本：`eec4229b6f305745c835a372c2d8c2fb44e5a7937fa2f43696c8ce7707fe1efa`
