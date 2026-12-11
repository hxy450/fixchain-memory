# 源入口运行时固定或禁用桌面快捷方式时，按 AppGalleryKit 预检和真实桌面能力接线

ID：`lesson-1973fdfed2fd70cc3af5` · 版本：1

[本主题](index.md)

## 何时使用

源用户操作调用 requestPinShortcut 或按同一 ID disableShortcuts，目标只弹服务卡片引导、记日志或把删除整条写成空操作。

## 适用情境

用于由用户固定单个内容或功能到桌面，并随内容生命周期处理快捷方式的三方 Stage 入口。

## 例外与边界

- 源只有安装时声明的长按快捷方式时，按 Ability 的静态 profile 配置。
- 设备缺能力、用户拒绝或项目最低 API 不支持时，保留该失败分支，替代交付按明确批准。

## 原因

运行时由桌面创建带稳定 ID 的入口，应用内提示没有该实体，内容失效后仍可触发过期入口。

## 做法

1. 看到源运行时固定、禁用和载荷契约时，给同一内容稳定 ID 和可被本应用接收的 Want，迁移中已有等效桌面入口时沿用。
2. API 14 起，在具有 AppGalleryService 能力的手机、平板或 PC/2in1 上用 productViewManager.checkPinShortcutPermitted 传当前 UIAbilityContext、ID 和 Want，按图标来源传资源名，或传文案与沙箱前后景路径。检查允许并取得有效 tid 后交给 requestNewPinShortcut，用户拒绝、重复、超量和凭据失效各走真实结果。
3. 源随删除、回收站等动作禁用时，按原触发点和同一 ID 处理固定实体。部署 SDK 和设备均支持 API 24 的 AppGalleryKit 时，用 productViewManager.getPinShortcutInfos 与 removePinShortcut 查询和删除，处理不存在或用户拒绝。较低版本确认没有等效固定项通道时保留能力缺口，已失效的 ID 点击后走源对应的无效内容出口。

来源支持：1 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-7f8dcb2d9341693d1225](../../../store/cases/case-7f8dcb2d9341693d1225/9bc002a9ae47b1515ae4f83a7641866747bdf2d6e5d4dae238785c21ea360875.json) · 结论：diagnosis, recommendation:1
  卡片版本：`9bc002a9ae47b1515ae4f83a7641866747bdf2d6e5d4dae238785c21ea360875`
