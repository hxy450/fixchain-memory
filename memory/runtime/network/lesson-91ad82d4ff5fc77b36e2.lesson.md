# Cipher 分段输出可能为空或 GCM 有独立认证标签时，判空取块并始终完成认证

ID：`lesson-91ad82d4ff5fc77b36e2` · 版本：1

[本主题](index.md)

## 何时使用

源协议用 AES/GCM/NoPadding 处理可为空的正文，或分块 Cipher 可能尚无输出，目标在同步或异步 update、doFinal 后直接取 .data。

## 适用情境

用于迁移 CryptoArchitectureKit 的分段或一次性对称加解密，并保持源报文认证格式。

## 例外与边界

- 失败的认证、无效填充或其它 API 错误仍沿错误分支返回。协议 GCM 标签长度若超出该 API 已支持的契约，选已确认能保持协议的实现。

## 原因

声明中的 DataBlob 不能表示某些合法的无输出调用。直接取 data 会中断空包或分块流程，忽略 final 则会丢失 GCM 认证结果。

## 做法

1. 对 update、doFinal 和 API 12 起的 updateSync、doFinalSync 都先判返回值是否为空，再取 data 并按原调用顺序拼接字节。空输出记为本次零字节，保留同步改写前的判空和真实错误分支。
2. 分段路径已把输入交给 update 且无尾部时，仍调用接受 null 的 doFinal（API 10 起）或 doFinalSync（API 12 起）完成运算。空正文按协议编码并完成加密，保留输出认证标签。
3. 使用 CryptoArchitectureKit 的 16 字节 AES-GCM 标签契约时，按拼接输出的末尾 16 字节提取标签并保留源线上编码。解密初始化把线上标签填入 GcmParamsSpec.authTag，密文交给解密输入，成功 final 返回空时保留先前的明文字节。

## 可选检查

- 在设备上核空正文、非空正文和错标签的协议往返，分别确认空包仍有标签、非空解密完整、认证错误未被当成空块。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-c5fdc6640404c3d6440e](../../../store/cases/case-c5fdc6640404c3d6440e/0a1e23b73360498558d8c1cb5e3a1aee633e3dc01040ac0d7d88000aa51581e6.json) · 结论：diagnosis, recommendation:2, recommendation:4
  卡片版本：`0a1e23b73360498558d8c1cb5e3a1aee633e3dc01040ac0d7d88000aa51581e6`
