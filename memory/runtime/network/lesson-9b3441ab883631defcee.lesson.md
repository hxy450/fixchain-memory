# Java MessageDigest 可接空输入而目标 Md.update 用 DataBlob 时，保留空消息摘要

ID：`lesson-9b3441ab883631defcee` · 版本：1

[本主题](index.md)

## 何时使用

源直接对可能为空的文本或文件做 MessageDigest.digest，目标无条件把转换出的字节数组交给 cryptoFramework Md.update，空内容导致生成摘要失败。

## 适用情境

用于 SHA-256 等确定性消息摘要输入。缓存键的 UTF-8、摘要算法和输出编码都沿源合同。

## 例外与边界

- 源跳过空值或空值是非法输入时保留该门禁。目标同一运行版本已验证无 update 的空消息 digest 正确时可按该路径生成。

## 原因

空消息也有确定的摘要。目标若把零长输入当作一次 update，调用可能被拒绝，使空文本或空文件无法形成既定缓存键。

## 做法

1. 遇到参考实现直接 digest 且目标每次 update 时，按编码后的字节数判断空输入。SHA-256 空消息且输出是小写十六进制时返回 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855。其它算法或输出编码按原值计算或编码，使用同运行时已验证的空消息路径。
2. 非空输入按源编码，以 API 9 起的 createMd 和 Md.update/Md.digest 计算，每个 update 只送本次实际非空字节，最后完成一次 digest 并按源格式输出。 API 12 起的同步实现可在同一位置使用 updateSync 与 digestSync。

## 可选检查

- 分别核空文本、空文件、正常输入和结束时读到零字节的分块输入。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-02b09ca8c5fcae827ebd](../../../store/cases/case-02b09ca8c5fcae827ebd/032f286c325932d0ca0005749aa6085360442e75a0328b49ec451c7cc8645020.json) · 结论：diagnosis, recommendation:3
  卡片版本：`032f286c325932d0ca0005749aa6085360442e75a0328b49ec451c7cc8645020`
