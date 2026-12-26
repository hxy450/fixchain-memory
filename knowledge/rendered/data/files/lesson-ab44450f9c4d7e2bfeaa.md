# 源端 takePersistableUriPermission 存下 URI 供以后读写时：选定后持久授权，重启后先激活再访问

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 官方参考文档 ContentResolver、Intent。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕安卓 ContentResolver.takePersistableUriPermission(Uri uri, int modeFlags)（API 19 起）：取得后授权跨设备重启仍记住；只有带 Intent.FLAG_GRANT_PERSISTABLE_URI_PERMISSION 授出的授权能持久化
- 〔适用情境〕安卓 ACTION_OPEN_DOCUMENT 返回的文档带可持久化的读写授权，要跨重启访问须由应用显式调用 takePersistableUriPermission
- 〔原因〕Picker 选择或保存文件拿到的 URI 只带临时读写权限，临时授权在应用退出后或者设备重启后清除
- 〔做法第 1 步〕import { fileShare } from '@kit.CoreFileKit'；fileShare.persistPermission(policies: Array<fileShare.PolicyInfo>): Promise<void>（API 11 起）；PolicyInfo 是 { uri: string; operationMode: number }，fileShare.OperationMode.READ_MODE = 0b1、WRITE_MODE = 0b10，读写用按位或组合
- 〔做法第 1 步〕fileShare.activatePermission(policies: Array<fileShare.PolicyInfo>): Promise<void>（API 11 起）：持久化是激活的前提；已持久化的授权在应用每次启动时并未加载到内存，须先激活才能正常访问
- 〔做法第 1 步〕persistPermission 只能对已获取到的临时权限做持久化，否则报错；policies 数组上限 500；不支持远端 URI；媒体类 URI 从 API 22 起支持持久化和激活
- 〔做法第 1 步〕persistPermission、activatePermission 的失败：权限校验不过抛 201；有 URI 失败抛 13900001，异常的 data 是 PolicyErrorResult 数组，code 取 PERSISTENCE_FORBIDDEN = 1、INVALID_MODE = 2、INVALID_PATH = 3、PERMISSION_NOT_PERSISTED = 4（4 自 API 12 起）
- 〔做法第 1 步〕fileShare.checkPersistentPermission(policies: Array<fileShare.PolicyInfo>): Promise<Array<boolean>>（API 12 起）：逐项返回该 URI 是否已有持久化授权
- 〔做法第 1 步〕ohos.permission.FILE_ACCESS_PERSIST：SDK 6.1.0 的权限定义里是 system_grant、availableLevel normal、起始版本 11，在 module.json5 的 requestPermissions 里声明
- 〔做法第 1 步〕FILE_ACCESS_PERSIST 在 API 11 是 system_basic，API 12 起为 normal。只做本地调试且只适配 API 12 及以上，可直接声明使用；适配 API 12 之前的版本，或应用要上架应用市场，仍按受限权限（访问控制列表 ACL）方式申请
- 〔做法第 1 步〕持久授权接口属系统能力 SystemCapability.FileManagement.AppFileService.FolderAuthorization：本机 SDK 的 HarmonyOS 设备定义里 phone、tablet、2in1 含它；OpenHarmony 文档的 Phone 设备最小能力集清单不含它；可用 canIUse('SystemCapability.FileManagement.AppFileService.FolderAuthorization') 确认设备是否支持
- 〔做法第 1 步〕应用卸载时此前的持久化授权数据会清除，重新安装后须重新授权（应用没有另外配置授权保留时）
- 〔适用情境〕fileIo.openSync 支持直接用 URI 打开文件；覆盖写已有文件时，OpenMode.TRUNC（配合 WRITE_ONLY 或 READ_WRITE）把原文件长度裁为零（import { fileIo } from '@kit.CoreFileKit'）
- 〔做法第 1 步〕HarmonyOS 6.1.0 模拟器、调试签名下：module.json5 直接声明 ohos.permission.FILE_ACCESS_PERSIST，对保存选择器返回的 URI 持久化读写授权，强停并重启应用、激活后，所选文件可以被重新写入
