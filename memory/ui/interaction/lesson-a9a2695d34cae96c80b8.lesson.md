# onClick 与长按手势同挂一个组件时，长按成功不再回调点击：不加忽略点击标志

ID：`lesson-a9a2695d34cae96c80b8` · 版本：2

[本主题](index.md)

## 何时使用

界面实现与审查阶段，把同时带点击与长按回调的控件转成 onClick 加长按手势时

## 适用情境

源端同一控件既有点击回调又有返回 true 的 setOnLongClickListener；目标在同一组件上写 onClick 和 .gesture(LongPressGesture(...))，写者担心长按松手后还会触发一次点击。

## 例外与边界

- 两个手势用 parallelGesture 绑定成并行时不在此列

## 原因

不存在并行手势时，一个手势成功后本次操作里其他手势不再有成功机会（OpenHarmony 手势交互指南“手势响应规则”），长按后没有补发的点击；为它预置的“忽略下一次点击”标志一直留着，吃掉用户下一次真实点击。

## 做法

1. 直接写 onClick 加 .gesture(LongPressGesture().onAction(...))，onClick 里只放原点击动作，不加“忽略下一次点击”的标志。组件本身可拖出（如 Image，draggable 自 API 11 起默认 true）时，默认 500ms 的长按会输给拖拽：另设 .draggable(false)，或把 LongPressGesture 的 duration 设成小于 500（安卓长按时长取系统设置，AOSP 出厂值 400ms，Android 7.0 及以前 500ms）。
2. 代码里出现“某事件里置位、等下一次点击才清掉”的抑制标志时，按“长按后松手，再正常点一次”走一遍；清标志的点击不是由同一次按压产生的，就判为缺陷删掉，不以“再点一次就好”放过。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-ca9121337640c3459925](../../../store/cases/case-ca9121337640c3459925/f7cb5020841b1efd420977281f9fc0a477e690307309355f09eecb75d68d2c85.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`f7cb5020841b1efd420977281f9fc0a477e690307309355f09eecb75d68d2c85`
