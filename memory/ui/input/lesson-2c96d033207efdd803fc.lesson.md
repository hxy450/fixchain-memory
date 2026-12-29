# ArkUI Slider 复刻粗轨道配窄手柄时，blockSize 短边会压细轨道：轨道大于手柄短边就自绘外观

ID：`lesson-2c96d033207efdd803fc` · 版本：3

[本主题](index.md)

## 何时使用

界面实现阶段，用 ArkUI Slider 同时设置 trackThickness 与 blockSize 复刻源端滑块外观时

## 适用情境

源端是 Material Slider 一类滑块，轨道（例：8dp、16dp）比手柄窄边大（例：宽 4dp 的竖条手柄）；目标打算把 trackThickness 设大、blockSize 设成窄长方形。

## 原因

ArkUI 的 blockSize 宽高不等时按较小值作滑块尺寸，trackThickness 不独立生效；例：设备实测 4vp 宽竖条手柄下设为 16vp 的轨道仍是细线，声明文件与编译看不出两者的约束。

## 做法

1. 源端轨道厚度大于手柄短边时，不靠 trackThickness 加窄长 blockSize 拼外观：系统 Slider 设为透明只接手势，轨道与手柄按源端尺寸自绘，自绘手柄的取值位置与系统手势区对齐。
2. 目标控件的视觉尺寸由两个以上属性共同决定、声明和 OpenHarmony 组件参考都没写清它们的关系且没有设备时，在交回里列为未验证项并写明是哪两个属性相互制约，不在注释里写成已实现的数值。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-ddb8ccae2d869588ff83](../../../store/cases/case-ddb8ccae2d869588ff83/b42de5ddb4b6d3c212ff1a0613a17ed0fb2fc46065cfca50c063ef27727bb3f7.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`b42de5ddb4b6d3c212ff1a0613a17ed0fb2fc46065cfca50c063ef27727bb3f7`
