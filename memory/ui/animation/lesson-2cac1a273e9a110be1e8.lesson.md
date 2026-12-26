# 源端 wrap_content 容器要做收起/展开高度动画：数值高度只在动画期间用，展开态保持 'auto'

ID：`lesson-2cac1a273e9a110be1e8` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，为需要收起/展开高度动画、而静止时按内容定高的卡片决定 height 写法时

## 适用情境

源容器 layout_height 是 wrap_content、内容行数随数据变化，另有 MotionLayout 等动画把高度收到 0；目标准备用 onAreaChange 量高度，再作为数值喂给同一组件的 .height()。

## 原因

组件高度一旦写成数值，它自己的 onAreaChange 只能读回这个固定值；量到第一个值后内容再变，高度不再更新，下方布局也不跟着移动。

## 做法

1. 展开静止态在承载高度的 Column 或 Row 上写 .height('auto') 或一直不写 height；承载高度的是 RelativeContainer 或主轴为纵向的 Flex 时要写 .height('auto')，不能靠不写（不写时 RelativeContainer 按 100%、纵向 Flex 默认撑满父容器；RelativeContainer 的 'auto' 自 API 11 起，子组件在垂直方向以容器为锚点时 'auto' 不生效，这类锚点要先换掉）。文档写明 height 的 'auto' 按子组件定高的只是这几种容器，Scroll 不在其中；同一组件要在数值和按内容之间切换时，按内容那一支写 'auto'，不写 undefined（参数为 undefined 时设置不生效），数值高度只给动画用：动画开始前固定为实测值，动画结束仍是展开态时改回 'auto'。
2. 实测高度另存普通字段，只在组件没被固定高度时由 onAreaChange 更新，不把量到的值无条件当作同一组件自己的 height。

## 可选检查

- 展开态下让卡片内容换一次行数，确认下方内容跟着移动；只看首屏截图发现不了

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-d0ab485eecfacee7e4e5](../../../store/cases/case-d0ab485eecfacee7e4e5/d7f879424bcbddd3ddac03abcbf2dd707ac33aa0781d6a86de56f3644f11afb6.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`d7f879424bcbddd3ddac03abcbf2dd707ac33aa0781d6a86de56f3644f11afb6`
