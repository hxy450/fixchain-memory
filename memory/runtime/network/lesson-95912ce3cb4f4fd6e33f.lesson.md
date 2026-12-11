# 启动注册的网络监听会调用业务时，把初始网络和真实切换条件接到同一触发链

ID：`lesson-95912ce3cb4f4fd6e33f` · 版本：1

[本主题](index.md)

## 何时使用

Android Application 初始化动态注册 CONNECTIVITY_ACTION 接收器，或注册默认网络回调，其本体按前后网络类型做业务。目标只在验收列了来源常量、把接收器归为胶水，或每次网络回调都触发同一业务。

## 适用情境

用于写规格及实现默认网络迁移。范围包括源会话启动时先记当前网络类型，以及只有特定方向的网络转换才调用服务的入口。

## 例外与边界

- 源监听的是指定网络、实际的每网络变化或任意可用通知时，沿源实际监听范围和状态语义，不套默认网络及方向过滤。已完整迁移相同触发范围时沿用。

## 原因

回调注册和来源常量都无法描述业务方向。丢掉接收器本体会让切换后没有业务动作，逐通知上报又会在首次连接或重复通知时误触发。

## 做法

1. 初始化链或上游契约点名监听时，读实际接收器或回调本体。存在业务调用时把注册、实现、业务消费方写成源锚点，在数据流、服务和验收列出初始值、触发条件、对应来源参数和明确承接。只列来源枚举时，补每个值的实际调用路径或批准的裁剪。
2. 源观察默认网络时用 @kit.NetworkKit 的 connection.createNetConnection()，在初始化先用 getDefaultNet() 和 getNetCapabilities(netHandle) 取得初态，无可用网络按源记录未知或离线。由当前应用的 HAP 声明 ohos.permission.GET_NETWORK_INFO。
3. 在同一实例先绑定 netAvailable、netCapabilitiesChange、netLost，再 register。注册成功以及收到通知时经同一处理入口重读当前默认网络及 bearerTypes，串行处理或丢弃过期读取结果。在所属生命周期结束时用 unregister。
4. 按源相邻状态与方向判断，在调用业务前提交当前网络作为下一次基线。若源只在蜂窝转 Wi-Fi 时触发，就用 BEARER_CELLULAR 到 BEARER_WIFI 这条边和原来源参数，首个快照、重复通知、反向变化及离线依源规则更新状态。

## 可选检查

- 走初始已是 Wi-Fi、蜂窝转 Wi-Fi、Wi-Fi 转蜂窝和连续重复通知，核只在应触发的条件上调用绑定的业务方法并传正确的来源。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-c234d95411230bdbffda](../../../store/cases/case-c234d95411230bdbffda/e3b3d43443778d8a128ba496cab8800cdbd7f3b8edc2f363eb8c78bf0537ecc3.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`e3b3d43443778d8a128ba496cab8800cdbd7f3b8edc2f363eb8c78bf0537ecc3`
