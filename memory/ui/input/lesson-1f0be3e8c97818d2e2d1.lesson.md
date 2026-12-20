# 源 TextField/OutlinedTextField 的 label 用常显 Text，不放进 placeholder（有值即消失）

ID：`lesson-1f0be3e8c97818d2e2d1` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，把带 label 的 Compose TextField/OutlinedTextField 转成 ArkUI TextInput 时；修编译时处理目标 SDK 不存在的 TextInput label 接口（报 TextInputAttribute 没有 label）时

## 适用情境

源端输入框的 label 槽传字段名，value 绑定当前值，可能另传 placeholder；表单会回填已有值（编辑页）或由用户输入。ArkUI TextInput(TextInputOptions) 只有 placeholder、text、controller 三项，placeholder 只在没有输入时显示；写者可能先写出不存在的 .label() 引发编译错误。

## 例外与边界

- 源端只传 placeholder、没有 label 时，文案放 TextInput 的 placeholder 就是对的

## 原因

label 是字段名，有值或聚焦时缩到上沿仍然可见；placeholder 只在空值时出现。把 label 改放进 placeholder，或修编译时删掉 label、只留源端原有的 placeholder，空表单看着正常，一输入或回填已有值字段名就消失。accessibilityText 只给读屏，不能代替可见的字段名。

## 做法

1. 按源参数分三个角色落实：label → 常显 Text（位置随源组件变体：filled TextField 画在容器内，见 Compose M3 TextField 一条；OutlinedTextField 的缩小态在描边上沿）；value → TextInput 的 text；源端 placeholder → TextInput 的 placeholder。TextInput 的 placeholder 在输入为空时显示，文档没有按焦点区分；源端没传 label 时 Compose 也是输入为空就显示 placeholder、不论聚焦与否，两边一致。源端带 label 时 Compose 只在聚焦且输入为空时显示 placeholder（未聚焦的空字段只显示展开的 label；material3 1.4.0 起的 TextFieldState 重载把 labelPosition 设为始终缩小或 Above 时例外，输入为空就显示），要一致时用 onFocus、onBlur 记录焦点，未聚焦时 placeholder 传空字符串。源端没传 placeholder 时，不拿 label 文案补成 placeholder。
2. 修编译遇到 TextInput 没有 label 接口时，同样补独立 Text 承载 label，不把 label 挪进 placeholder，也不直接删掉。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-645bc28717131fb334d4](../../../store/cases/case-645bc28717131fb334d4/937054dec0dd1b657223cda9473e6fe8257925402f23015e2b72e70dca467fbd.json) · 结论：diagnosis, recommendation:1
  卡片版本：`937054dec0dd1b657223cda9473e6fe8257925402f23015e2b72e70dca467fbd`
- [case-e30ebf0211aeaca4fc7c](../../../store/cases/case-e30ebf0211aeaca4fc7c/93f70693da0878a892d75d01c8157941c15850120ef6d8e5be6e239f76c19af6.json) · 结论：diagnosis, recommendation:1
  卡片版本：`93f70693da0878a892d75d01c8157941c15850120ef6d8e5be6e239f76c19af6`
