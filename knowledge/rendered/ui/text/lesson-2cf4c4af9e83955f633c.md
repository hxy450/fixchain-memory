# 源端居中或末端对齐的文本可能在空格处折行时，ArkUI Text 加 optimizeTrailingSpace(true)

## 何时使用

界面实现阶段，把 Android 居中或末端对齐、可能折成多行的文本迁成 ArkUI Text 时

## 适用情境

源端大字号或宽度有限的居中文本是用空格或连续空格拼接的长值（如经纬度坐标串），运行时会在空格处折行；目标只设了 textAlign。

## 原因

ArkUI 默认不去掉每行末尾的空格，折行处的空格参与对齐，各行偏移不一致；安卓上各行各自居中。

## 做法

1. 除 textAlign 外加 .optimizeTrailingSpace(true)（API 20 起）。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1 步〕TextAttribute.optimizeTrailingSpace(optimize: Optional<boolean>)：API 20 起，默认 false（不设或传 undefined 时不优化每行末尾空格）；设 true 后多行、单行、图文混排的每行行尾空格都被优化（TextAlign.Center、End 时效果明显），行首空格不在范围内
- 〔原因〕ArkUI Text 只设 textAlign(TextAlign.Center)、未设 optimizeTrailingSpace 时，含连续空格的长串在空格处折成两行，设备上两行没有对齐（安卓同一文本两行各自居中）
- 〔原因 / 适用情境〕安卓 Layout 按居中或末端对齐摆放一行时，行宽不计行尾空白（空格、制表符、U+1680、U+2000–U+200A（U+2007 除外）、U+205F、U+3000；不换行空格 U+00A0 照计）；全文最后一行、以及以换行符结束的行（换行符前的空白），行尾空白仍计入行宽
- 〔做法第 1 步〕ArkUI Text 的 textAlign 默认 TextAlign.Start（穿戴设备默认 Center）
- 〔做法第 1 步〕纯空格文本且 optimizeTrailingSpace 为 true 时，不允许同时设置文本背景色 backgroundColor、装饰线 decoration 和对齐 textAlign 三个属性；纯空格文本的修饰线、阴影、背景色跟随空格文本显示
- 〔做法第 1 步〕API 23 的 SDK 组件声明里只有 Text（TextAttribute）有 optimizeTrailingSpace，TextInput、TextArea、RichEditor 的属性里没有同名项
