# 前台定位只声明精确权限或拿全量授权挡住入口时，按定位权限等级先过权限门再取位置

## 何时使用

源同时申请 ACCESS_FINE_LOCATION 和 ACCESS_COARSE_LOCATION，或前台业务只需粗略位置。目标只声明或只动态请求 LOCATION，使用 all/every 过滤授权结果，或规格要求先申请权限而实现先检查开关或直接定位。

## 适用情境

用于 Stage 前台获取位置，包含可以用粗略位置的定位入口，以及同一应用里确实要求精确位置的操作。

## 例外与边界

- 后台定位受独立的后台条件约束。要求精确位置的功能只有精确权限满足时才进入。

## 原因

精确权限不能单独申请；已获得粗略授权的用户仍可用前台单次定位。声明、请求与 UI 失败出口断开时，定位按钮会静默或一直停在未定位。

## 做法

1. 先按业务区分粗略、可降级精确和必须精确。业务确需申请精确时，将 ohos.permission.APPROXIMATELY_LOCATION 与 ohos.permission.LOCATION 同时写入 module.json5 的 requestPermissions 和从 @kit.AbilityKit 取得的 AtManager.requestPermissionsFromUser 请求列表。只需粗略时两处只包含 ohos.permission.APPROXIMATELY_LOCATION。
2. 按返回 permissions 与同索引 authResults 找定位权限，0 表示已授权。粗略授权即可开放支持粗略的路径；两项已授权时可走精确路径，必须精确而未获精确时提示缺权限。进入请求前已有授权时按该级别继续。
3. 规格要求用户先授权时，权限判定后用 @kit.LocationKit 的 geoLocationManager.isLocationEnabled() 检查开关，再调用 geoLocationManager.getCurrentLocation。拒绝、当前不可再次弹窗、服务关闭和取位失败各接有文案的出口，保留源或规格中的手动选择入口及当前地图状态。API 12 起 authResults 为 -1 时可结合同索引 dialogShownResults 区分本次明确拒绝和系统未弹窗，后者给系统设置入口。
4. 构建提示 API 需要某项定位权限时，按调用的 @permission 对照本次模块声明及实际动态请求，补齐缺项再判该入口完成。

## 可选检查

- 实际定位入口覆盖仅模糊、两项允许和拒绝。另有必须精确的入口时核仅模糊不会进入它。若契约要求请求顺序，核未授权时先弹权限请求，已授权且系统开关关闭时显示关闭提示。
