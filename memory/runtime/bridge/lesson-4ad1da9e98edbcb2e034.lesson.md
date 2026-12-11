# 源窗口标志无需授权而目标 API 带 @permission 时，按目标等级落模块声明和授权

ID：`lesson-4ad1da9e98edbcb2e034` · 版本：1

[本主题](index.md)

## 何时使用

源用 FLAG_SECURE 一类无需申请的窗口标志，或者原 Manifest 仅声称无网络权限，目标已选带 @permission 的系统 API，却把 requestPermissions 写空、权限失败只记录日志或凭印象挂成 ACL 待裁决。

## 适用情境

用于写跨栈能力规格的目标权限段与静态验收，也用于已选 API、已批零权限与 SDK 声明冲突时纠正配置。

## 例外与边界

- 源不发网络请求只影响对应网络声明。实际 API 或已获准等效路径不要求该权限时沿用该路径。
- 目标最低 API 和证书条件不满足时，把受影响的设备范围和行为交同一决策者处置。

## 原因

目标在实际调用时按其权限检查授权，源 Manifest 无法提供目标权限集合。漏掉正常应用可声明的系统权限会让窗口仍然可截图或录屏。

## 做法

1. 从已经选中的目标系统调用逐个提取 SDK d.ts 的 @permission，按能力和实际模块归并名字。在规格中把权限及验收交到 module.requestPermissions 的写者；源无网络调用的判断写到网络项，作用域限定在该项。
2. 按目标 API 级别结合 PermissionDefinitions.json 的 grantMode、availableLevel 与该权限文档核准类型。normal 的 system_grant 在 module.json5 声明即由系统授予；user_grant 填 reason、usedScene，运行期按实际前台入口申请并处理拒绝；manual_settings 接系统设置路径。权限级别超出应用 APL 时只走文档允许的 ACL 与签名授权。
3. 窗口隐私在 @kit.ArkUI 取得实际目标 window，API 11 起在 module.requestPermissions 加 {name: 'ohos.permission.PRIVACY_WINDOW'}，按源开关 await window.setWindowPrivacyMode(true/false)，检查截屏和录屏的生效与恢复。API 9–10 的权限级别为 system_basic，按部署权限等级批准对应方案。
4. 实现发现空清单、201 或既有决策与声明冲突时，提交实际 API、权限名、授予类型、版本和受影响验收，交有权修改决定的写者，把规格、清单和开关结果一并修正到已核分支。

## 可选检查

- 核实际运行的模块是否生效声明，分别开启和关闭隐私开关，比对同一窗口的截屏与录屏结果。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-0524405ca4510433cf06](../../../store/cases/case-0524405ca4510433cf06/4c21295f6ebe22983213cfee13bc1536c6e4e3cb5ab54f8042ca60663a8a84f7.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`4c21295f6ebe22983213cfee13bc1536c6e4e3cb5ab54f8042ca60663a8a84f7`
