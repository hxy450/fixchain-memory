# 安卓文件大小单位改用 intl.NumberFormat 单位格式时，英文千字节显示 KB，须归一回 kB

ID：`lesson-b6edf08067ebde24b154` · 版本：2

[本主题](index.md)

## 何时使用

实现或复核阶段，把 Formatter.formatFileSize、formatShortFileSize 这类平台本地化单位名改由目标系统 intl.NumberFormat 输出时

## 适用情境

源端单位名由安卓系统按语言给出（Android 8.1 和 14 及以上取 ICU 数据，9–13 与 8.0 及更早取框架字符串资源；英文自 8.0 起为 kB，7.x 及更早为 KB 且按 1024 进位）；目标自写换算，准备用 intl.NumberFormat 的 style:'unit'（kilobyte 等）输出单位名。

## 原因

同是 ICU 短格式也不保证字符一致：鸿蒙模拟器英文环境实测 kilobyte 短格式为 'KB'，安卓为 'kB'。

## 做法

1. 保留系统本地化结果（其他语言的译名照用），源端按 Android 14 及以上对照时，把日语以外结果里的 'KB' 替换为 'kB'（按 Android 9–13 或 8.0 及更早对照时单位名取框架资源 kilobyteShort：9–13 里德、日、韩、波兰、葡萄牙语（pt-PT 除外）、繁体中文（台湾）等本身就是 'KB'，7.x 及更早连英文也是 'KB'，按该语言的框架资源值决定换不换）；取不到本地化结果时的固定回退也写 'kB'。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-c932fa269a4ab4713ffa](../../../store/cases/case-c932fa269a4ab4713ffa/886f96b208a565a3ce1836ce33e78d45e184acd239ef7a2990e5043ce7f8f672.json) · 结论：diagnosis, recommendation:1
  卡片版本：`886f96b208a565a3ce1836ce33e78d45e184acd239ef7a2990e5043ce7f8f672`
