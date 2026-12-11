# 源相机能力位来自硬件或复合条件时，用当前会话探测与源业务门控共同决定入口

ID：`lesson-3ba544d1c80ea77680ce` · 版本：2

[本主题](index.md)

## 何时使用

源相机控制器从硬件信息、锁能力或固定值上报支持位，页面又按入口、内存、传感器和拍摄能力开关功能。目标见到枚举或 setter 就写 true，色温给常量范围，省略外部拍照意图或把自动水平代替陀螺仪。 源在打开期缓存能力并由 UI 多次读取，目标 getCameraFeatures 每次重新调用 manager 或 session，也适用。

## 适用情境

用于规格定义相机支持位和实现页面能力判定。设备能力按相机与会话模式读取，应用入口和使用场景的条件由宿主传入。

## 例外与边界

- 应用特有阈值、外部入口和默认回退服从源规则。缺不同传感器或不同相机会话能力时分别处理。已有等效门控时沿用。

## 原因

声明只代表接口存在，源平台的硬件等级、源常量和目标设备能力会分离。丢掉业务门会显示实际无法使用的选项，也会让设置页和取景页判断不一致。

## 做法

1. 源从特性、枚举或复合条件产生能力时，在规格表逐项保留源谓词及目标查询。源常量单记为源语义，目标查询绑定当前会话或模式，查询缺失或异常时把相关能力标为不可用。 对源打开时缓存的 capabilities，在当前相机初始会话 commitConfig 成功后用 getSupportedOutputCapability(camera, sceneMode) 及活动会话的支持查询建立一次完整快照。UI getter 只读快照。尚未有首份快照时显式报未就绪，换相机或有效模式时重建，关闭期间只给原实例已绑定的 UI 提供其快照。显示尺寸、当前 zoom 等派生状态在内存更新。
2. 已配置的会话自 API 11 起用 isExposureModeSupported(EXPOSURE_MODE_LOCKED) 判断曝光锁。API 20 起用 isWhiteBalanceModeSupported(LOCKED) 判断白平衡锁。源有自动、阴天、白炽灯、荧光灯或日光预设时，分别查 AUTO、CLOUDY、INCANDESCENT、FLUORESCENT、DAYLIGHT 的支持再展示。手动色温要求 MANUAL 受支持、有有效 getWhiteBalanceRange 的 K 范围及源业务允许。
3. 白平衡解锁和会话重建时，若当前会话仍支持已选预设或手动色温，按用户选择恢复，手动时先设 MANUAL 后设有效 K 值。当前会话不支持该选择时走源回退并显示实际模式。
4. 源按外部拍照请求禁用包围曝光、焦点包围、全景或快速连拍时，从实际宿主注入同一入口判定并保留每个模式的独立合取条件。源全景要求陀螺仪时复用陀螺仪服务，API 12 起可用 getSingleSensorSync(SensorId.GYROSCOPE) 探测，当设备或业务条件未满足时关闭相应入口。
5. 源按内存和连拍能力开放高速连拍时保留二者，降噪若还要求可控曝光时长也保留该合取条件。阈值取源有效配置。复用同一判定供取景与设置读。依赖暂缺时列出数据提供方和实际启用条件。

## 可选检查

- 核一次外部拍照请求、一个无陀螺仪或不支持连拍的相机，以及切会话后白平衡预设恢复。
- 模拟首次 commit、切相机或模式及关闭期间旧 UI 读取，多次调用能力 getter 不增加原生查询次数，新实例在完成快照前不报部分能力。

来源支持：3 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-168300edfa3644b0f14a](../../../store/cases/case-168300edfa3644b0f14a/79e3a447504de5357a4bc6ac0687a348e9214a503b0e3ef26e892f4d596ce8b3.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`79e3a447504de5357a4bc6ac0687a348e9214a503b0e3ef26e892f4d596ce8b3`
- [case-d160173a312daca7fc69](../../../store/cases/case-d160173a312daca7fc69/d91c39d7295c87d4a04f83610561ebe0ef66c0dfd3d09f47323efc62976d0f41.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4
  卡片版本：`d91c39d7295c87d4a04f83610561ebe0ef66c0dfd3d09f47323efc62976d0f41`
- [case-d5698429a34c85664785](../../../store/cases/case-d5698429a34c85664785/7ab31e28c5c952c7e5c7b20548bde4e7bd5dbfb464237ece26dfb1b81c2cebe0.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:7
  卡片版本：`7ab31e28c5c952c7e5c7b20548bde4e7bd5dbfb464237ece26dfb1b81c2cebe0`
