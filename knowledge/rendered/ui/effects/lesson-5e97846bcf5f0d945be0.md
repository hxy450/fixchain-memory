# 用 linearGradient 自绘高光或遮罩、源端给的是透明度参数时：alpha 写进颜色串，色标第二项只放位置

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 com.facebook.shimmer:shimmer 0.5.0（字节码）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕shimmer 0.5.0 的 shimmer_highlight_alpha、shimmer_base_alpha 夹到 0..1 后按 (int)(值×255) 写进高光色、底色的 alpha 字节，RGB 不变（0.15 得 0x26）
- 〔适用情境〕shimmer 0.5.0 布局和代码都没设颜色和透明度时，高光色是 0xFFFFFFFF（不透明白），底色是 0x4CFFFFFF（白，alpha 约 0.3）
- 〔原因 / 做法第 1 步〕linearGradient 的 colors 是 Array<[ResourceColor, number]>，第二项是色标位置，取 0..1：小于 0 按 0、大于 1 按 1；后一项小于前一项时按前一项的值处理；颜色不符合 ResourceColor 格式的那一项被跳过；colors 缺省为 []、没有渐变
- 〔做法第 1 步〕字符串颜色接受 '#RRGGBB'、'rgb(r, g, b)'、'rgba(r, g, b, a)'（a 为 0..1）和 '#AARRGGBB'（alpha 在最前）
- 〔做法第 1 步〕number 型颜色按数值大小判断是 rgb 还是 argb：0x00ffffff 会按 rgb 解析，即不透明白而不是全透明白
- 〔做法第 1 步〕linearGradient(value: LinearGradientOptions) 的方向缺省为从上到下（angle 默认 180、direction 默认 GradientDirection.Bottom）；angle 以度计，0 为从下往上、顺时针为正，设了 angle 时 direction 不生效
- 〔做法第 2 步〕颜色渐变是组件内容，绘制在背景上方；同一组件只能有一种渐变，后调用的渐变方法覆盖先前的
