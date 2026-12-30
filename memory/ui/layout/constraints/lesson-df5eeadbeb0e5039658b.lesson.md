# 源行内文字相对整行居中、图标靠起始叠放时：文字占满整行对称留白，不在图标右侧剩余宽度里居中

ID：`lesson-df5eeadbeb0e5039658b` · 版本：1

[本主题](index.md)

## 何时使用

界面实现阶段，编写图标加文字的菜单行、选项行，确定文字对齐与图标摆放方式时

## 适用情境

item 布局里文字 gravity=center 且起止两侧相对整行对称约束（不是约束在图标末端之后），图标靠起始放在同一行内；适配器代码可能给带图标的行另设对称的左右边距。目标准备用 Row 放图标加 layoutWeight(1) 的 Text。

## 例外与边界

- 源端文字的起边约束在图标末端（只在剩余宽度里居中）或文字起始对齐时，按 Row 加 layoutWeight(1) 写
- 源控件是带 app:icon 的 MaterialButton 时按其库内排法处理，不套本条

## 原因

layoutWeight 的剩余区从图标之后开始，居中点比整行中心偏向末端约半个图标占位。

## 做法

1. 文字占满整行并在左右写相等的 padding 后 textAlign(TextAlign.Center)，图标用 Stack 或 RelativeContainer 靠起始叠放，不进入文字的主轴分配；左右边距取源布局及适配器代码给该类行设的值。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-2bf39e3fe40a3c3fc4fc](../../../../store/cases/case-2bf39e3fe40a3c3fc4fc/a10952e32815b9b6ebc6858ecd72166d50ac1d369b15d23cae8332524f2a744a.json) · 结论：recommendation:3
  卡片版本：`a10952e32815b9b6ebc6858ecd72166d50ac1d369b15d23cae8332524f2a744a`
- [case-5527cd2351af0799ed4b](../../../../store/cases/case-5527cd2351af0799ed4b/0f53c56f995a6df6ee73d8f0768f65019afbb68d1c4f0f48d02e6acba6d69488.json) · 结论：diagnosis, recommendation:2
  卡片版本：`0f53c56f995a6df6ee73d8f0768f65019afbb68d1c4f0f48d02e6acba6d69488`
