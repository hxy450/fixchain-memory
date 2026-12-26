# VectorDrawable 转 SVG 时 viewBox 取 viewport、width/height 取显示尺寸，vector 根的 android:tint（tintMode 为默认 src_in 时）按解析色烘焙到每个可见 path

ID：`lesson-4e306a66aba5f1d76fdf` · 版本：8

[本主题](index.md)

## 何时使用

资源迁移阶段，编写 VectorDrawable 到 SVG 的批量转换脚本时

## 适用情境

源 vector 的 android:width/height（dp 显示尺寸）与 viewportWidth/Height（路径坐标系）常不相等，部分 fillColor 引用主题属性；也有 vector 根写 android:tint（含框架 color state list，如 control_checkable_material），path 的 fillColor 却是字面色（如不透明黑），并带 fillAlpha=0 的动画用 path。也有占位插画一类多色 vector：背景、轮廓、剪影等 path 各引用不同的主题属性。

## 例外与边界

- 第 3 步的整体替换只在 vector 根没有另设 android:tintMode（按默认 src_in 混合）时成立；另设了 multiply、screen 等其他模式时，tint 是和原填色混合而不是替换，不能直接把 tint 色写进每个 path。tint 链里的主题属性（如 colorControlActivated、colorControlNormal）按应用实际使用的主题逐层解析，应用或其父主题覆盖过 colorAccent 等属性时取覆盖值，不直接套框架主题的默认。
- 烘焙进 SVG 的颜色是静态的：源端 tint 随深浅色或主题变化（如 colorControlNormal 取 textColorSecondary，明暗主题下不同）时，目标代码层已有的、引用随深浅色变化的颜色资源的 fillColor 要保留，不因 SVG 已烘焙就删掉或改成字面色。

## 原因

用同一字段同时填显示尺寸与 viewBox，路径坐标系与画布错配，图标只占画布一角或近乎空白；未解析的主题属性被写成 fill=none 后图形不可见。vector 根的 tint 按默认 SRC_IN 作用于全部 path，只在 fillColor 是 @ 或 ? 引用时才替换颜色的脚本会把字面填色原样写出，选中态图标变成黑色。多种主题色统一写成占位色后，一次 fillColor 还原不出来，铺满画布的背景 path 会让整图变成纯色块。

## 做法

1. 两组值分开传：viewBox 为 0 0 viewportWidth viewportHeight，width/height 取 dp 值。同一 vector 的 path 有两种以上要随主题取色的填色时，单个 SVG 加一次 fillColor 做不到，按第 2 步另做。
2. 主题属性无法解析时用可见默认色并在映射文档列出，由代码层 fillColor 按主题着色，不写 fill=none。fillColor 把整张 SVG 的填充换成同一种颜色，只适用于整图一种主题色；两种以上时（如铺满画布的背景 path 加剪影）生成矢量数据由 Canvas 逐 path 取主题色绘制，或按颜色拆成单色 SVG 分层叠放（各层用同一 viewBox 和显示尺寸；Stack 里后声明的层盖住先声明的层，层序保持源图的上下遮挡关系、铺满画布的背景层放最下，同色图形与别色图形交错遮挡时分成多层），并把可直接用的组件或文件写进映射文档；同一张整图叠几层各设 fillColor 只看得到最上层那一色。
3. vector 根有 android:tint 时，按 tint 链解析出的颜色替换每个可见 path 的填色（字面 fillColor 也替换），fillAlpha/strokeAlpha 为 0 的 path 保持透明；多态资源（checked/unchecked 等）按状态分别烘焙。
4. 页面阶段发现资源属转换器的同类缺陷时，回执写明系统性根因，安排全量审计或修正脚本后重跑，不只修当前页引用的文件。

## 可选检查

- 转换脚本自写或怀疑有比例异常时，按同名源 vector 全量比对 viewBox 与 viewport，抽样包含 width 与 viewport 不等的图标
- 写映射表前逐个读回输出 SVG 的 fill，与登记的解析色比对，不只抽查一两个文件

来源支持：3 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-cec44d314b1979a41843](../../../store/cases/case-cec44d314b1979a41843/7a340bed8344ecaffe0d04014ccde48659920d71a0dec24adb30b6ad71404e86.json) · 结论：diagnosis, recommendation:1, recommendation:5
  卡片版本：`7a340bed8344ecaffe0d04014ccde48659920d71a0dec24adb30b6ad71404e86`
- [case-ddf131b54b0db779e9ff](../../../store/cases/case-ddf131b54b0db779e9ff/ab7e21a81a3f0034c14a8f92278b4ea0cc7f759f3dba37ab299028f29c3ce786.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`ab7e21a81a3f0034c14a8f92278b4ea0cc7f759f3dba37ab299028f29c3ce786`
- [case-e82be6ce5af181afb98d](../../../store/cases/case-e82be6ce5af181afb98d/b9e069dc75d088e92fba6baf69ced12172571ef7210117cedb445aba2ef11589.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`b9e069dc75d088e92fba6baf69ced12172571ef7210117cedb445aba2ef11589`
