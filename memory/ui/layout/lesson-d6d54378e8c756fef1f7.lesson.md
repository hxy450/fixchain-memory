# 同一组件的内距来自两处时合成一次写：后写的 .padding(n) 覆盖前面的分边值

ID：`lesson-d6d54378e8c756fef1f7` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，把背景 drawable 自带内距与布局内距一起落到 ArkUI 修饰链时

## 适用情境

源控件的内距有两处来源（背景 drawable 的 padding 与布局里的 padding 或内层子视图内距），目标准备在同一组件上写两次 .padding。

## 原因

ArkUI 属性后设覆盖前值、不累加；第二个 .padding(n) 把四边都改成 n，先写的分边内距整个丢失。

## 做法

1. 先定源端实际生效的内距分属哪个节点（同一个 View 上，背景 drawable 自带的 padding 与布局、style 里的 android:padding 系列不相加：写了的边用布局值，没写的边沿用 drawable 的值；代码里换带 padding 的背景与调 setPadding，按执行先后、后者生效；换背景时四边换成 drawable 的值，只有布局用 paddingStart/paddingEnd 写的左右内距在应用开了 supportsRtl 时仍保留）：分属背景层与内容层的，目标分外层、内层两个节点写；落在同一节点的合成一次 .padding({ left, right, top, bottom })。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-bfe3c4de35103b71c907](../../../store/cases/case-bfe3c4de35103b71c907/b2ec0a816d44001d520115dedf9dbf7aaa765b6b4f4bbc359343baf7df51770d.json) · 结论：recommendation:2
  卡片版本：`b2ec0a816d44001d520115dedf9dbf7aaa765b6b4f4bbc359343baf7df51770d`
