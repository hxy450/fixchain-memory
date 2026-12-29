# 为 user_grant 权限补 reason 时写授权前的用途说明，不拿拒绝提示类现成串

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔何时使用〕module.json5 的 requestPermissions 里，申请 user_grant（或 manual_settings）权限时 reason 和 usedScene 必填：reason 写成 $string:资源名并要做多语言适配；usedScene 含 abilities（UIAbility 或 ExtensionAbility 名数组）和 when（配置时只能填 inuse 或 always，不能为空串）。
- 〔适用情境〕user_grant 权限缺 reason 或 usedScene 时，工程构建报错，提示 reason 与 usedScene 是 user_grant 权限的必填项。
- 〔原因〕权限使用理由有两个展示途径：授权弹窗和系统设置（设置 > 隐私 > 权限管理里该应用该权限的详情）。
- 〔原因〕用户拒绝授权后，再调 requestPermissionsFromUser 不会再拉起弹框，用户须到系统设置里授权，或由应用调用 requestPermissionOnSetting（API 12）拉起权限设置弹框。
- 〔做法第 1 步〕reason 的文案规范：简洁、不加多余分隔符，建议句式是“用于某事”（示例“用于扫码拍照”），建议少于 72 个字符（36 个汉字，约两行），不超过 256 个字符。
- 〔做法第 1 步〕弹窗按权限组向用户申请：电话、信息、日历、通讯录、通话记录这五组会展示组内具体子权限的内容与用途（建议句式“包括子权限A和子权限B，用于某事”）；其他权限组只用组内当前被申请、排序第一的子权限的 reason。
- 〔做法第 1 步〕resources 下的字符串按限定词目录匹配设备当前语言和地区，没有匹配的目录或目录里没有该键时取 base 目录里的值。
