# module.json5 给 user_grant 权限填 reason 时：读出串内容选说明用途的串，不按键名借拒绝后的提示串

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 平台资源 android-36。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕Android 清单的 <uses-permission> 可用属性是 name、minSdkVersion、maxSdkVersion、requiredFeature、requiredNotFeature、usesPermissionFlags，没有填申请理由的属性
- 〔适用情境〕module.json5 requestPermissions 里申请 user_grant（及 manual_settings）权限时 reason 和 usedScene 必填；usedScene.when 取 inuse 或 always；system_grant 权限两项选填
- 〔适用情境〕缺 reason 或 usedScene 时构建报错，报错文字为「reason and usedScene attributes are mandatory for user_grant permissions」
- 〔做法第 1 步〕reason 写成 $string: 资源引用，需做多语种适配；文案建议用「用于某事」句式、少于 72 个字符，不超过 256 个字符
- 〔原因〕权限使用理由在授权弹窗和系统设置的权限详情两处展示
- 〔原因〕user_grant 权限按权限组向用户申请：电话、信息、日历、通讯录、通话记录这五组展示具体子权限的内容与用途；其他权限组用本次申请的权限里按组内固定顺序排第一的那个子权限的 reason 作整组理由
- 〔原因〕HarmonyOS 6.1.0 模拟器上的联系人授权框，在系统标题下方显示应用配置的 reason 串文字
- 〔做法第 3 步〕ohos.permission.READ_CALENDAR、WRITE_CALENDAR 是 normal 级 user_grant 权限；ohos.permission.READ_CONTACTS、WRITE_CONTACTS 是 system_basic 级 user_grant 的受限开放权限，normal 等级应用要经 ACL 跨级申请
