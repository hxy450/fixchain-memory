# 用 Intl 生成 12 小时制时刻文本上屏时，把 U+202F 换成 U+00A0

## 何时使用

界面实现阶段，把平台本地化格式器生成的 12 小时制时刻字符串放进界面文本时

## 适用情境

源端用 DateTimeFormatter.ofLocalizedTime(FormatStyle.SHORT) 一类本地化时刻格式显示 12 小时制时刻（en-US 下时间与 AM/PM 之间，Android 14 起系统 ICU 数据里是 U+202F、Android 7.0 到 13 是普通空格，两种在安卓上都显示出间隔），目标用 Intl.DateTimeFormat 生成同一字符串并以默认字体的 Text 显示。

## 原因

U+202F 在鸿蒙默认字体下没有可见间隔（API 23 模拟器、en-US 实测），时间与上午下午标记挤在一起。

## 做法

1. 在显示层写 .replace(/\u202f/g, '\u00a0')：U+00A0 既有间隔又不在此换行；有多个显示面时放进共享的时刻显示函数。只改显示文本。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 AOSP external/icu（android-7.0.0 至 14.0.0 各版末补丁标签、android15-release、android16-release）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕安卓系统 ICU 的 en 数据里，公历短时间格式在 Android 7.0 到 13（各版最后的补丁标签）是 h:mm a、中间是普通空格，Android 14 起是 h:mm 加 U+202F 再加 a；取到哪一种由运行设备的系统版本决定
- 〔适用情境〕安卓控件里的本地化时刻字符串带 U+202F 时，默认字体下时间与 AM/PM 之间照样显示出间隔
- 〔原因〕鸿蒙 API 23 模拟器、en-US 下，Intl.DateTimeFormat 生成的 12 小时制时刻在 AM/PM 前是 U+202F，应用内默认字体的 Text 里这个字符没有可见间隔
- 〔原因〕DevEco Studio 预览器附带的字体里（设备上的字体集可能不同），HarmonyOS Sans 不含 U+202F、含 U+00A0；U+202F 只在部分 Noto 字体里
- 〔做法第 1 步〕鸿蒙 @ohos.intl、@ohos.i18n 模块的本地化结果基于 CLDR 数据，格式随 CLDR 版本演进可能调整（文档记 API version 12 对应 CLDR 42），返回字符串里的具体字符和排列不保证跨版本固定
