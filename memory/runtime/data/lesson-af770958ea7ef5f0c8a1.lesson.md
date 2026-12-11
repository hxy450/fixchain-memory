# ArkTS Buffer 转独立 Uint8Array 时，按逻辑长度复制完整字节范围

ID：`lesson-af770958ea7ef5f0c8a1` · 版本：1

[本主题](index.md)

## 何时使用

@kit.ArkTS 的 buffer.from 结果要给只接受 Uint8Array 的加密或序列化边界。目标照搬 Node 的 buffer/byteOffset/byteLength 视图公式，或将编译告警的 byteLength 仅换成 length。

## 适用情境

用于 Buffer 到独立字节数组，包括字符串解码所得、池化分配与直接分配的 Buffer。

## 例外与边界

- 输入已是符合边界要求的独立 Uint8Array 时直接传递。协议明确需要复用同一底层存储的场合按其共享契约单独处理。

## 原因

Buffer 的逻辑字节数与池偏移是不同信息，假设它们与返回的 ArrayBuffer 使用同一窗口可能造成越界或取错数据。

## 做法

1. 调用方需要独立字节时，令 const bytes = new Uint8Array(buf.length)，非空时用 buf.copy(bytes) 复制全部可见字节，再返回 bytes。
2. 只需一个已有区间时，按 Buffer 自身从零开始的有效字节范围确定起止，给出足够目标长度并用 copy(bytes, 0, start, end)。字符串编码和 Base64 等解码先按输入契约用 buffer.from(str, encoding)，再按要求复制或直接消费。

## 可选检查

- 对短字符串解码、非零池偏移、零长度及已知多字节样本逐字节比较目标内容，并在实际消费边界跑一次往返。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-c5fdc6640404c3d6440e](../../../store/cases/case-c5fdc6640404c3d6440e/0a1e23b73360498558d8c1cb5e3a1aee633e3dc01040ac0d7d88000aa51581e6.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`0a1e23b73360498558d8c1cb5e3a1aee633e3dc01040ac0d7d88000aa51581e6`
