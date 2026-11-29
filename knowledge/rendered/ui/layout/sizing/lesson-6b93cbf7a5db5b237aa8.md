# 源端 weight 份额装不下定尺寸可点控件时，目标控件区按自身高度布局、可伸缩内容取 layoutWeight，避免按钮越出父命中区

## 何时使用

界面实现阶段，把 Compose Column/Row 中带 Modifier.weight、内含固定尺寸按钮或滑条的区段转换为 ArkUI layoutWeight 布局时

## 适用情境

源端同一容器里封面等内容与控制区各按 weight 分份额，控制区内按钮、进度条为固定 dp 尺寸；当前窗口下份额小于子项高度与间距之和（源端运行时控件实绘尺寸小于声明值或相互压叠是信号）；目标准备照搬权重并保留子项固定尺寸。

## 原因

Compose 的 weight 给子项传入有上限的尺寸约束，size 修饰符的子项被压进份额，仍在父容器内可点；ArkUI 的 layoutWeight 只决定该容器自身的尺寸，固定尺寸子项按原尺寸排出并越出容器，越出部分不在父组件的命中范围内，按钮看得见却点不到。

## 做法

1. 照搬权重前把份额内定尺寸子项与间距加总，和份额在当前窗口的实际高度比较；装不下时让含可点控件的区段按自身高度参与布局（去掉其 layoutWeight），把封面图等可伸缩内容设为 layoutWeight 吸收剩余空间。

## 可选检查

- 布局 dump 核对每个可点控件的中心点落在各级祖先的边界内；同组件其他布局模式里同样的权重区一并核对

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 androidx.compose.foundation:foundation-layout-android 1.8.1、1.12.0（Google Maven 源码包）；未用安卓平台资源。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕Compose 的 Column、Row 在主轴有上限时（foundation-layout 1.8.1 与 1.12.0 源码相同）先按声明顺序测不带 weight 的子项，每个子项的主轴上限是父容器主轴最大值减去前面不带 weight 的子项已占的尺寸和间距（不小于 0）；带 weight 的子项再按权重分剩下的空间（先扣掉带 weight 子项之间的间距），fill 为 true（不传 fill 时即为 true）时这个子项主轴约束的最小值和最大值都等于它分到的份额，fill 为 false 时最小值为 0、可以比份额小
- 〔原因〕Compose 的 Modifier.size、height、width 声明的是首选尺寸：传入约束与它不符时，尺寸被压进约束范围（SizeNode.measure 里 enforceIncoming 为 true，取 constraints.constrain）——份额或剩余空间小于声明 dp 时子项实绘尺寸小于声明值、仍在父容器范围内，传入的最小约束大于声明 dp 时（如 weight 的 fill 为 true、分到的份额更大）子项被撑到最小约束；requiredSize、requiredHeight 不被传入约束改写，子项保持声明尺寸，向父容器报告的是压进约束后的尺寸，内容在分到的空间里居中放置、超出部分越出分到的空间（foundation-layout 1.8.1 与 1.12.0 相同）
- 〔适用情境〕Compose Column 里 weight 份额小于其中 size 修饰的按钮、进度条的声明高度与间距之和时，安卓运行时的窗口布局边界里这些子项的实绘高度小于声明 dp，相邻子项的边界相互压叠
- 〔原因〕layoutWeight(value: number | string)（CommonMethod，API 7 起）只在 Row、Column、Flex 中生效：父容器主轴尺寸确定时，没设或设为 0 的子组件先占位，设了大于 0 权重的子组件按权重比例分主轴剩余空间，分配时忽略它自己的 width/height，但保留 minWidth/minHeight 约束；默认 0，小于 0 按 0；容器里有子组件设了大于 0 的 layoutWeight 时，所有子组件不再按 flexShrink、flexGrow 布局
- 〔原因〕Column、Row 的子组件 flexShrink 默认 0、不参与压缩：子组件主轴尺寸之和可以超过容器主轴尺寸，此时 justifyContent 的 FlexAlign.Center 和 FlexAlign.End 失效；Flex 容器的子组件 flexShrink 默认 1；flexShrink 只在 Column、Row 设了主轴尺寸（width/height/size）时生效，没设时容器在主轴上自适应子组件尺寸
- 〔原因〕height(value: Length) 不设时组件取自身内容需要的高度；子组件的高大于父组件的高时，子组件溢出显示在父组件外部
- 〔原因〕clip（API 12 起 clip(value: boolean)，API 18 起 clip(clip: Optional<boolean>)）没设时不裁剪子组件超出当前组件范围的部分，越出部分照常可见；设为 true 时越出部分被裁剪、不可见，并且不响应绑定的手势事件；List 等个别组件的文档另写了 clip 默认 true
- 〔原因〕文档的命中测试原理：起始触控事件沿组件树自上而下分发，组件的响应热区（默认就是组件自身的位置和大小，可用 responseRegion 改）不含事件坐标时不做收集、向父组件反馈为空；父组件设了 clip(true) 时，不在父组件触摸热区内的子组件部分不响应手势和事件；文档没有单独写父组件没设 clip 时子组件越出父组件的部分是否响应
- 〔原因〕ArkUI 里设了 layoutWeight 的 Column 高度只取权重份额，它里面固定高度、没设 flexShrink 的子项按原尺寸排出，越出这个 Column 的下边界并照常显示；按钮中心落在这个 Column 下边界之外时，按钮看得见，点按不触发
- 〔做法第 1 步〕Column、Row 自身没设主轴尺寸（width/height/size）、在父容器里也没设 layoutWeight 时，在主轴上自适应子组件尺寸
