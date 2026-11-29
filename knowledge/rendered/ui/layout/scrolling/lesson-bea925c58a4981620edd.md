# 工具栏、FAB 等叠层压在满高滚动列表底部时，给列表末尾留出叠层高度与底部避让，或把叠层移出列表区域，保证末项可点

## 何时使用

界面实现阶段，决定悬浮工具栏（药丸导航、FAB、底部操作条）与满高滚动列表的层叠关系和列表末尾留白时

## 适用情境

目标用 Stack 把工具栏作为列表的同级叠层压在底部（源端 Modifier.align(Alignment.BottomCenter) 一类叠放，或规格要求底部悬浮），列表占满高度且没有对应的底部 contentPadding 或末尾偏移；源端运行时末项可以完整显示和点按。

## 例外与边界

- 源端运行时末项本就停在叠层下、操作同样被挡时，照源端（以源端运行截图或实际操作为准）

## 原因

叠层与满高列表同级叠放时，列表仍按满高滚动，滚到底后末项和它的操作行停在叠层下面，点按被叠层接走或落到叠层按钮上；叠层自身的 margin 只移动叠层，不给列表让位。

## 做法

1. 保留叠层时，给 List 设 contentEndOffset = 叠层高度 + 叠层下方的底部避让（数值单位 vp；底部避让取自窗口 getWindowAvoidArea 时是 px，先换成 vp）；Grid、WaterFlow、Scroll 自 API 22 起也有 contentEndOffset，同样设，要兼容 API 22 以下的系统版本时，这几种在内容末尾加等高占位；不需要叠在内容上时，把叠层放进列表外的纵向布局，列表 layoutWeight(1) 占剩余高度，底部避让只算一次。
2. 源码叠放意图与运行截图位置不一致时，无论采用哪一边，都核对源端运行时可点的内容（如末项操作行）在目标里仍可点。

## 可选检查

- 滚到底点末项的操作，确认事件落在末项而不是叠层上

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕Stack 的子组件按声明顺序入栈，后声明的渲染层级更高、在视觉上覆盖前面的；子组件在 Stack 内的对齐方式 alignContent 默认 Alignment.Center，构造参数和 alignContent 属性同时设时以属性为准
- 〔原因〕组件没设 hitTestBehavior 时为 HitTestMode.Default：自身及子节点响应触摸测试，并阻塞兄弟节点的触摸测试；Stack 里多个节点触摸区域重叠、最上层节点的子组件命中时，默认只对最上层节点做触摸测试，最上层节点设 hitTestBehavior(HitTestMode.Transparent) 后下层节点才参与
- 〔原因〕Stack 里满高 List 与压在底部的同级叠层（叠层只设了下外边距，List 没有末尾偏移或底部留白）时，设备上滚到底后末项的操作行停在叠层下面，点它时点击被叠层接走、触发叠层上的按钮
- 〔做法第 1 步〕List 的 contentEndOffset：API 11 起 contentEndOffset(value: number)，API 22 起另有 contentEndOffset(offset: number | Resource)；列表滚到末尾时，列表内容与列表显示区域边界保留这段距离；number 单位 vp，默认 0，负数按 0；contentStartOffset 与 contentEndOffset 之和超过 List 内容区长度时两者都置 0；List 的通用属性 clip 默认 true
- 〔做法第 1 步〕滚动组件通用接口 ScrollableCommonMethod 的 contentStartOffset(offset: number | Resource)、contentEndOffset(offset: number | Resource) 自 API 22 起提供；滚动组件通用接口适用于 List、Grid、Scroll、WaterFlow（鸿蒙 SDK 声明里四者的属性类都继承 ScrollableCommonMethod）；滚到末尾时内容与组件显示区域边界保留指定距离，number 单位 vp，默认 0，负数等异常值按默认；首尾之和超过内容区长度时都置 0；API 22 以下只有 List 有 contentStartOffset、contentEndOffset（API 11 起）
- 〔做法第 1 步〕Window.getWindowAvoidArea(type: AvoidAreaType): AvoidArea（API 9 起）返回的 bottomRect 等 Rect，left、top、width、height 单位都是 px（整数）；API 23 起另有以 vp 为单位的 RectInVP、UIEnvAvoidAreaVP
- 〔做法第 1 步〕layoutWeight(value: number | string)（CommonMethod，API 7 起）只在 Row、Column、Flex 中生效：父容器主轴尺寸确定时，没设或设为 0 的子组件先占位，设了大于 0 权重的子组件按权重比例分主轴剩余空间，分配时忽略它自己的 width/height，但保留 minWidth/minHeight 约束；默认 0，小于 0 按 0；容器里有子组件设了大于 0 的 layoutWeight 时，所有子组件不再按 flexShrink、flexGrow 布局
