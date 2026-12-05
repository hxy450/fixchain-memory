# 源端 weight 份额装不下定尺寸可点控件时，目标控件区按自身高度布局、可伸缩内容取 layoutWeight，避免按钮越出父命中区

ID：`lesson-6b93cbf7a5db5b237aa8` · 版本：1

[本主题](index.md)

## 何时使用

界面实现阶段，把 Compose Column/Row 中带 Modifier.weight、内含固定尺寸按钮或滑条的区段转换为 ArkUI layoutWeight 布局时

## 适用情境

源端同一容器里封面等内容与控制区各按 weight 分份额，控制区内按钮、进度条为固定 dp 尺寸；当前窗口下份额小于子项高度与间距之和（源端运行时控件实绘尺寸小于声明值或相互压叠是信号）；目标准备照搬权重并保留子项固定尺寸。

## 原因

Compose 的 weight 给子项传入有上限的尺寸约束，size 修饰符的子项被压进份额，仍在父容器内可点；ArkUI 的 layoutWeight 只决定该容器自身的尺寸，固定尺寸子项按原尺寸排出并越出容器，越出部分不在父组件的命中范围内，按钮看得见却点不到。

## 做法

1. 照搬权重前把份额内定尺寸子项与间距加总，和份额在当前窗口的实际高度比较；装不下时让含可点控件的区段按自身高度参与布局（去掉其 layoutWeight），把封面图等可伸缩内容设为 layoutWeight 吸收剩余空间。

## 可选检查

- 布局 dump 核对每个可点控件的中心点落在各级祖先的边界内；同组件其他布局模式里同样的权重区一并核对

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-1ad458099279ccdd69dd](../../../../store/cases/case-1ad458099279ccdd69dd/628f0fe47660846d47becd70a23171cfd1561013de4d75a102d66aa8c18e60fa.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`628f0fe47660846d47becd70a23171cfd1561013de4d75a102d66aa8c18e60fa`
