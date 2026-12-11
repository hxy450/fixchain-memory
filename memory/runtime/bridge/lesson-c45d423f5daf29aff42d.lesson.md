# 源 NFC 入口分开判断适配器、开关或标签技术时，分别保留限制、设置和读卡路径

ID：`lesson-c45d423f5daf29aff42d` · 版本：2

[本主题](index.md)

## 何时使用

Android 入口先判 NfcAdapter 是否存在，再按 isEnabled 或标签技术决定提示、打开设置或读卡。目标验收、服务端口或 ViewModel 只剩 isAvailable()，把 Core 缺失、开关关闭、Tag 或技术不支持及调用异常都送到同一个不支持出口时适用。

## 适用情境

用于 Stage 启动或点击读卡入口的 NFC 规格、服务端口和实现。逐支保留原状态写入、提示、设置跳转、返回后的触发方式和正常读卡。

## 例外与边界

- 源本就合并返回且可见结果和持久副作用都相同的分支，沿用该分流。目标已保留等效行为时沿用。
- 只有源路径检查标签或特定技术时才在相同节点做这项判断。尚未发现标签时保留原入口可达条件。

## 原因

硬件能力、NFC 开关和标签技术独立决定能否继续。把它们压成一个 false 会让有 NFC 的设备显示不支持，丢掉用户可以开启 NFC 再读卡的路径，或错误地限制其他功能。

## 做法

1. 看到源按适配器、开关或标签技术返回不同结果时，按实际返回点把触发、状态、副作用和验收结果写进规格与服务端口。让服务和 ViewModel 分别处理源已有的无硬件、关闭、可读及标签技术结果，调用异常走独立出口，仅编辑等持久限制留在源无适配器分支。
2. 鸿蒙先以 canIUse('SystemCapability.Communication.NFC.Core') 判断 Core，命中后从 @kit.ConnectivityKit 取 nfcController，API 9–25 用 isNfcAvailable() 补设备能力判断，API 26 起且项目 SDK 已导出时用 isNfcSupported()。确认支持后用 isNfcOpen() 读开关，源还区分正在切换时改用 getNfcState()，将 STATE_TURNING_ON 和 STATE_TURNING_OFF 接回各自的源过渡状态。
3. 源关闭分支打开 ACTION_NFC_SETTINGS 时，目标在 API 24 起且项目 SDK 已导出接口、设备具备设置能力的 Phone、Tablet 或 Wearable 上，从 @kit.BasicServicesKit 调用 settings.openNfcSettingsPage(context)，传 Stage 的 UIAbilityContext 或 UIExtensionContext。接口不可用、跳转报错或该设备不生效时，走源或获准的替代入口，没有可用入口时提示手动到系统设置开启。
4. 支持且已打开时沿源进入读卡。关闭态保留开启提示，源要求从设置返回后再次点击时，返回保持当前页，由下一次点击重读开关再决定是否进入。
5. 源另检标签或特定技术时，在原判断点用 canIUse('SystemCapability.Communication.NFC.Tag') 查标签能力，已经发现标签时从 TagInfo.technology 取该标签的技术列表。只返回 false 的分支继续交给原调用链决定提示，保留无适配器分支专属的限制状态。

## 可选检查

- 分别走无 NFC、已支持但关闭、已开启和源标签技术不支持的入口，核对提示及持久标志。关闭分支核设置入口和返回停留位置，开启后再点才按源契约进入读卡。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-3393a7b63a1c499d3e05](../../../store/cases/case-3393a7b63a1c499d3e05/087ad61eaf4cd66f5dd27160d6f41eb70eb9c6fde92f045fd1fa60037f6c32c9.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`087ad61eaf4cd66f5dd27160d6f41eb70eb9c6fde92f045fd1fa60037f6c32c9`
- [case-e5655934c3f8870c44d9](../../../store/cases/case-e5655934c3f8870c44d9/a4237b5912157b58b0850e3ddd1757e5ca48ae3bbbf0bd425ee7c766aee19544.json) · 结论：diagnosis, recommendation:3
  卡片版本：`a4237b5912157b58b0850e3ddd1757e5ca48ae3bbbf0bd425ee7c766aee19544`
