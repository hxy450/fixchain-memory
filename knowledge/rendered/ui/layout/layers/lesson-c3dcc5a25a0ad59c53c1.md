# 播放器面等运行时 addView 挂到根部的层，按运行时层级实现，不按 XML 里的占位区域定几何

## 何时使用

界面实现阶段，转换含运行时挂载子视图（播放器面等）的列表项或页面、确定视频层与浮层关系时

## 适用情境

源 Fragment/Adapter 在播放时通过 addView/LayoutParams 把视图挂到根容器（如 addView(videoView, 0) 无约束铺满），XML 里同名区域只是封面或控制视图；目标用 Stack/Column 重建层级。 也包括页面根视图整体由代码构造（如把水平任务进度条 addBelow 挂在表头下），没有对应 XML，进度条按活动任务数在 GONE 与 VISIBLE 间切换，空闲时的快照看不到它。

## 例外与边界

- 放到最底层只对插在子视图列表开头（addView(view, 0)）的情形成立；不带 index 或 index 靠后的 addView 把视图画在已有子项之上，按插入位置放到 Stack 的对应层；addView 带了有尺寸或约束的 LayoutParams 时按那份参数定几何，不一律铺满。

## 原因

只看 XML 会把封面/控制区当成视频区，把视频夹在标题行与按钮行之间；运行时视频其实铺满、标题与按钮浮在其上。来源中写者读到了 addView 调用，仍按 XML 区域写，视频区结构性偏小、标题错位。

## 做法

1. 先在 Fragment/Adapter 中查 addView/removeView/LayoutParams，确认运行时视图挂在哪一层、有无约束，再定层级：无约束挂到根部的，放在根 Stack 最底层铺满；XML 占位区只保留封面与播放态显隐。
2. 代码构造的根布局按构造代码逐个子节点在 build() 中落位：空闲时隐藏的节点（如任务进度条）也要挂上，显隐按源端的更新方法写成条件，不只在注释里记下。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 android-36.1 的源码。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕ViewGroup.addView 时，应用没有给子 View 另设 LayoutParams 的，用该 ViewGroup 的默认参数；index 是插入子 View 列表的位置，子 View 都没有 Z 值、也没开自定义绘制顺序时按列表顺序绘制，index 0 最先画、在最底层
- 〔做法第 1 步〕Stack 中的子元素依次入栈，后一个子元素覆盖前一个子元素，第一个子组件在最底层
- 〔适用情境 / 做法第 2 步〕安卓 View 的可见性取 View.VISIBLE（0）、View.INVISIBLE（4）或 View.GONE（8）：布局、style 和代码都没设 visibility 时为 VISIBLE，显示；INVISIBLE 不显示，但仍占布局空间；GONE 不显示，也不占布局空间，切到或切出 GONE 时触发重新布局，VISIBLE 与 INVISIBLE 之间切换只重绘、不重新布局。INVISIBLE 和 GONE 的视图不接收触摸（View.canReceivePointerEvents 要求 VISIBLE 或正在播放动画），切成 INVISIBLE 或 GONE 时它持有的焦点被清掉（INVISIBLE 的根视图除外）。不论取哪一档，setVisibility 都不把视图从父容器的子 View 列表里移除
- 〔做法第 2 步〕ArkUI 通用属性 visibility(value: Visibility): T（API 7 起）控制组件显示或隐藏，没设时为显示。枚举 Visibility（API 7 起，声明在 component/enums.d.ts）：Visible=0 显示；Hidden=1 隐藏，但参与布局、占位；None=2 隐藏，不参与布局、不占位。文档注明可按场景改用 if/else 条件渲染
- 〔做法第 2 步〕ArkUI if/else 条件渲染：判断条件里用到的状态变量变化、命中的分支随之改变时，先移除此前分支构建的全部子组件，接着执行新分支的构建函数，把生成的子组件加进父容器；没有适用的 else 分支时不创建任何内容；分支没变时不重建
