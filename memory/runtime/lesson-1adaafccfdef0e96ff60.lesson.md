# 源定位同时交付区县名与坐标而目标只返回坐标时，补逆地理编码并分离显示名和目录 ID

ID：`lesson-1adaafccfdef0e96ff60` · 版本：1

[本主题](index.md)

## 何时使用

源 SDK 的定位结果直接提供区县或城市名，规格要求在本地粗筛未命中时仍显示定位名。目标接口只返回经纬度，把定位失败和目录 ID 未匹配合为同一个未定位状态。

## 适用情境

用于 Stage 前台坐标定位与本地目录匹配的端口和展示模型。源给出显示名、坐标及可能缺失的目录编号，业务仍需要能显示本次位置。

## 例外与边界

- 源只承诺坐标，或者已有端口交付了源所需粒度的地名时，保持现有能力。业务确实要求有效目录 ID 的操作按 ID 约束开放。

## 原因

坐标结果、反查地名和本地 ID 是三个结果。只用目录 ID 判断是否已定位会让已拿到的地名仍显示成未定位。

## 做法

1. 看到源按 district 为空取 city 等规则传名称，而目标 locate() 只传经纬度时，在规格和端口中写清坐标、地名、目录 ID 的各自来源与空值。源提供的地名优先使用，目标只有坐标时接反查。
2. API 9 起从 @kit.LocationKit 取 geoLocationManager，在设备具备 Geocoder 能力、isGeocoderAvailable() 为 true 且有合法的 WGS-84 坐标时，用 getAddressesFromLocation({ latitude, longitude, maxItems: 1, locale }) 取得地址。源需要区县优先时取首条可用结果的 subLocality、locality，再按源允许的粒度取 subAdministrativeArea 或 administrativeArea。
3. 用非空地名在本地目录查编号，结合现有坐标候选和源匹配规则。匹配不到时保留已得名称和坐标，已获地名即显示该名。反查不可用、空或失败时，保留坐标并按源契约显示已有名称或手动入口，只有契约明确接受坐标展示时才直接显示坐标。

## 可选检查

- 分别走坐标粗筛为空但有区县名、同名候选、区县空但有城市名、地理编码不可用和有效目录 ID 缺失的场景。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-8a889aba046e2d2f1f3e](../../store/cases/case-8a889aba046e2d2f1f3e/d6c863df73adde6df7d7fae82c5ccd79f8ba29a5a8f704ac1fa2581bf6f014b0.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`d6c863df73adde6df7d7fae82c5ccd79f8ba29a5a8f704ac1fa2581bf6f014b0`
