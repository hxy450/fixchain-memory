# 自建 HTTP 缓存承接源端请求级 maxAge（如强制刷新）时，新鲜期取条目自身新鲜期与请求 max-age 的较小值

ID：`lesson-57a67ddfdb39c230d4fb` · 版本：2

[本主题](index.md)

## 何时使用

网络层实现阶段，编写自建 HTTP 缓存的命中判定，把源端请求级缓存指令（OkHttp CacheControl.Builder().maxAge）接入新鲜度计算时

## 适用情境

源端在强制刷新等入口给请求设 maxAge 来触发条件 GET、限制请求频率，其余请求走 OkHttp 磁盘缓存的默认判定；目标自建缓存层按条目寿命（响应 max-age、Expires 或 Last-Modified 启发式）决定是否直接交回缓存体，请求上的 max-age 只在条目寿命缺省时才用。

## 原因

OkHttp 判定新鲜度时，请求带 max-age 就把新鲜期取为它与响应自身新鲜期中的较小值，请求 max-age 是上限；只把它当缺省值时，已存超过上限、仍在自身寿命内的条目被直接复用、不联网，强制刷新拿不到源站的新内容。

## 做法

1. 新鲜期按 OkHttp（3.0.0 与 okhttp-jvm 5.5.1 相同）计算：先取响应 max-age，没有取 Expires − Date，再没有、带 Last-Modified 且 URL 不带查询串时取 (Date − Last-Modified) 的十分之一，都没有为 0；请求带 max-age 时取两者较小。缓存年龄按 OkHttp 的 RFC 7234 算法取：响应 Age 头与「收到响应时刻 − Date」（不取负，没有 Date 头时为 0）中的较大值，加上从发出请求到现在的时长（没有 Age 头，Date 又不早于收到时刻或没有 Date 头时，就是从发出请求时起算）。响应的 Cache-Control 与 Pragma 头都不带 no-cache 时，缓存年龄 + 请求 min-fresh 小于 新鲜期 + 请求 max-stale（请求没写这两项时按 0，响应带 must-revalidate 时不计 max-stale）才直接交回缓存体；响应带 no-cache 时不论年龄都按第 2 步校验。
2. 超出新鲜期时按条目校验器发条件请求：有 ETag 带 If-None-Match，没有 ETag 而有 Last-Modified（或 Date）带 If-Modified-Since，服务器回 304 时沿用缓存体；都没有就发普通请求。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-ed07d870ecdcde35974c](../../../store/cases/case-ed07d870ecdcde35974c/bb5f83b4970831264275db6cc0eb5331fbbd88a97dad73b9372780869466944a.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`bb5f83b4970831264275db6cc0eb5331fbbd88a97dad73b9372780869466944a`
