# 源端宿主 Scaffold 的顶栏、底栏已消费系统栏时，页签内容不再叠加窗口避让：同一边只由宿主栏承担一次

ID：`lesson-cf1c594788eee7d14b67` · 版本：2

[本主题](index.md)

## 何时使用

规格提取、界面转换与宿主接线阶段，确定页签（Tab）目的地内容区的各边由宿主顶栏、底栏还是页面自己避让系统栏时

## 适用情境

源端外层 Scaffold 传了 topBar、bottomBar（TopAppBar、NavigationBar 一类按自身默认 windowInsets 让出状态栏、导航栏），把 innerPadding 交给 NavHost；各目的地的内层 Scaffold 把 contentWindowInsets 设为 0，只消费自己顶栏的高度，页面根布局可能另加 displayCutout 一类只针对挖孔的 inset。目标宿主在同一 Column 里依次排顶栏（加 topInset）、layoutWeight(1) 的 Navigation 与窄屏底栏（加 bottomInset）；子页模板、页面类型标记或通用沉浸式 skill 要求 NavDestination（含 Tab 内容）自行加前景避让，页面也能读到窗口避让值。

## 例外与边界

- 源端该分支没有底栏（宽屏改用侧栏等）时，底边不由底栏承担：外层 Scaffold 没有 bottomBar 时 innerPadding 底部取 contentWindowInsets 的底部（Material3 默认含导航栏），目标由伸到窗口底边的那一层承担一次

## 原因

宿主顶栏、底栏排在 Navigation 之外并各自加了避让值，Navigation 分到的内容区已经在系统栏之内；页面再读窗口避让值加 padding，同一边就让出两次，内容区多出一段系统栏高度的留白、可见区域变小。源端由栏组件自己的 windowInsets 消费系统栏、目的地 Scaffold 用零 contentWindowInsets 不再叠加，这层分工只写在外层与内层 Scaffold 的参数里；按“NavDestination 自行加前景避让”的通用模板或页面类型标记转换时，宿主已承担的边会被再加一次。

## 做法

1. 规格沿外层 Scaffold、目的地 Scaffold、页面根布局三层逐边写出状态栏、导航栏与挖孔 inset 由哪一层消费，宽窄屏（有底栏、改用侧栏）分支各写一份；目的地 Scaffold 的 contentWindowInsets 为 0、栏组件按默认 windowInsets 消费系统栏时，写明“顶边归宿主顶栏、底边归窄屏底栏，页内不避让系统栏”。
2. 接线和转换时先看宿主在分配 Navigation 高度之前已用 topInset、bottomInset 的栏：已承担的边，页内不再读窗口避让值，只保留源端的设计间距与为悬浮按钮（FAB）预留的底部留白；源页只加挖孔类 inset 的，只补挖孔那部分，不换成整套系统栏避让：鸿蒙用 getWindowAvoidArea(AvoidAreaType.TYPE_CUTOUT) 取挖孔区，按各边 Rect 算出窗口边到挖孔内边缘的距离（单位 px，用 px2vp 换成 vp），并用 on('avoidAreaChange') 跟随旋转和窗口模式变化；源端用整段挖孔 inset 的按这个距离补，源端取的是挖孔扣掉状态栏的部分（exclude(statusBars)）时，同一边再减去状态栏的避让值（即宿主顶栏已让出的那份；exclude(statusBars) 不扣导航栏，底栏让出的导航栏值不减），不足取 0。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-0722060ccb6f339a2ade](../../../store/cases/case-0722060ccb6f339a2ade/a6a305d1e18083f9ae5456d41dfccb974f3d3515312e8fefcfa4339348b555eb.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`a6a305d1e18083f9ae5456d41dfccb974f3d3515312e8fefcfa4339348b555eb`
