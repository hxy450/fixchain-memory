# 源端 takePersistableUriPermission 存下 URI 供以后读写时：选定后持久授权，重启后先激活再访问

ID：`lesson-ab44450f9c4d7e2bfeaa` · 版本：2

[本主题](index.md)

## 何时使用

迁移契约定稿与数据层实现阶段，决定系统选择器返回的 URI 在应用重启后如何继续读写时

## 适用情境

安卓源码对系统选择器返回的 URI 调 takePersistableUriPermission 并把 URI 存进偏好供以后读写（如自动备份覆盖上次手动导出的文件）；目标用 DocumentViewPicker 取得 URI。

## 原因

选择器返回的 URI 只带临时读写权限，应用退出后失效；源端的持久授权调用没有对应实现时，手动导出正常，重启后的自动写回失败、备份停在旧内容。

## 做法

1. 用户选定后 fileShare.persistPermission 持久化读写授权，应用重启后访问前先 fileShare.activatePermission，module.json5 声明 ohos.permission.FILE_ACCESS_PERSIST（这是受限开放权限：只做本地调试且只适配 API 12 及以上时可直接声明，HarmonyOS 6.1.0 模拟器调试签名下直接声明后可用；适配 API 12 之前的版本或上架应用市场，仍按受限权限的访问控制列表 ACL 方式申请，SDK 的 PermissionDefinitions.json 里该项 availableLevel 为 normal 不代表上架可直接声明）。
2. 不在注释或差异里写“选择器 URI 一直有效”；切片规格与迁移契约对持久授权说法不一时，查 @ohos.fileshare.d.ts 核清后在回报里写明采用哪一条。

## 可选检查

- 选好位置后强停应用、重启，触发自动写回，看所选文件的修改时间是否更新

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-d48a1ae91204f32131fc](../../../store/cases/case-d48a1ae91204f32131fc/5b4643effa1f1d23e2c658452cd8259218f844fdcf49ffb1f4f81ccdcd8ea575.json) · 结论：diagnosis, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`5b4643effa1f1d23e2c658452cd8259218f844fdcf49ffb1f4f81ccdcd8ea575`
