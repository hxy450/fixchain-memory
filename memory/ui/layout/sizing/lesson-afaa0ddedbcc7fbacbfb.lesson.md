# 源端代码给 setMargins、setPadding 或 LayoutParams 传整数时按 px 写，不当 vp

ID：`lesson-afaa0ddedbcc7fbacbfb` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，把代码里动态设置的间距与尺寸落成 ArkUI 数值时

## 适用情境

源端适配器或视图代码调 setMargins、setPadding 或给 LayoutParams 赋整数，数值没有经过 dp 换算。

## 原因

这些接口按像素解释整数；ArkUI 裸数字是 vp，照抄会放大约一个屏幕密度倍数。

## 做法

1. 未经换算的整数写成 'Npx' 或经 px2vp；布局与资源里的 dp，以及代码里由 dp 换算、或用 getDimensionPixelSize 读 dp 资源得到的值，按原始 dp 数写（读以 px 定义的资源得到的是原像素值，按像素写）。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-6abdd269b17cfffd4465](../../../../store/cases/case-6abdd269b17cfffd4465/1df705a8490e72282f227a94fde44f26cd816db4ff4cbd8d44bdd2eb78bec070.json) · 结论：diagnosis, recommendation:3
  卡片版本：`1df705a8490e72282f227a94fde44f26cd816db4ff4cbd8d44bdd2eb78bec070`
