# 服务端预签名 PUT 可能返回 HTTP 时，按有效源策略只给获批端点放行

ID：`lesson-b1ad9cf8f0941aeb7b1d` · 版本：1

[本主题](index.md)

## 何时使用

源使用接口返回的绝对 URL 做上传，Android 清单或网络安全配置允许该端点所需的明文分支。目标在统一 Raw 路径只认 HTTPS、自动升级返回地址，或准备给所有 Raw 请求打开 HTTP。

## 适用情境

用于实现预签名上传请求的协议门槛和目标选择。保留签发方提供的请求对象与上传完成契约，协议例外绑定具体已批准端点。

## 例外与边界

- 服务端或已获批的目标契约只给 HTTPS 时保留拒绝 HTTP。没有明文批准或目标网络策略禁止时，把该分支留作待裁决并返回明确错误。相对路径走普通服务选址。

## 原因

返回地址已决定上传服务器和请求目标。全局 HTTPS 检查会在请求前拒绝合法分支，改写协议会改变接收方契约，给所有动态 URL 放行则会扩大明文范围。

## 做法

1. 沿源预签名响应取最终 URL 和方法，按实际调用链确定 Android 合并清单、networkSecurityConfig 的域名或基线及 HTTP 栈对它的处理。目标已有 HTTPS-only 决策与实际返回冲突时，写清地址分支和差异交用户决定。
2. HTTPS 保持默认。只有经批准的预签名上传 PUT 端点且域名满足已明确的限制时，才允许原样使用 HTTP 绝对地址。其他端点仍按 HTTPS 规则验证。解析用于判协议、主机及端点约束，发送沿用服务端返回的协议、路径、查询和原约定请求头。
3. 目标使用 @kit.NetworkKit 的 http 时，传原 URL 与 http.RequestMethod.PUT。在 SDK API 23 的请求选项中，用 ArrayBuffer 的 extraData 承载需要直接上传的二进制。上传成功后才接原有 complete 回调，HTTP 交给获准的传输栈，拒绝分支使用明确错误。

## 可选检查

- 验收同一预签名上传的 HTTP、HTTPS 两支及另一端点的 HTTP 被拒。对允许分支比较客户端收到的 URL、实际请求目标、方法和请求体，成功后才收到完成回调。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-6a6e6b7124655d1844a6](../../../store/cases/case-6a6e6b7124655d1844a6/29f65c5a77bf9c2608fffe81f8604b9fb194326fa294baa9057de2c9ad8b72ef.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`29f65c5a77bf9c2608fffe81f8604b9fb194326fa294baa9057de2c9ad8b72ef`
