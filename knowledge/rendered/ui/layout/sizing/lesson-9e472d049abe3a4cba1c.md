# 源 wrap_content 容器带 padding 而目标写固定宽高时，尺寸取内容加两侧内距

## 何时使用

界面实现阶段，把带内距的 wrap_content 容器写成定宽或定高的 ArkUI 节点时

## 适用情境

源端容器 wrap_content 加 paddingHorizontal/Vertical，内含定尺寸子项；目标准备给容器写数值 width/height 并保留 padding。

## 例外与边界

- 目标不写该轴尺寸、只写 padding 让内容撑开时不用换算（Column、Row 不写尺寸时随子节点；Flex 主轴不写长度时默认撑满父容器，不属于这一支）

## 原因

ArkUI 的 width/height 包含 padding；把内容尺寸直接当容器尺寸会让内距从内容区里扣掉，整组比源端窄或矮。

## 做法

1. 固定尺寸写「内容尺寸 + 两侧内距」，或不写该轴尺寸只写 padding。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 框架源码 android-16.0.0_r1。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕Android wrap_content 的 LinearLayout 尺寸 = 子项尺寸及其 margin 之和（排列方向）或最大值（另一方向）加本容器两侧 padding（开了 showDividers 另加分隔线），再与 minWidth/minHeight、背景 drawable 的最小尺寸取大，内容加内距小于这些下限时容器按下限算；父容器给了可用上限时最后不超过它。
- 〔原因〕ArkUI 的 width、height 设的是组件区域大小，内容可用尺寸是它减去 padding 和 border 之后的值。
- 〔做法第 1 步〕节点另有 ArkUI border 时，边框也从 width、height 里扣；安卓 shape 背景的 stroke 不占内距、画在原尺寸内，两端尺寸和 padding 相同时，安卓的内容区比 ArkUI 两侧各多一个边框宽。
- 〔做法第 1 步〕ArkUI width、height 缺省时组件按自身内容需要取尺寸；Column、Row 设 auto 也表示自适应子组件。
- 〔例外与边界〕Flex 主轴不设长度时默认撑满父容器（含设了 position 的子组件时除外），主轴长度设 auto 才自适应子组件；Column、Row 主轴不设长度时默认随子节点。
- 〔做法第 1 步〕ArkUI padding 的默认单位 vp；写百分比时上下左右都以父容器的宽度为基准，不是以本节点宽高为基准。
- 〔做法第 1 步〕ArkUI constraintSize 的 minWidth、minHeight 可给按内容撑开的节点设下限，优先级高于 width、height。
