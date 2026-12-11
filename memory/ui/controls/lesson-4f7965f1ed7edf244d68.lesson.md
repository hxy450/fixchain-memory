# 源 Compose FAB 按尺寸变体给图标槽和内容色时，分别还原按钮盒、图标盒和状态色

ID：`lesson-4f7965f1ed7edf244d68` · 版本：1

[本主题](index.md)

## 何时使用

源 LargeFloatingActionButton 的 Icon 使用 LargeIconSize，或普通与大号 FAB 按状态换容器色且 Icon 未覆写 tint，目标统一 24 图标、固定主色前景或给无 tint 媒体额外着色。

## 适用情境

用于 Compose Material3 FAB 的尺寸变体以及显式选用默认内容色的 Icon。独立的无 tint 完成图保留源画面。

## 例外与边界

- 应用自己指定容器尺寸、图标尺寸、内容色或 tint 时，取对应状态的有效值。使用 Android View 的 FAB 时按它的实际 style 解析。

## 原因

容器外盒、内容盒和 contentColor 各自取值，统一图标尺寸或用底色对应的品牌色作前景会令大号按钮失真或对比不足。

## 做法

1. 识别实际 FAB 变体、Icon 的 size 和是否拿到容器的默认内容色。源按 Material3 大号基线且明确用了 LargeIconSize=36dp 时，以 96vp 容器和 36vp 图标盒承载，普通基线容器为 56vp，图标仍取源实际尺寸。
2. 源传 primaryContainer 或 primary 且没有覆写 contentColor 或 Icon.tint 时，为同一状态分别绑定实际浅深色板的 primaryContainer/onPrimaryContainer 或 primary/onPrimary。自定义容器色按源实际 contentColorFor 回退或显式内容色取值。
3. 只有源绘制对图标施加 tint 时才给媒体加对应染色，源未染色的独立图像保留原色。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-036361d8949e7daf5247](../../../store/cases/case-036361d8949e7daf5247/c13fd2d3c873845a6b80e49b91ae8bf21a59ba21b8c781410440623289dcfa79.json) · 结论：diagnosis, recommendation:5
  卡片版本：`c13fd2d3c873845a6b80e49b91ae8bf21a59ba21b8c781410440623289dcfa79`
