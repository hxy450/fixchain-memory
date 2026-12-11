# Android Canvas 用默认 Paint 绘制整串文字时，给 ArkUI 画布逐串确定段落方向

ID：`lesson-c1c9941328182afdab1e` · 版本：1

[本主题](index.md)

## 何时使用

源 drawText 用默认 Paint 或重置后的 Paint，目标 fillText 或 strokeText 留 direction 为 inherit，或固定全局 LTR。RTL 系统语言下连回退的英文标点也换边，或 RTL 译文的位置与源不同。

## 适用情境

覆盖单串绘制和测量后再绘制的 ArkUI Canvas。段落基方向取字串自身的双向类型，控件与弹窗布局方向各自决定。

## 例外与边界

- 源显式指定 BIDI LTR/RTL 或已有等效排版时，保留源实际规则。强制全串忽略双向重排与指定段落基方向是不同模式，本做法只覆盖段落基方向。

## 原因

默认 Android Paint 会按字符串判断段落方向，找不到强类型则回落 LTR。ArkUI Canvas 未显式设方向时从组件继承，未配组件方向又会用系统文字方向。

## 做法

1. 看到默认或 reset 的 Paint 给 Canvas.drawText，且目标继承系统方向或强行固定为单一方向时，集中让每个调用按当前字符串设置 ctx.direction。
2. 按 Unicode Bidi 的段落首个强类型决定方向，L 取 ltr，R 或 AL 取 rtl，无强类型取 ltr。数字和一般标点不作为强类型，有隔离标记时按段落规则跳过隔离内容。把原字符串交给画布排字。
3. CanvasRenderer.direction 自 API 8 可写。每条文字写入从该串计算的方向，同串还要测宽时先设置方向并让测量和绘制共享原串及字体；textAlign 保留源的实际锚点。

## 可选检查

- 以 RTL 译文、纯数字和无对应资源而回落英文的 RTL 系统语言各核一串，查看句末标点和各锚点。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-e485c29b5b8cabfc9f01](../../../store/cases/case-e485c29b5b8cabfc9f01/a8e485f8e03e133b583406cbe9ebb22bb3f5d623076d62b99bab73fa82a762cb.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`a8e485f8e03e133b583406cbe9ebb22bb3f5d623076d62b99bab73fa82a762cb`
