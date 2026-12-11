# 蓝牙 UI 按适配器终态或设备链路判定时，回读实时状态并聚合各协议

ID：`lesson-62a40bc48ec2e26c8f45` · 版本：1

[本主题](index.md)

## 何时使用

源端点击时读 BluetoothAdapter、只在开关终态刷新，或听设备级 ACL 广播。目标用 state === STATE_ON 处理所有回调、以页面 @Local 缓存拦入口，或把 A2DP/HFP 任一协议断开写成整个设备已断开。

## 适用情境

用于开关渲染、设备入口和连接页，以及应用有多个已知协议共同表示同一设备连接的场景。

## 例外与边界

- 仅展示某一协议的连接时按该协议真值展示。业务只支持经典蓝牙时 STATE_BLE_ON 不能开放经典设备操作。源没有蓝牙开关门控的页面沿用其导航契约。

## 原因

权限、过渡态、迟到回调和各 profile 的连接属于不同的状态，直接映射到一个布尔值会造成错关、误挡入口或提前提示断开成功。

## 做法

1. 把源终态与目标回调、设备级与 profile 级事件逐项对应。access.on('stateChange') 到达时用 access.getState() 回读。读到 STATE_ON 就显示开，BLE 能力确实可用的业务可纳入 STATE_BLE_ON，收到并读到 STATE_OFF 才发布关闭。回读为过渡态，或回读为 OFF 而回调不是 OFF 时，保持上次确认状态。
2. 首屏在 getState 具备调用条件时先同步读取并提交系统状态，再等偏好和通知授权等无关 I/O。源点击确有系统门控时在 ViewModel 或 service 决策点取得操作所需权限后实时回读。页面通过该入口执行。
3. 设备级动作以该设备在任务涉及的所有 profile 上的已确认状态为准。收到 A2DP 或 HFP 的断开通知时，用各 profile 的 getConnectedDevices() 或 getConnectionState(deviceId) 聚合。任一仍连接就保持设备已连接，全部确认断开才显示断开成功。配对成功以系统配对回调或 getPairState 的 BOND_STATE_BONDED 确认。

## 可选检查

- 复现初次进入与快速开关，过渡和迟到 OFF 时核可见状态。对同时连接 A2DP 与 HFP 的设备逐一断开，验证首次和最后一次断开显示不同结果。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-c9f54856d3fb74cbd54b](../../../store/cases/case-c9f54856d3fb74cbd54b/44393c2b1eb069a8783fb6cdaf2173655cd8ced3e5c347c5d8df872baf20fba2.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`44393c2b1eb069a8783fb6cdaf2173655cd8ced3e5c347c5d8df872baf20fba2`
