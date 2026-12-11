# 源启动器使用 adaptive-icon 时，按中央蒙版视口重排应用与入口的等大分层图

ID：`lesson-894f12abde21f6f1011a` · 版本：3

[本主题](index.md)

## 何时使用

实际 Android 启动器资源是 adaptive-icon，目标 app.icon 或桌面 UIAbility.icon 用分层描述，但前景直接复制 108dp 全层，或用小块纯色 PNG 作为不同尺寸的背景。 分层前景取自 legacy 已合成启动图，叠上另一层背景时也命中。

## 适用情境

用于手机、折叠屏和平板的 Stage 应用及实际桌面入口按 1024×1024px 双层 PNG 规范制作。各引用使用其实际图标资源，单独入口图沿用自身源图。

## 例外与边界

- 源已给出可见视口成品或等效目标分层资源时，以它为输入，避免重复裁掉边缘。静态快捷方式与简易启动窗使用各自的显示规格。
- 源自适应图标只在 API 26 及以上的资源变体生效时，只对该图层使用这套裁剪。

## 原因

Android 的 108dp 图层带为蒙版和动效留出的边缘。把整层拉到目标画布会缩小标志占比，目标系统蒙版还会对实际资源再裁切。

## 做法

1. 从生效的 application 和桌面入口图标解析 adaptive-icon 前景、背景与对应密度。对仍含 18dp 外边缘的标准 108dp 全层，在中心取 72×72dp 方形视口，像素边长为原层的 2/3。前景和绘制型背景共用视口，纯色背景保留有效原色。 源同一名字同时有 legacy 合成图和生效的 adaptive-icon XML 时，分别解出 XML 实际 foreground 与 background，保持图层透明关系。前景为矢量时按其 viewport 和实际 108dp 图层适配后渲染，再取有效视口。
2. 把裁取的两层等比输出为各 1024×1024px 的正方形 PNG，保留前景透明像素，背景保持不透明。纯色背景也铺满同尺寸。方形输出交给目标系统做蒙版。
3. 用 layered_image.json 的 layered-image.foreground 和 background 分别引用实际 $media 图层。更新实际 app.icon 和入口 abilities[].icon 的引用，两个槽位指向同一源图时复用等效资源，独立图标分别保留。

## 可选检查

- 自己写脚本批量核两层尺寸、背景透明像素及前景包围盒，只看失败项。对实际桌面入口核标志占视口比例，区分目标蒙版和资源边缘。

来源支持：3 张卡 · 已知 2 次迁移（部分未记录） · 已知 2 个应用（部分未记录）

## 来源（按需复核）

- [case-4f7163b95249e9ede2ca](../../../store/cases/case-4f7163b95249e9ede2ca/8d4d0d18e9bd68c6ddc5554130ad97c38ea483d147b5bdff45d24a790e1ea78f.json) · 结论：diagnosis, recommendation:3
  卡片版本：`8d4d0d18e9bd68c6ddc5554130ad97c38ea483d147b5bdff45d24a790e1ea78f`
- [case-6f5f2cf84cd0ea025486](../../../store/cases/case-6f5f2cf84cd0ea025486/9cb785a9bceb761f35534bc6b2b0800c5b144a244a5184e27cc4e374ef257f21.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`9cb785a9bceb761f35534bc6b2b0800c5b144a244a5184e27cc4e374ef257f21`
- [case-d78a91fb9dfa366ec2ee](../../../store/cases/case-d78a91fb9dfa366ec2ee/12955eb675ab13f15684178d89c24e3fb02928492792473241c1bd166bde2d3e.json) · 结论：diagnosis, recommendation:5
  卡片版本：`12955eb675ab13f15684178d89c24e3fb02928492792473241c1bd166bde2d3e`
