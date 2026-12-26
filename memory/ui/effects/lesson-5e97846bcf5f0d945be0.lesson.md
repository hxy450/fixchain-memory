# 用 linearGradient 自绘高光或遮罩、源端给的是透明度参数时：alpha 写进颜色串，色标第二项只放位置

ID：`lesson-5e97846bcf5f0d945be0` · 版本：1

[本主题](index.md)

## 何时使用

组件与界面实现阶段，为自绘高光、遮罩、淡出效果填写 ArkUI linearGradient 的 colors 色标时

## 适用情境

源端效果给出的是颜色的透明度参数（如 ShimmerFrameLayout 的 highlight_alpha、base_alpha），目标用 linearGradient 的 colors 数组自绘；数组每项是一对值。

## 原因

colors 每项的第二项是色标位置不是透明度。把 alpha 填进去后，各色标都是不带透明度的颜色，效果层成了盖住内容的实色条。

## 做法

1. 每项写 [颜色, 位置]，位置取 0..1 且依次不减；源端 alpha 换算进颜色串 '#AARRGGBB'（如 0.15 的白为 '#26FFFFFF'，全透明白 '#00FFFFFF'），不放到第二项。
2. 复制公共组件里的渐变片段时照第 1 步重新核对色标，不把已有写法当作已验证。

## 可选检查

- 颜色全是 6 位色、第二项像源端透明度（首尾 0、中间小数）时，就是把透明度写成了位置。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-5852520944039c5bb1fa](../../../store/cases/case-5852520944039c5bb1fa/ca8f9c960c0ddd1d20ff9b06de5cd0f69c9ffaf771cef9d837abc0a1f79e9d74.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`ca8f9c960c0ddd1d20ff9b06de5cd0f69c9ffaf771cef9d837abc0a1f79e9d74`
