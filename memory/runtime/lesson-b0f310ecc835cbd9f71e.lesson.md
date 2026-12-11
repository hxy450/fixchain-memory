# 源清单显式关闭系统备份时，把限制写到生效的 Stage 备份扩展配置

ID：`lesson-b0f310ecc835cbd9f71e` · 版本：1

[本主题](index.md)

## 何时使用

源实际构建变体的 AndroidManifest application 写 allowBackup=false。目标留着 BackupExtension 模板，引用的备份配置仍启用。

## 适用情境

用于系统备份和恢复，不涉及用户点选导入、导出等业务入口。

## 例外与边界

- Android 12 起个别厂商设备的点对点搬家可有独立行为。它作为单独渠道处理，不把 Android 禁止云备份推成对每种传输的结论。

## 原因

备份由扩展元数据判断，模块构建成功不会纠正保留的模板 true，会让设备出现原本应禁用的系统备份恢复。

## 做法

1. 在规格按源有效变体记录系统备份的开关与数据范围，把对应目标扩展和引用资源列进实现。发现 allowBackup=false 时，把 Stage 中实际备份配置 allowToBackupRestore 明确设 false，避免资源文件正确但元数据引用仍指模板。
2. 源允许备份时，只有规格已确认实现该系统能力才设 true，并按批准内容核实际 includes/excludes 路径。业务自行导出的按钮和权限仍按它自己的源合同。

## 可选检查

- 核最终 module.json5 扩展 metadata 的 resource 指向，以及它引用的 profile 中开关及范围。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-cc22f6cc1041c8cc1129](../../store/cases/case-cc22f6cc1041c8cc1129/ec6e60182fe19865967b7c173312ac2be6c4dbf45c87407c6da85b673b5778f3.json) · 结论：diagnosis, recommendation:4
  卡片版本：`ec6e60182fe19865967b7c173312ac2be6c4dbf45c87407c6da85b673b5778f3`
