# ui/layout/layers

运行时addView、全屏底层、状态覆盖层与 BottomSheetBehavior 管理的布局内面板：确定视图挂在哪里、如何叠放及几何范围；点击命中与事件时坐标属于ui/interaction。

[上一级](../index.md)

## 本级经验

- [BottomSheetBehavior 面板映射：容器可见性与面板状态分离，位于底栏之上的面板用布局内实现](lesson-9f45b5d79206b5654aff.lesson.md)
  - 时机：界面实现与规格提取阶段，把由 BottomSheetBehavior 管理、初始收起且不可隐藏（setHideable(false)）的播放器等面板翻译为 ArkUI 壳布局与状态机时
  - 情境：源面板位于 CoordinatorLayout 内、底部导航之上，不可隐藏，可见性方法只切换容器 VISIBLE/GONE；目标可选窗口级 bindSheet 或 Stack 加 translate。
  - 例外：第 1 步“回到 COLLAPSED”只适用于源端不可隐藏的面板；源端允许隐藏、HIDDEN 是真实去向时，按源端保留 HIDDEN 及其出口。；容器初始 GONE、但里面的组件常驻挂载并自己上抛可见性时，这个组件要常建（如高度 0 加 clip，或用透明度与命中模式控制显示），不用 if 或 Visibility.None 包住；否则唯一能把可见性置真的组件永远不会被构建。
- [FAB 用 layout_anchor 锚到 BottomAppBar 或其子视图时，按底栏接管定位来摆放](lesson-3b96d05d381eb4d76e18.lesson.md)
  - 时机：规格提取阶段转写底栏与悬浮按钮的摆放关系时；界面实现与复核阶段为悬浮按钮确定坐标和投影时
  - 情境：源布局为 CoordinatorLayout 加 Material BottomAppBar，FloatingActionButton 以 layout_anchor 指向底栏或底栏内嵌的子视图（自己不是底栏的子节点），停靠方式、末端间距、投影由底栏样式默认决定；目标没有等价的锚定容器，要自己算坐标。
- [为已转换页面接线时保留“全屏底层 + 按状态切换的前景层”骨架；地图 SDK 不可用也不把全屏承载改成自绘小卡](lesson-4de4283ec625be7e976c.lesson.md)
  - 时机：功能切片为已转换页面接入 ViewModel、Service 与跳转，决定保留还是重写布局骨架时；巡检修复处理“缺少全屏地图承载”一类发现时
  - 情境：Android 页面以全屏 MapView/导航视图为底层，前景由 ViewModel 布尔状态（如 showRoute）切换两套覆盖层；导航页 FEATURE_NO_TITLE、只承载导航视图；目标地图/导航 SDK 暂不可用，页面转换阶段已写出带全屏占位底图与两态覆盖层的骨架。
  - 例外：保留骨架的前提是转换阶段的骨架与源布局的层级一致；骨架本身和源布局对不上时，按源布局改，不以“保留原骨架”为由留下偏差。；目标页是 NavDestination 时，不设 hideTitleBar 就会显示系统标题栏；源端 FEATURE_NO_TITLE 的页要显式写 hideTitleBar(true)，只删掉自绘的标题栏不够。
- [同一源控件既有只构造不绘制的底层实例、又有经绘制方法刷新的活动实例时，共享组件要能表达构造态：按层分别写可见状态，不把绘制方法里的隐藏分支无条件化](lesson-1e279118c32645022ac2.lesson.md)
  - 时机：规格提取与共享组件实现阶段，为棋盘、网格等分层控件定义组件状态参数，以及页面给各层传参时
  - 情境：源端自定义 View 构造时就设好背景与底色、保持 VISIBLE；页面为背景层逐格 new 实例并 addView，但只对活动层调用 drawItem 一类方法，该方法才在空值时 setVisibility(INVISIBLE)（背景层的 setVisibility 可能被注释掉）；目标把两层交给同一共享组件、按数值决定可见性。
- [在预览底部新增可选背景层时，逐层处理压在它上面的不透明内容：已选背景时上层透明或与背景合成，做不到就登记该分支的限制](lesson-cba11443f9a59fdaf4f7.lesson.md)
  - 时机：组件详情或编辑页的界面实现阶段，给预览区接入用户可选的背景，并确定它与现有预览内容的叠放顺序时
  - 情境：目标预览由静态网络预览图（Image + Contain）或铺满的白色占位层展示组件；源端选中背景后把它设为组件自身的背景 Drawable 并重绘；目标另建一个独立背景层，放在现有预览内容之下。
- [播放器面等运行时 addView 挂到根部的层，按运行时层级实现，不按 XML 里的占位区域定几何](lesson-c3dcc5a25a0ad59c53c1.lesson.md)
  - 时机：界面实现阶段，转换含运行时挂载子视图（播放器面等）的列表项或页面、确定视频层与浮层关系时
  - 情境：源 Fragment/Adapter 在播放时通过 addView/LayoutParams 把视图挂到根容器（如 addView(videoView, 0) 无约束铺满），XML 里同名区域只是封面或控制视图；目标用 Stack/Column 重建层级。 也包括页面根视图整体由代码构造（如把水平任务进度条 addBelow 挂在表头下），没有对应 XML，进度条按活动任务数在 GONE 与 VISIBLE 间切换，空闲时的快照看不到它。
  - 例外：放到最底层只对插在子视图列表开头（addView(view, 0)）的情形成立；不带 index 或 index 靠后的 addView 把视图画在已有子项之上，按插入位置放到 Stack 的对应层；addView 带了有尺寸或约束的 LayoutParams 时按那份参数定几何，不一律铺满。
- [源页面的变暗遮罩是独立 View、其后还声明底部栏时，并进公共组件要让出这些区域，不铺满整页放最上层](lesson-0ccbb4f2d5ed3f826d7a.lesson.md)
  - 时机：公共组件抽取阶段把页面布局里的遮罩并入悬浮菜单等公共组件，以及页面套用自带遮罩的组件、摆放它与底部栏的层级时
  - 情境：Android 页面布局把变暗遮罩写成独立的全屏 View（点击收起菜单），遮罩之后还声明了播放栏等底部控件，它们画在遮罩之上、菜单展开时仍可见可点；目标用自带遮罩的公共组件叠在整页 Stack 最后一层。
