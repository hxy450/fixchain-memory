# 为 user_grant 权限补 reason 时写授权前的用途说明，不拿拒绝提示类现成串

ID：`lesson-e78c55c8bbc2e4227df0` · 版本：1

[本主题](index.md)

## 何时使用

实现或编译修复阶段，在 module.json5 为 user_grant 权限补 reason、决定它引用哪条字符串资源时

## 适用情境

源端 Android 清单只声明权限、没有申请理由文字；目标 user_grant 权限必须写 reason 与 usedScene；目标 string.json 里有键名带 permission 或权限名的现成源端字符串。

## 原因

reason 在首次授权弹窗里、用户作出选择之前就展示（设置的权限详情里也展示）；源端拒绝之后才出现的提示语键名同样带权限名，按键名选用会让从未拒绝过的用户看到“权限被拒绝”。

## 做法

1. reason 按授权之前展示的文字来写：引用一条说明拿这项权限做什么的专属字符串（句式如“用于某事”），应用支持的各语言目录一并补值；只在拒绝之后显示的提示语不能充当 reason。
2. 想复用现成字符串时，先读到它的值和源端展示它的代码分支：键名形如 missing_xxx、xxx_denied、xxx_failed，或值讲的是失败、拒绝、去设置开启的，属于事后提示；只列出键名不算读过。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-a0f41ad0dd3e9d7f8a3b](../../../store/cases/case-a0f41ad0dd3e9d7f8a3b/73a2f2ca88e4e3ea0a467cf25f4bdc006fb3fd59ae15ab0d6e0aa40958f2f543.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`73a2f2ca88e4e3ea0a467cf25f4bdc006fb3fd59ae15ab0d6e0aa40958f2f543`
