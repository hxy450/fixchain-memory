# 源端 ACTION_SEND 加 createChooser 分享改用 systemShare 拉起系统分享面板，不用 sendData 隐式 Want

ID：`lesson-083fc5371b28ddbd6b0a` · 版本：2

[本主题](index.md)

## 何时使用

功能实现阶段，把源端分享按钮或“系统分享面板”占位接成鸿蒙分享能力时

## 适用情境

源端用 Intent(ACTION_SEND) 设 type 为 text/plain、EXTRA_TEXT 为 URL 或文本，再经 Intent.createChooser 打开系统选择器；目标 ArkTS 页面的按钮回调需要拉起系统分享面板。

## 例外与边界

- 源端是应用内自绘的分享面板（逐渠道按钮）时按应用内弹层迁移，不以系统分享面板替代

## 原因

ohos.want.action.sendData 隐式 Want 交给 startAbility 只是请求某个声明了该动作的 Ability，不会弹出系统分享面板；没有匹配方或被拒时走 catch，错误提示掩盖了面板从未出现，编译与静态检查都能通过。

## 做法

1. 用 ShareKit：new systemShare.SharedData({ utd, content }) 构造数据（链接用 HYPERLINK 类型，纯文本用 PLAIN_TEXT 类型），再 new systemShare.ShareController(data).show(context, options) 拉起面板；写前在 SDK 的 @hms.collaboration.systemShare.d.ts 核对 SharedRecord 字段与 utd 取值，失败分支用源端的分享失败文案。
2. 接这类占位前读占位指向的源端分享实现，确认分享的是文本、链接还是文件 URI；把拉起系统界面的调用列入真机探测，或做一次最小真机点击。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-3d2f90e9e91a0d6dbf69](../../../store/cases/case-3d2f90e9e91a0d6dbf69/217db2fb5e199ed975775c731fdaeb5990cbc3be13b5a6813687b5db965fa088.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`217db2fb5e199ed975775c731fdaeb5990cbc3be13b5a6813687b5db965fa088`
