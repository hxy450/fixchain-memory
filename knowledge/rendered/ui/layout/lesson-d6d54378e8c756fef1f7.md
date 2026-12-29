# 同一组件的内距来自两处时合成一次写：后写的 .padding(n) 覆盖前面的分边值

## 何时使用

界面实现阶段，把背景 drawable 自带内距与布局内距一起落到 ArkUI 修饰链时

## 适用情境

源控件的内距有两处来源（背景 drawable 的 padding 与布局里的 padding 或内层子视图内距），目标准备在同一组件上写两次 .padding。

## 原因

ArkUI 属性后设覆盖前值、不累加；第二个 .padding(n) 把四边都改成 n，先写的分边内距整个丢失。

## 做法

1. 先定源端实际生效的内距分属哪个节点（同一个 View 上，背景 drawable 自带的 padding 与布局、style 里的 android:padding 系列不相加：写了的边用布局值，没写的边沿用 drawable 的值；代码里换带 padding 的背景与调 setPadding，按执行先后、后者生效；换背景时四边换成 drawable 的值，只有布局用 paddingStart/paddingEnd 写的左右内距在应用开了 supportsRtl 时仍保留）：分属背景层与内容层的，目标分外层、内层两个节点写；落在同一节点的合成一次 .padding({ left, right, top, bottom })。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 框架源码 android-16.0.0_r1（View 内距顺序另比对 android-8.0.0_r1）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1 步〕View 构造时先设背景（drawable 有 padding 则写成内距），再套用布局和 style 里的 android:padding、paddingLeft/Top 等：写了的边覆盖 drawable 的值，没写的边保留 drawable 的值，两者不相加。
- 〔做法第 1 步〕运行时 setBackground、setBackgroundResource 换上的 drawable 带 padding 时，View 内距换成它的值，XML 里用 android:padding、paddingLeft/Top/Right/Bottom、paddingHorizontal/Vertical 声明的内距丢失；例外：左右内距是用 paddingStart/paddingEnd（或 setPaddingRelative）设的、应用开了 supportsRtl 且 targetSdk 17 起、之后没调过 setPadding 时，重新解析内距后这两边仍是原来的 start/end 值（上下照换）。新 drawable 不带 padding 时原内距不变。
- 〔适用情境〕shape drawable 只有写了 <padding> 才提供内距，<stroke> 本身不产生内距：没写 <padding> 的描边背景不改变 View 的内距，描边画在 View 范围内、内容起点不因描边宽度后移。
- 〔适用情境〕layer-list 没写 android:paddingMode 时默认为 nest，各层的 padding 逐层累加成整个 drawable 的内距，paddingMode=stack 时改取各层内距的最大值（两种模式下 LayerDrawable 上另写了 padding 属性的边都以它为准）；inset drawable 的内距是内层 drawable 的 padding 加四边 inset。
- 〔原因〕同一 ArkUI 组件的链上先写 .padding({ left, right, top, bottom }) 再写 .padding(n)，设备上四边都按后一次的 n 生效，先写的分边值不保留、也不累加。
- 〔做法第 1 步〕ArkUI padding 参数为单个 Length 时四个方向同时生效，为 Padding 对象时按 top、right、bottom、left 分边设置；默认 0，单位 vp，百分比以父容器宽度为基准。
- 〔做法第 1 步〕ArkUI 组件内容区是组件区域减去 border 再减 padding：用 .border 画背景描边时内容起点比 padding 值再内移一个边框宽。
