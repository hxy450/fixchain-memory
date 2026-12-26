# module.json5 给 user_grant 权限填 reason 时：读出串内容选说明用途的串，不按键名借拒绝后的提示串

ID：`lesson-719c62637b4febd6a03e` · 版本：1

[本主题](index.md)

## 何时使用

实现或编译修复阶段，为 module.json5 里 user_grant 权限的 reason 选字符串资源时

## 适用情境

源端 Android 清单只用 uses-permission 声明危险权限、没有申请理由字段，字符串资源里有按权限命名的串（如 missing_permission_* 一类）；目标构建要求 user_grant 权限必填 reason 和 usedScene，常在报错后补填。

## 原因

reason 的文字原样显示在系统授权弹窗里，用户作出选择之前就会读到；按键名挑中拒绝分支的提示串时，首次申请的弹窗就写着“权限已被拒绝”。

## 做法

1. 引用前打开资源文件读出候选串在各语言下的实际内容；源端只在拒绝分支（被拒后的 snackbar、Toast、对话框）引用的串是事后提示，不能当 reason。
2. 选说明“为什么要这项权限”的功能用途串；源端没有这类串时为各语言新增用途说明串，登记为目标平台要求的差异，不为“不自造文字”借含义不符的串。
3. 对 requestPermissions 里每一项带 reason 的权限同样处理。

## 可选检查

- 清除授权状态后看一次授权弹窗，理由文字在尚未授权时读得通

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-239a27c75671f6880a2e](../../../store/cases/case-239a27c75671f6880a2e/20554929bd4065f9d250fda507e604534a5e7d39934fa48f6bd331af30af2201.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`20554929bd4065f9d250fda507e604534a5e7d39934fa48f6bd331af30af2201`
