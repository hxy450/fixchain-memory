# 源端控件 enabled 随运行态关闭时，目标写 .enabled(条件) 并在回调入口守卫：只降透明度不算禁用

ID：`lesson-e5ef1c407ae16b15c3a8` · 版本：3

[本主题](index.md)

## 何时使用

界面实现阶段，把源端卡片里的单选、开关、滑杆、下拉或可点击行转成 ArkUI，并决定它们在运行中、加载中是否可操作时

## 适用情境

源端父级把 isStreaming 一类运行态传入子卡，子卡把 enabled = isStreaming.not() 传给 selectable/RadioButton、toggleable/Switch、Slider 或可点击行；服务端在该状态下忽略这些设置变更；目标准备用 ArkUI Radio、Toggle、Slider 或带 onClick 的行实现同一设置。

## 例外与边界

- 源端禁用态只靠代码换背景、文字色固定（没有 state_enabled 选择器）时，不用 .enabled(false)，改用回调判态或 hitTestBehavior 拦截（HitTestMode.None 只让该组件自身不响应触摸，子组件照常响应；要连子组件一起拦用 HitTestMode.BLOCK_DESCENDANTS，API 20 起；这两种都不挡祖先节点，外层容器挂的点击照样会被触发；hitTestBehavior 影响的事件里没有按键和焦点事件，键盘操作仍要靠回调判态挡住）

## 原因

opacity 只改外观，控件仍响应点击与拨动，onChange 照样写回设置；服务端又在运行中忽略这类变更，界面显示的新值与实际生效值就不一致。同一张卡里各控件的 enabled 来源相同，只给其中几个加门控时，漏掉的控件看上去变暗却仍可操作。

## 做法

1. 父级把运行态传入子卡时，打开子卡源码列出把它用于 enabled 的每个控件（单选、开关、滑杆、下拉、可点击行），逐个落实，不只按规格的交互描述实现。
2. 源端 enabled 为假时，在同一 ArkUI 控件上写 .enabled(!isStreaming) 承接不可操作，并在 onChange/onClick 入口再判态返回；只写 opacity 不算禁用。禁用外观按源端：源端显式给了禁用色或透明度时照写，目标默认禁用透明度与源值不同时不依赖它。
3. 补齐一张卡的多个控件后逐项对照源端的 enabled 来源，确认每个都有门控再提交。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-0adaed4ae9609b201f89](../../../store/cases/case-0adaed4ae9609b201f89/e0b120859b54ffbc44950b0a39e96a397197c43d06361cc3e02e1f388d125224.json) · 结论：diagnosis, recommendation:1
  卡片版本：`e0b120859b54ffbc44950b0a39e96a397197c43d06361cc3e02e1f388d125224`
- [case-0ba66064ab70ff84bd10](../../../store/cases/case-0ba66064ab70ff84bd10/73979ff8cffb39ee2c41a84004db86e19aa8f931be484b0c84ceaa25963c4304.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`73979ff8cffb39ee2c41a84004db86e19aa8f931be484b0c84ceaa25963c4304`
