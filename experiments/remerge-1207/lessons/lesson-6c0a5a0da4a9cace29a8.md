<!-- lesson-6c0a5a0da4a9cace29a8 · 由 lesson-92aee54a305ea0bde363 那组卡重新归并 · 新建 -->

# 源 layout_gravity 或 BoxScope.align 定位子项时，ArkUI Stack 的同向用 alignContent，异向用子项定位

## 何时使用

把安卓叠放布局、角落绘制或自定义摆位迁到 ArkUI Stack，发现目标只在子项上写 .align() 或依赖父 Stack 缺省位置时。

## 适用情境

源 FrameLayout 或 CoordinatorLayout 的 layout_gravity、RelativeLayout 的父边或兄弟锚、Compose BoxScope.align、Scaffold 底槽或按参照框计算的坐标，决定的是子项外框。源也可能同时有顶部与底部的独立浮层、标题栏左右槽位，或在固定子区域内纵向居中的内容宽文本。

## 例外与边界

- 源端调的是组件内的文字或内部节点对齐，保留目标 Text.textAlign、支持内容对齐的 .align() 或容器的内部对齐属性。
- 约束锚到尺寸会变的兄弟时跟随兄弟边界。同一个 Stack 的边只有与兄弟的被锚边重合时才可代用。
- 源端只绘制且不参与测量的遮罩，先由内容定出承载框，再按本条分置边缘。

## 原因

源端的子项位置由承载容器、父数据或测量后公式决定。ArkUI 子项上的 .align() 只在支持它的组件内部对齐内容，Stack 对未单独定位的子项仍按自身对齐值摆放，缺省居中。

## 做法

1. 先从源端写法列出每个子项的参照框、两轴位置和边距，与目标修饰链对照。只靠子项 .align() 或落在错误的父默认位时，所有未另行定位的子项同向就设父 alignContent，异向就在各自布局节点定位，随兄弟的位置或尺寸变化时用 RelativeContainer 锚定。
2. 同向叠放用 Stack({ alignContent: Alignment.方向 })，无竖向约束且源父没有整组 gravity 覆写的 RelativeLayout 内容按顶部放置，无 layout_gravity 的 FrameLayout 按 TopStart。组内有上下或左右关系时先在按内容定尺寸的 Row、Column 或 RelativeContainer 排好，再对齐整组。
3. 固定父框内各子项独立贴边或贴角时，API 20 起在直接子项上设 layoutGravity(LocalizedAlignment.方向) 并保留源边距。较低版本或需要精确父框坐标时用 position，API 12 起四边可写 { left/right/top/bottom } 或支持镜像的 { start/end/top/bottom }，更低版本按尺寸和布局方向换算 { x, y }。在 @Builder 产出的根节点或实际外包容器上写定位。
4. 相对兄弟边用 RelativeContainer 的子项 id 和 alignRules，将边锚到所引用的边并保留边距。对源端从已有布局位作的绘制偏移用 offset。依头像实绘框定位角标时，以实绘框端点减角标尺寸来算坐标，保留源裁切与重叠步距，源样式不画边框时去掉目标多余描边。
5. 源标题宽 0dp 且 start/end 锚父并有左右留量时，用定宽 Row 的首尾槽各取源标题对应边距，把原入口按边放入槽内，中段用 layoutWeight(1) 放居中文字，分隔线单独放在 Row 下。源自定义 Layout 用 y = (区段高度 − 子项高度) / 2 时，在有确定高度且子项放得下的同一子区域用满高 Column 的 justifyContent(FlexAlign.Center) 居中，并按源起始边对齐。
6. 源顶栏与底栏各按自身高度覆盖 Scroll 或 Swiper 时，保留两栏为独立贴边层及原覆盖顺序。布局需要满幅定位壳且下层仍可交互时，在该壳上用 hitTestBehavior(HitTestMode.Transparent)，交互事件留在实际控件上；纯绘制层及其子节点用 HitTestMode.None。
7. 复用页面片段或共享组件前，对照当前源端的锚与可见子项。自己写脚本批量找 Stack 子项的 .align(Alignment.*) 和移植过来的枚举名，只看报出的定位误用；把映射表中的同类写法同步纠正。

## 可选检查

- 已有布局树可用时，核对实际子项 bounds 与原参照框的边距，组合显示双侧操作时确认中间仍有独立标题区。

来源支持：11 张卡 · 8 次迁移 · 7 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 框架源码 android-36.1，Compose foundation-layout 1.0.0 与 foundation-layout-android 1.13.1，Compose ui 1.0.0 与 ui-android 1.13.1，CoordinatorLayout 1.0.0/1.3.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 原因 / 做法第 1、2、7 步〕在未设 Stack 的 alignContent 或用于同一目的的容器 .align()、且子项未单独定位时，Stack 分别将各子项居中。父 Stack 的 .align() 设置内部子项位置，子项上的 .align() 只在支持该属性的组件内部生效。
- 〔适用情境 / 做法第 1、2 步〕FrameLayout 以子项 LayoutParams.gravity 和 margin 计算边或中心位置，子项没有另设 layout_gravity 时取 TOP | START。
- 〔适用情境 / 例外与边界 / 做法第 1、2、4 步〕RelativeLayout 的 alignParentBottom 等相对于父内容区，alignBottom 相对于被引用子项的底边。上下边均无约束且未设竖向居中时由父顶内边距加子项顶外边距定位，父级另设非顶部 gravity 时可进一步平移整组。
- 〔适用情境 / 做法第 1、3 步〕CoordinatorLayout 中未用 Behavior 消费布局、未设锚点或 keyline 的子项，layout_gravity 结合布局方向和外边距决定父内容区域中的位置，未设的横向和纵向分别补 START 和 TOP。
- 〔标题 / 适用情境 / 原因 / 做法第 1、3 步〕Compose 的 BoxScope.align 写入 Box 子项布局数据，Box 放置该子项时采用此值，子项及 Box 均未设时取 Alignment.TopStart。源 Box 把布局方向交给对齐计算。
- 〔做法第 1、3、7 步〕从 API 20 起，直接以 Stack 为父的子项可用 layoutGravity(LocalizedAlignment) 单独设对齐位置，START 和 END 类方向可镜像。Alignment 和 LocalizedAlignment 中纵向居中且靠尾端的成员分别是 End 和 END。
- 〔做法第 3、4 步〕position({x,y}) 在测量后按父内容区左上角定位，API 12 起 Edges 用物理边距、LocalizedEdges 用可镜像的逻辑边距。父级未设固定宽高时，绝对定位参考第一个设置固定宽高的祖先。
- 〔做法第 3 步〕把通用属性直接链到 @Builder 调用点时，编译器拒绝该链式调用。
- 〔例外与边界 / 做法第 1、4 步〕RelativeContainer 子项的 alignRules 能用组件 id 作为锚并指定对齐边，API 12 起可用 start/end 规则做镜像。RelativeContainer 子项同时设置 alignRules 与 position 时，position 不生效。
- 〔做法第 4 步〕offset 以组件原来的布局位置为基线，仅改变绘制位置，不改变父布局。与 position 同时设置时由 position 生效。
- 〔例外与边界 / 做法第 5 步〕定宽 Row 的 layoutWeight 只分配固定子项占位后的余宽。Text 的 textAlign 对齐文字自身绘制框内的横向内容，Column 有确定高度且子项总高度未超过该高度时，justifyContent(FlexAlign.Center) 沿主轴居中。子项总高度超过且未配置收缩时，居中会失效。
- 〔做法第 5 步〕Compose 的 placeRelative 使用父宽在 RTL 时镜像 x，y 仍使用调用方算出的坐标。
- 〔做法第 6 步〕同一 Stack 中触摸区域重合时，Default 下上层节点的子节点命中会阻塞兄弟测试。Transparent 保留自身和子节点命中并允许兄弟参与，None 只排除自身的命中而保留子节点的测试。
- 〔做法第 6 步〕同一容器内设置 zIndex 后值较大的组件在上方，值相同的组件仍按容器的显示顺序叠放。
- 〔原因 / 做法第 1、5 步〕居中的 Stack 同时含内容尺寸返回入口和标题时，仅给入口组件设置 .align(Alignment.Start) 的布局在设备上显示入口压住标题。
- 〔做法第 1、3 步〕在 TopStart 的 Stack 中仅给内容宽的滚动条包装节点设置 .align(Alignment.End) 时，设备布局树的滚动条位于起始边。
- 〔做法第 4 步〕对固定尺寸重叠头像使用可见描边时，头像交界处可见竖线。
- 〔做法第 6 步〕滚动内容上方有满幅 Column 且触摸模式保持 Default 时，设备上的下方横向轮播和纵向滚动均无法滑动。
