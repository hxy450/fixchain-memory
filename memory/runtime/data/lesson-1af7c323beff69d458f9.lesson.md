# 源用 Android Patterns 加 String.matches 校验原文时，逐段移植平台表达式和全串语义

ID：`lesson-1af7c323beff69d458f9` · 版本：2

[本主题](index.md)

## 何时使用

源校验后传出同一个原始文本，如 input.matches(Patterns.WEB_URL.pattern())，目标写了近似域名正则、仅找子串或额外 trim。

## 适用情境

用于以 Android 公共 Patterns 常量作为接口或表单校验的路径。校验表达式和调用方式一起迁移。

## 例外与边界

- 源用 Matcher.find 或专用 AUTOLINK_WEB_URL 提取子串时，保持那套表达式和搜索语义。源已有预处理时在源规定的时点保留。

## 原因

平台表达式限制协议、主机和路径多个分支。近似式和额外预处理会改变可接受输入，导致带端口的 IP 地址被拒或本应报错的带空白输入被接受。

## 做法

1. 从源端有效系统版本展开实际 Patterns 常量及所引用的子表达式，按分组翻译并保留 String.matches 的全串匹配。可用非全局目标正则在原输入上取匹配，要求起点为 0 且整个输入被覆盖。
2. WEB_URL 保留可选协议、随协议的 userinfo、域名与 IPv4 分支、端口和路径查询。将局部协议大小写等价展开，按原 Unicode 范围及排除项转换 Java 字符类，再保留该调用原有边界，避免增加裸 localhost、IPv6 或自定端口范围。EMAIL_ADDRESS 使用自己的本地部分和域匹配规则。
3. 源对原文校验并传递时用同一个原字符串完成两步。整合前离线对照每个受改分组，按实际会判错的输入记未解决差异。

## 可选检查

- 对 WEB_URL 至少复算带 TLD 域名、IPv4 带端口、无协议、裸 localhost、IDN/Punycode、userinfo 和首尾空白或换行。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-53fd6cc643582558ba6d](../../../store/cases/case-53fd6cc643582558ba6d/e085382b416f5dc8b20dcecc0bede224bb1df5873e210db40f105433387edcd8.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`e085382b416f5dc8b20dcecc0bede224bb1df5873e210db40f105433387edcd8`
- [case-6582e6c5e66cee6e4cc9](../../../store/cases/case-6582e6c5e66cee6e4cc9/9d68365c03023692c19a9bc475b1fd5ea85471ed54a31739edad54aa327b141d.json) · 结论：diagnosis, recommendation:4
  卡片版本：`9d68365c03023692c19a9bc475b1fd5ea85471ed54a31739edad54aa327b141d`
