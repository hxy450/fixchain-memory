# 用脚本从依赖库 values.xml 取样式属性时按 XML 元素与 parent 链解析，不按字符串切片

ID：`lesson-0d4ee1cdfa47e67fa514` · 版本：2

[本主题](index.md)

## 何时使用

规格提取或界面实现阶段，用脚本从 AAR 或合并 values.xml 里取样式的文字色、字号、尺寸时

## 适用情境

源布局控件只引用依赖库的 TextAppearance 或组件样式，属性要沿库样式父链取；准备用文本查找从大的 values.xml 里截出某个 style。

## 原因

库里大量样式是自闭合的 style 元素，从样式名查找到下一个结束标签再截取，会把后面样式的 item 记到它名下，解析结果看似有出处实则串了样式。

## 做法

1. 用 XML 解析器按 name 取 style 元素，沿 parent（没写 parent 时按名字的点号前缀，写成 parent="" 的没有父样式）逐级查到属性为止（values-v21 等限定目录里的同名 style 会整条换掉默认那份，parent 和 item 都可能不同：限定目录要一起查，按源端的运行配置（API 级别、深浅模式、屏幕尺寸）命中的那一份走；android: 开头的父样式到 Android SDK 平台资源里查），不用字符串 find 到下一个 </style> 切片。
2. 几个不同字阶解析出同一条与字阶无关的 textColor（如别的组件的 macro）时按解析串了样式处理。例：material 1.14.0-alpha05 的 TextAppearance.Material3.BodyMedium 父链上的文字色来自 AppCompat.Body1 的 ?android:textColorPrimary，LabelSmall 经 AppCompat.Caption 取 textColorSecondary；换版本按所依赖版本的父链取。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-8cfd3db19aeb2357ce1d](../../../store/cases/case-8cfd3db19aeb2357ce1d/2120614badc667c0bd79f6bc2b7374623f315f01e4a3aa60d826391810a2e5b7.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`2120614badc667c0bd79f6bc2b7374623f315f01e4a3aa60d826391810a2e5b7`
