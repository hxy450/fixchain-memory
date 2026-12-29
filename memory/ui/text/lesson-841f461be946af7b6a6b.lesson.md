# 用 Intl 生成 12 小时制时刻文本上屏时，把 U+202F 换成 U+00A0

ID：`lesson-841f461be946af7b6a6b` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，把平台本地化格式器生成的 12 小时制时刻字符串放进界面文本时

## 适用情境

源端用 DateTimeFormatter.ofLocalizedTime(FormatStyle.SHORT) 一类本地化时刻格式显示 12 小时制时刻（en-US 下时间与 AM/PM 之间，Android 14 起系统 ICU 数据里是 U+202F、Android 7.0 到 13 是普通空格，两种在安卓上都显示出间隔），目标用 Intl.DateTimeFormat 生成同一字符串并以默认字体的 Text 显示。

## 原因

U+202F 在鸿蒙默认字体下没有可见间隔（API 23 模拟器、en-US 实测），时间与上午下午标记挤在一起。

## 做法

1. 在显示层写 .replace(/\u202f/g, '\u00a0')：U+00A0 既有间隔又不在此换行；有多个显示面时放进共享的时刻显示函数。只改显示文本。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-ad5de477011f86730b70](../../../store/cases/case-ad5de477011f86730b70/7653968142cdd736a0c092c8b173b425f6ce5d7f7c2666aa9941d646f9ef44bf.json) · 结论：diagnosis, recommendation:1
  卡片版本：`7653968142cdd736a0c092c8b173b425f6ce5d7f7c2666aa9941d646f9ef44bf`
