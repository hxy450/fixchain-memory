# 线上整数承载 Long 或字符串标识时，从原始 JSON 保留精确值和边界类型

ID：`lesson-4d62cc904106b0f1abf3` · 版本：2

[本主题](index.md)

## 何时使用

源模型用 Kotlin Long、Java long，或用 Gson String 接收线上整数标识。目标字段写成 number，或 HTTP 与落盘先普通 JSON.parse 再转 bigint 或字符串，回查时可能传错标识。

## 适用情境

用于穿过 HTTP、模型、查询参数、请求体和持久化 JSON 的精确整数。分别记线上 token、模型语义和各边界编码，响应和发送的类型可不同。

## 例外与边界

- 合同保证整数始终在 ±(2^53−1) 内且模型语义为数值时可用 number。纯字符串合同保留原文本，包括前导零。特殊格式、数据库数值列和平台通道使用双端合同允许的无损表示。
- 只声明 Android 类型，或抽样只见短整数字段时，无法据此断定线上整数一直安全。已经在解析前保留原文或等效精确值的入口沿用。

## 原因

普通 JSON 数字解析先产生双精度 number。舍入后转字符串、断言类型或转 bigint 都拿不到原值，详情回查、状态更新和缓存读回可能落到别条记录。

## 做法

1. 在真实报文和 Android 模型间标出字段路径、JSON token 类型、可空性及已知量级或范围保证。可越界的整数语义用 bigint，Gson String 语义保留字符串，安全数值保留 number。HTTP 先取原文，NetworkKit API 9 起可设 expectDataType: http.HttpDataType.STRING。
2. 线上数值交给 String 模型，且字段是逐位比较或回传的标识时，在第一次普通解析前用能识别 JSON 词法和字段路径的解析器取十进制整数值 token 原文，直接作为字符串。只转换约定的字段，已有字符串和 null 保持原样，布尔、小数或对象依该字段合同处理。对精确整数模型在同一入口把约定的词法值交给 BigInt。
3. 混合报文需要 bigint 且 SDK API 12 起时，可用 @kit.ArkTS 的 JSON.parse(text, undefined, { bigIntMode: JSON.BigIntMode.PARSE_AS_BIGINT })，再把合同指定整数字段中安全的 number 转 bigint，保留普通字符串、null 和小数。低于 API 12、必须保留原始字面形式或仅某些字段允许大整数时，用第 2 步的按路径词法解析。
4. 查询参数用精确值的十进制文本并沿用原编码。请求体要求 JSON 数字时发送无引号的精确十进制值，API 12 起可用 @kit.ArkTS 的 JSON.stringify 输出 bigint 字段，旧版本用保精度的编码器；只有服务端允许字符串才发送带引号的值。
5. 偏好、DAO 或桥接另存 JSON 时，读写成对。本地自有格式可用十进制字符串落盘，只在合同指定的整数模型字段恢复 bigint；要求 JSON 数字则用保精度读写。历史值已舍入时从真实值来源补齐。

## 可选检查

- 用长短、正负整数、普通字符串和 null 验证指定路径，以及旁边的小数和字符串内容未被转换。以报文原值断言回查 ID、请求体 token、缓存读回。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-c179cd94000a4fea75a5](../../../store/cases/case-c179cd94000a4fea75a5/b3db1d9145c4fcf637fa09427c869a60c02aa8a8f46686c94913ab844f445003.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`b3db1d9145c4fcf637fa09427c869a60c02aa8a8f46686c94913ab844f445003`
- [case-c3b604f7e0b6151694b0](../../../store/cases/case-c3b604f7e0b6151694b0/2e61ac3e70012ab4f2f18e3d97bc8403e704dcd688f31b4d46a7a17fe4890d2e.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`2e61ac3e70012ab4f2f18e3d97bc8403e704dcd688f31b4d46a7a17fe4890d2e`
