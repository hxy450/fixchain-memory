# 迁移 OkHttp 磁盘缓存到 RCP ResponseCache 时，按运行时容量单位配置

ID：`lesson-1525eaff07e49d7f4f2a` · 版本：1

[本主题](index.md)

## 何时使用

源以字节数或 MiB 表达 OkHttp Cache 容量，目标设置 RCP ResponseCache 的 CacheConfiguration.maxSize。若直接传了 MiB 数，或短小 2xx 响应写入报 item is too long for cache limits，也适用。

## 适用情境

用于生产和测试中直接创建的 RCP 响应缓存。容量按该缓存类型和实际运行版本转换。

## 例外与边界

- 目标已有在同一运行版本验证过的容量转换时沿用。其它缓存类或运行版本按其各自已验证的单位配置。

## 原因

缓存容量限制涵盖响应记录。把字节计量的上限写成 MiB 的裸数，会使普通响应超出容量并在下一次访问时重新请求。

## 做法

1. 从 ResponseCache 的构造参数识别 CacheConfiguration.maxSize。在已验证的 API 26 运行时直接传源字节数，配置用 MiB 时乘 1024 × 1024 后传入。
2. 显式 set 缓存失败时保留该次写入错误信息，让上层能区分容量拒绝与其它失败，并沿用已有网络响应回退。 排查写入时可用 await cache.getState() 后取 count 读回缓存状态。

## 可选检查

- 在目标设备实际写入一条可缓存的 2xx 响应，await cache.getState() 后取 count 确认写入，并用同配置的测试缓存复核。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-4315af870be24f182303](../../../store/cases/case-4315af870be24f182303/84e753c25f601eb1ffe9fcc088fb2cad54200c01a84f3521e8bd942f07f4f155.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`84e753c25f601eb1ffe9fcc088fb2cad54200c01a84f3521e8bd942f07f4f155`
