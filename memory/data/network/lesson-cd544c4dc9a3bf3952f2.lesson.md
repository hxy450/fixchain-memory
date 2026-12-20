# OkHttp 超时迁到 @ohos.net.http 时按源客户端 Builder 的显式值换算毫秒传给每次请求；源端没设的项写 OkHttp 缺省 10 秒

ID：`lesson-cd544c4dc9a3bf3952f2` · 版本：2

[本主题](index.md)

## 何时使用

网络基础层规格与实现阶段，确定共享 HTTP 封装的 connectTimeout、readTimeout 时

## 适用情境

源端在实际发请求的 OkHttpClient.Builder 上显式设 connectTimeout、readTimeout（如 60 秒、100 秒）；目标共享 HTTP 封装把超时常量传给 http.request 的选项，派工或规格可能只写“对齐超时”或转引专项规格。

## 原因

超时值写在源端客户端的构建处，规格摘要常只写“对齐超时”而不给数；实现者拿不到值时容易套 OkHttp 的缺省 10 秒，连接或读取超过 10 秒、本在源端时限内能完成的请求会提前失败。

## 做法

1. 从源端实际用于发请求的那个客户端读 connectTimeout、readTimeout（及 writeTimeout）与时间单位，换算成毫秒写进共享常量，并确认真实请求的选项引用了这些常量；源端没设的项按 OkHttp 缺省 10 秒显式写 10000，不留空交给目标缺省（@ohos.net.http 的 connectTimeout、readTimeout 缺省 60000 ms）。两端的 readTimeout 含义不同：OkHttp 的是每次读操作的最长等待，整次调用缺省不限时（callTimeout 为 0）；@ohos.net.http 的是从请求开始到结束的总时长（含 DNS 解析、建立连接和传输）。照抄过去的读超时会同时限住整次请求，总耗时超过它的大响应或慢传输会比源端先失败，这类请求的 readTimeout 按预期的最长总耗时另定（源端设了 callTimeout 的按它定，0 表示不超时）。源端的 writeTimeout 在 @ohos.net.http 里没有对应字段。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-68d40378c472f14060b6](../../../store/cases/case-68d40378c472f14060b6/744f9ee3d7adf8957f09245ab7719666045105ed2ce2181dfb8ce0ec15f8322f.json) · 结论：diagnosis, recommendation:2
  卡片版本：`744f9ee3d7adf8957f09245ab7719666045105ed2ce2181dfb8ce0ec15f8322f`
- [case-d5bb2ff28c42c2302bf3](../../../store/cases/case-d5bb2ff28c42c2302bf3/ea7d4e27ac76e76e9c943dd9603881aae890cc72f32989f4aac9fc434dd4f1dc.json) · 结论：diagnosis, recommendation:2
  卡片版本：`ea7d4e27ac76e76e9c943dd9603881aae890cc72f32989f4aac9fc434dd4f1dc`
