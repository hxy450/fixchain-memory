# Flutter 联邦插件缺 OHOS 实现且核心链等待回调时，按原生能力选本地替代并接通终态

ID：`lesson-f7d7d0f69cdac0c6ecd5` · 版本：1

[本主题](index.md)

## 何时使用

业务仍调用只联邦 Android/iOS 的插件，Registry 缺当前 OHOS 版本，方案据此直接标 F5、通道留空或未接入实际实现。调用者通过 Future、Completer 或监听等待上传等原生操作的终态。

## 适用情境

用于冻结业务 Dart 时选 Flutter 插件替代层级并接入依赖，适用于原生工作可以拆成当前 SDK 可实现的本地文件读取、协议签名和 HTTP 请求的核心链。

## 例外与边界

- 已有适配版本或现有覆盖能兑现实际方法、终态和注册时，保留该实现。
- 确实缺少不可替代的能力时，按实际业务关键性记录阻断，接通调用方能够处理的失败出口。

## 原因

包索引只显示发布的实现。原生操作没有已接入的处理器时，依赖独立平台事件结算的等待不会被一个方案状态结束，页面可能持续加载。

## 做法

1. 看到所需 OHOS 包缺失或方案把核心等待链标 F5 时，沿实际 Dart 调用和原 Android 实现列出必需能力及终态，含 platform_interface、真实通道、参数、编解码和调用者用来结算的返回或事件。
2. 先核已发布的 OHOS 包和同包 OHOS 分支（F1、F2），都不可用时评估 F3 本地实现。源需要读取本地文件并发送 HMAC 签名请求时，用 @kit.CoreFileKit 读取字节、@kit.CryptoArchitectureKit 计算源协议指定的 HMAC。原协议使用二进制 PUT 或 POST 时，用 @kit.NetworkKit 的 http.request 设置对应 method 和请求头，在 extraData 传 ArrayBuffer 并读取 responseCode，发起请求的模块声明 ohos.permission.INTERNET。
3. 在 F3 保留包名与业务所用 Dart API，登记 OHOS 插件并用根 pubspec.yaml 的 dependency_overrides 指向本地包。按原协议的 HTTP 状态和载荷判成功，读文件、签名、网络或服务拒绝走实际调用方消费的失败终态。
4. 本地兼容及其它获准替代均缺具体能力时，在 F5 记录缺项与影响的核心链。为仍可调用的入口交付可运行的失败实现并接入依赖，按调用者等待方式返回错误或发送失败事件，使等待及加载状态能结束。

## 可选检查

- 核本次插件的本地或固定依赖、OHOS 注册与实际入口。真机走到上传结果及其后续业务调用，另触发一次可控失败，确认业务收到约定终态并退出加载。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-075213be62b42126e39f](../../../store/cases/case-075213be62b42126e39f/882d71e04920c84a606c0ee1b3792f810570bbad5743a3a473a88d90a87287f4.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4
  卡片版本：`882d71e04920c84a606c0ee1b3792f810570bbad5743a3a473a88d90a87287f4`
