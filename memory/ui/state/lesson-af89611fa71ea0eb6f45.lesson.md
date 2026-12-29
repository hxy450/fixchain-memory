# 在回调中设置的状态连同时机移植（含初始化赋值触发的首次回调），并补齐源控件自带的前置过滤

ID：`lesson-af89611fa71ea0eb6f45` · 版本：6

[本主题](index.md)

## 何时使用

界面实现阶段，把 Android 回调中的命令式状态（尾部按钮、进度、空态）和控件监听映射为 ArkUI 声明式条件与事件时

## 适用情境

源在搜索执行等回调里才设置尾部按钮与进度条；SearchView 只在去空白后非空时回调 onQueryTextSubmit，映射参考只给出监听名到事件名的对应。也包括源页面先注册表单数据变更监听（监听里控制工具栏按钮显隐），之后的初始化语句还对输入控件赋值、setter 同步回调监听。

## 例外与边界

- 补上的过滤只判断去掉首尾空白后是否为空；SearchView 交给 onQueryTextSubmit 的是输入框里的原文，不是去空白后的文本，目标过滤后仍把原文交给后续处理，源端监听里自己 trim 的才 trim。androidx.appcompat 的 SearchView 提交前同样有这道去空白判空。

## 原因

改写成仅由参数派生的静态条件会让元素提前出现；漏掉框架自带过滤、并在提前 return 时不复位加载标志，会无限转圈。

## 做法

1. 用只在该回调执行后才置位的状态门控条件渲染。由监听控制显隐或启用的按钮，初值不取 XML 或控件构造默认值：按源端初始化语句顺序走到底，监听注册之后的每条控件赋值（units、value、text、checked 等）追进 setter 看是否回调监听，会回调时首显状态就是监听对当时数据算出的结果（监听注册后一次回调都没有、代码也没直接设显隐时，才是 XML 或控件构造的默认值；有的 setter 值没变就不回调）；目标把赋值挪到监听注册之前时，在初始化末尾显式调用一次同一个刷新函数。
2. 映射控件监听前先核对 Android 控件的前置过滤（如空提交不回调）并在目标事件里补上；凡置了加载标志的路径，提前 return 时都复位。

来源支持：4 张卡 · 已知 3 次迁移（部分未记录） · 已知 3 个应用（部分未记录）

## 来源（按需复核）

- [case-6ec45cc55fc9ad703b06](../../../store/cases/case-6ec45cc55fc9ad703b06/be90dbe09ee23339353edfb8667794ed30c09141d3e3641d8378dc8fcda51921.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`be90dbe09ee23339353edfb8667794ed30c09141d3e3641d8378dc8fcda51921`
- [case-8045399beec95382a108](../../../store/cases/case-8045399beec95382a108/d2dc2f278b72762953fa4adae5e11e576d37b2176cd39ba607c21cf824aa53e5.json) · 结论：diagnosis, recommendation:1
  卡片版本：`d2dc2f278b72762953fa4adae5e11e576d37b2176cd39ba607c21cf824aa53e5`
- [case-aa81c21ff3eaca257ba4](../../../store/cases/case-aa81c21ff3eaca257ba4/aeb1850b20b499e3030d96ae3f3443119493ccbc32aabab9c93bfff05d7d161c.json) · 结论：diagnosis
  卡片版本：`aeb1850b20b499e3030d96ae3f3443119493ccbc32aabab9c93bfff05d7d161c`
- [case-f226842558d82e3f3ad9](../../../store/cases/case-f226842558d82e3f3ad9/408b43b3ae3bf845393b0d0f72b00008dd8f674607cca515bd16a6a6de08d56d.json) · 结论：recommendation:1, recommendation:2
  卡片版本：`408b43b3ae3bf845393b0d0f72b00008dd8f674607cca515bd16a6a6de08d56d`
