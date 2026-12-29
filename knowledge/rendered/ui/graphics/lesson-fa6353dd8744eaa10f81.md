# ShapeableImageView 带 android:padding 时，裁剪形状和描边画在扣掉内距的矩形上

## 何时使用

界面实现阶段，把带内距和描边的圆形或圆角 ShapeableImageView 落成 ArkUI 节点尺寸时

## 适用情境

源 ShapeableImageView 同时设 android:padding 与 strokeWidth 或 shapeAppearance，目标准备在视图边长的节点上设 borderRadius、border。

## 原因

形状与描边路径按扣掉内距的内矩形生成，描边线宽以这条路径为中线、向内外各半（外半落在内距里，超出视图边界的部分被裁掉）；画在视图外沿再加 .padding()，描边圈比源端大出两侧内距。

## 做法

1. 图片的裁剪节点（borderRadius）边长写成视图边长 − 2×padding，留白放外层容器；有描边时（描边宽 s、内距 p），border 挂在与图片居中叠放的节点上，边长写成视图边长 − 2p + 2×min(s/2, p)、宽度写 s/2 + min(s/2, p)（p ≥ s/2 时环宽是 s；p 为 0 时直边和圆形上下左右四处只露出 s/2。p < s/2 时这个写法得到的是等宽环，而源端只在贴着视图边处变窄、圆形斜向仍露得更宽，要一致就画边长视图边长 − 2p + s、宽 s 的环，放进边长等于视图边长并设 .clip(true) 的容器里裁）；不在视图边长的节点上画 border 再加 .padding()。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 material 1.2.0、1.3.0、1.5.0、1.9.0、1.13.0、1.14.0-alpha05、1.14.0 源码与资源；框架源码 AOSP android-16.0.0_r1（ViewGroup）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕ShapeableImageView 的裁剪形状路径按矩形（paddingLeft, paddingTop, 宽 − paddingRight, 高 − paddingBottom）计算，这里的 padding 是 android:padding / paddingXxx；50% 这类相对圆角也按这个内矩形算。
- 〔原因〕描边用 strokeWidth 宽的 STROKE 画笔直接沿形状路径画：线宽一半在内矩形里盖住图片边缘，一半向外落进内距；布局、style 和代码都没设 strokeWidth 时为 0、不画描边。
- 〔原因〕ShapeableImageView 给自己设了硬件层（LAYER_TYPE_HARDWARE），只合成视图自身矩形以内的内容：描边伸出视图边界的部分画不出来，父容器设了 android:clipChildren="false" 也一样。内距为 0 时，贴着视图边的地方（直边、圆形的上下左右四处）只露出内侧的 strokeWidth/2，圆形和圆角离开视图边的弧段仍能露出更宽的部分；内距不小于 strokeWidth/2 时整条线宽处处可见。
- 〔适用情境〕app:contentPadding（及各边、start/end 变体，material 1.3.0 起已有）只让图片内容内缩，不改变形状和描边所在的矩形；android:padding 同时内缩图片、形状和描边。
- 〔原因〕形状之外的整个视图区域（含内距区）在 onDraw 里被清成透明，ImageView 自己的 android:background 在那里也看不见。
- 〔适用情境〕库默认样式 Widget.MaterialComponents.ShapeableImageView 给 strokeColor = @color/material_on_surface_stroke（?attr/colorOnSurface、alpha 0.12；库基线 MaterialComponents 主题浅色 #1F000000、深色 #1FFFFFFF，material 1.14.0-alpha05 的 Material3 基线主题下是 #1D1B20 / #E6E0E9 的 12%；应用另设时以应用的为准），所以只写 strokeWidth、不写 strokeColor 也会画出描边；目标侧用跟主题和深浅色走的颜色资源。
- 〔做法第 1 步〕ArkUI 组件的内容区大小 = 组件区域大小减去 border：border 画在 width/height 之内，Image 节点自己挂 border 会把图片向内挤。
- 〔做法第 1 步〕outline(value: OutlineOptions)（首段 @since 11）画在组件外侧，不参与布局、不占组件本身大小。
- 〔做法第 1 步〕overlay(builder, { align }) 在组件上叠加浮层，align 不传时默认 Alignment.TopStart（左上角对齐），居中叠描边环要写 Alignment.Center；浮层默认拦住下层组件的交互，需放行时给浮层最外层设 hitTestBehavior(HitTestMode.Transparent)。
- 〔做法第 1 步〕border 的默认值：width 为 0（不显示）、radius 为 0、color 为 Color.Black；描边颜色要显式给。
