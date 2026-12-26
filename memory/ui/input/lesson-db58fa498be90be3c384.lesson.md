# 连接样式 MaterialButtonToggleGroup 迁自绘行时，外框画在组容器、各段只画分隔线，逐段逐态取色

ID：`lesson-db58fa498be90be3c384` · 版本：3

[本主题](index.md)

## 何时使用

界面实现阶段，把 MaterialButtonToggleGroup 写成 ArkUI 自定义行，确定段宽、描边、图标尺寸和选中/未选颜色时

## 适用情境

源布局是 spacing=0、组级 shapeAppearance 圆角的单选按钮组，段内为描边按钮（可能只有 app:icon），部分段按 layout_weight 均分、部分 wrap_content；样式没写 iconSize 和未选前景色。

## 原因

每段各画完整边框再靠父级圆角裁剪，两端描边被裁、段间线叠成双倍。段宽、图标尺寸和两态前景色由按钮样式链与主题决定，按习惯值或借名称相近的颜色角色填写会整条走样。

## 做法

1. 外框连同组圆角画在容器上（border 带 radius），各段只画分隔侧的一条线。
2. 无权重的 wrap_content 段宽从布局与按钮样式链的左右内边距、inset、图标尺寸与 iconPadding 推出（有文字再加文字宽；不小于样式链给的 minWidth；描边画在背景里、不另加宽）或对原版量，不填没有来源的数；图标尺寸先查布局与样式链的 iconSize：设了就用它、不照 drawable 固有尺寸；整条链和布局都没设时库按 drawable 固有尺寸画，画出来仍对照原版画面量。
3. 前景色逐段逐态定：某个按钮写的 app:iconTint 只作用于它，其余段按库的可勾选状态色或原版画面取。
4. 主题没覆写的 Material 角色色（如 colorOnSecondaryContainer）在主题对象里补这一角色，按库默认分浅深与动态色取值（material 1.13.0 起，colorOnPrimaryContainer、colorOnSecondaryContainer、colorOnTertiaryContainer、colorOnErrorContainer 这四个角色的浅色静态默认值在 Android API 35 起与 API 34 及以下不同，按要对齐的系统版本取），不用 colorOnSecondary 一类名称相近的角色顶替。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-194a8f281e2ea165da2c](../../../store/cases/case-194a8f281e2ea165da2c/4e9d1ce4e7aa45e3b264e22348b6c3adf7a204641805c29a031971733c222262.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`4e9d1ce4e7aa45e3b264e22348b6c3adf7a204641805c29a031971733c222262`
