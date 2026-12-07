# 源端用 KeyChain 别名提供客户端证书时，目标把证书文件复制进沙箱并存口令，每个远程客户端的请求都设 clientCert

ID：`lesson-b2521ecf9ec5f3e625aa` · 版本：2

[本主题](index.md)

## 何时使用

功能实现阶段，迁移远程协议客户端的双向 TLS（客户端证书）支持，决定证书的选择结果怎样存储并进入 HTTP 请求时

## 适用情境

源端用 KeyChain.choosePrivateKeyAlias 让用户选证书、只保存别名，HTTP 客户端在别名非空时经 X509KeyManager 用 KeyChain.getCertificateChain、getPrivateKey 提供证书；目标用 @ohos.net.http 的 HttpRequestOptions.clientCert（API 11 起）或 rcp 的客户端证书配置发请求，规格把“证书交给 HTTP 栈”列为验收项。

## 例外与边界

- 规格或已批准的决策明确不支持客户端证书认证，并登记了这项差异时

## 原因

目标请求接口收的是证书与私钥的文件路径（或证书内容）加口令：@ohos.net.http 的 ClientCert 要 certPath、keyPath，可选 certType（PEM、DER、P12）与 keyPassword，不收系统证书别名。只存别名或让用户手输别名、远程客户端仍用不带证书的共享 HTTP 实例时，请求不带证书，要求客户端证书的服务器在 TLS 握手就拒绝，账户加不上也同步不了。

## 做法

1. 改造选择与存储：用文件选择器选 .p12、.pfx 或 .pem，复制进应用沙箱目录，把路径、类型和口令随账户凭据保存；新增账户和账户详情两处入口用同一套选择与存储，不以手输别名代替。
2. 构造远程协议客户端时按账户保存的证书组 ClientCert（certType 按文件格式设 P12、PEM 或 DER，不设时按 PEM；.p12、.pfx 或已含私钥的证书文件，keyPath 传空字符串；keyPassword 填保存的口令），在 https 请求的 requestOptions.clientCert 上设置；每个远程客户端都经这条构造路径，不留不带证书的共享单例。
3. 删除账户时一并删除复制进沙箱的证书文件。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-5b56aef2fe62a91aea62](../../../store/cases/case-5b56aef2fe62a91aea62/712793325bec50de8244704ba76c9ca5831d42c5e639dde6ee5d3eebe21850b6.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`712793325bec50de8244704ba76c9ca5831d42c5e639dde6ee5d3eebe21850b6`
