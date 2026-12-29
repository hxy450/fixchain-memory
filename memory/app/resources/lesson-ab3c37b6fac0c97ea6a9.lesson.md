# 源端用 <plurals>/getQuantityString 时迁到目标复数资源，不改写成代码表

ID：`lesson-ab3c37b6fac0c97ea6a9` · 版本：1

[本主题](index.md)

## 何时使用

规划与实现阶段，决定安卓 plurals/getQuantityString 在鸿蒙端放在哪里、怎么取词形时

## 适用情境

源端靠安卓资源框架按 values-<语言>-r<地区> 解析复数文案、没有自己挑语言包的代码；目标端打算以“鸿蒙没有复数资源”为前提用代码表承接。

## 原因

鸿蒙资源框架支持复数资源并自行完成语言匹配与单复数类别选择；改成代码表后这两件事都要自己实现，任一处写错就退回默认语言或用错词形。

## 做法

1. 写成 element/plural.json 加 resourceManager.getIntPluralStringValueSync($r('app.plural.x').id, n, ...args)（API 18 起；n 只选单复数类别，args 填占位符，类别数与显示数不同的调用也能表达），语言匹配与类别交给资源框架。
2. 同一套取词逻辑只保留一份：另一处调用只是“选类别的数”和“填占位的数”不同时，给公共函数加参数，不另抄一段。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-2849f8f49ad0ce530326](../../../store/cases/case-2849f8f49ad0ce530326/3015519e61ca61e4ce66b294f0e86f4b26f16b194507d043c1a5537cdfe07bf9.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`3015519e61ca61e4ce66b294f0e86f4b26f16b194507d043c1a5537cdfe07bf9`
