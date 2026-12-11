# 源渐变参与内容混合或控制边缘透明度时，按实得内容盒隔离合成

ID：`lesson-85ac8dfac98ae7dda959` · 版本：3

[本主题](index.md)

## 何时使用

源 drawWithContent 先画内容，再用带 BlendMode 的 Brush 叠色。目标 fillColor 只取首色、给独立兄弟写 PLUS/DARKEN + OFFSCREEN，或改 SRC_IN 后原样使用色标。 源内容边缘用 alpha 渐隐，目标 `.mask({ gradient })` 编译失败后直接删功能，或列表内把遮罩写为 height('100%') 令短项撑满视口时也适用。

## 适用情境

适用于依赖已绘制字形或同形底图的渐变混色，深浅和按压分支按各自源参数合成。 同时适用于源内容边缘淡出后露出实际底层像素的 alpha 遮罩。

## 例外与边界

- 普通单色着色沿用单色资源。API 11 以下用等效预合成层，只有各状态都可静态确定时才用预生成图。
- 源有意混合页面底图时将实际底图纳入目的画布。需要屏幕取样的背景或模糊效果保留独立层。
- 目的像素随背景、位置或交互动态变化，或源与目的透明度无法分离成字形覆盖时，使用组内逐像素混合，或预合成实际像素。

## 原因

PLUS 和 DARKEN 取已画目的色，SRC_IN 只利用目的 alpha。画错画布可能露出渐变矩形，只移植轮廓则会留下字形色差。 DST_IN 中渐变只贡献源 alpha。若遮罩参与无界布局，绘制补偿反过来改变内容高度，首项会被撑满或渐隐位置漂移。

## 做法

1. 辨认源绘制顺序、实际目的像素、字形覆盖和状态色组。API 11 起，把底图和同范围渐变按源顺序放进同形容器，用 blendMode(BlendMode.SRC_OVER, BlendApplyType.OFFSCREEN) 隔离。渐变层用 blendMode(源混合模式, BlendApplyType.FAST) 在组内合成。 源透明度淡出按第 5、6 步，原底图混色按第 2–4 步。
2. 原混合为 Plus 用 BlendMode.PLUS，Darken 用 BlendMode.DARKEN，保留原目的内容色。深浅各取对应主题资源，按压替换源指定的整组色标。只有与源混合无关的按压层才留在组外。
3. 若只需在字形内绘制、且笔画内部的目的颜色可由该状态的已知背景确定，先把原字形 tint 按自身 alpha 合到该背景，再按源逐通道混色。对不透明输入，Plus 为 min(255, glyph + gradient)，Darken 为 min(glyph, gradient)。用不透明 tint 的图像提供字形覆盖，渐变用 SRC_IN 留在组内。保留抗锯齿覆盖。
4. 预混时保持色标位置与亮暗资源。只有各段的混色在同一插值空间内可逐段表示时才把运算折进色标。Plus 中途触顶或 Darken 中途切换取值一侧时，补对应断点或改用逐像素表达。
5. 源只在边缘淡出时，在同一离屏 Stack 内先画实际内容、后叠线性 alpha 渐变。API 11 起叠层用 blendMode(BlendMode.DST_IN, BlendApplyType.FAST)，内容区为不透明，朝源边缘降到零 alpha，独立背景留在离屏组外。
6. List 行或裁剪预览由内容定高时，测未放入遮罩的实际预览盒，把遮罩外盒宽高绑定到测得尺寸，用原渐隐方向和范围设色标。编译无法接受 gradient mask 时接上合成方案，当前任务确受接口阻塞时补齐既有前向标记或登记遗留项，写明具体差异与关闭条件。

## 可选检查

- 分别核深浅与按压状态的笔画中心、轮廓和渐变相位，核独立按钮底盘及邻层未参与字形混色。
- 在列表内比较短预览与多行预览的行高、渐隐位置和背后的不同底色。

来源支持：4 张卡 · 3 次迁移 · 2 个应用

## 来源（按需复核）

- [case-0e3ff99e6b2aa8afcfff](../../../store/cases/case-0e3ff99e6b2aa8afcfff/6cbb8aeffae0346c1d3aa2f31db6aa4d5ad2cfe987e616ee60fc181d992f940e.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`6cbb8aeffae0346c1d3aa2f31db6aa4d5ad2cfe987e616ee60fc181d992f940e`
- [case-583c797930b89c0d4e63](../../../store/cases/case-583c797930b89c0d4e63/f5953e9f12a3bcae8f4a8ae23194b2301733b2226bbed362e363b07da33b903c.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`f5953e9f12a3bcae8f4a8ae23194b2301733b2226bbed362e363b07da33b903c`
- [case-bcc79fa7d3d15ef4a8b2](../../../store/cases/case-bcc79fa7d3d15ef4a8b2/e30fc67a72656c26df78d1cef5d67b912bde2f8ee301b7b3fc3f9cff5843baba.json) · 结论：diagnosis, recommendation:6
  卡片版本：`e30fc67a72656c26df78d1cef5d67b912bde2f8ee301b7b3fc3f9cff5843baba`
- [case-e74100d3adae9ecce3bf](../../../store/cases/case-e74100d3adae9ecce3bf/b4dc5b0fec999cdba91e2a5a560551f3b572d8c8d5eb8182e836ef7cbc1aad82.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`b4dc5b0fec999cdba91e2a5a560551f3b572d8c8d5eb8182e836ef7cbc1aad82`
