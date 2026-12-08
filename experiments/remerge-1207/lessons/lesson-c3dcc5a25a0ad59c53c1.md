<!-- lesson-c3dcc5a25a0ad59c53c1 · 由 lesson-92aee54a305ea0bde363 那组卡重新归并 · 改写库里的 lesson-c3dcc5a25a0ad59c53c1 -->

# 源 addView 运行时挂根层或祖先时，按实际挂点、入栈顺序和布局参数承载覆盖层

## 何时使用

移植运行时挂载或移除播放器面、条件空态等覆盖视图，有源端 addView 或向上找祖先再 addView，目标在 XML 占位处或列表分支渲染时。

## 适用情境

源可能在播放态向根容器索引 0 插入铺满视频面，也可能由辅助方法把空态加入整页 RelativeLayout 根或工具栏下的内容祖先并在其内居中。后加入的节点和指定 LayoutParams 也能改变位置、几何和覆盖顺序。

## 例外与边界

- 只有源实际在索引 0 插入且无改变绘制次序的因素时才取最底层。追加或靠后的显式索引按实际顺序，另设 Z 或自定义绘制顺序时按其生效次序复刻。
- 源传入 LayoutParams 或子 View 已有参数时使用实际生效的尺寸和约束。缺省 FrameLayout 给双轴 MATCH_PARENT，缺省 RelativeLayout 给双轴 WRAP_CONTENT。

## 原因

占位节点的位置只描述静态界面，运行时挂载的宿主决定真实参照框。列表内居中、剩余内容区居中和整页居中在标题栏存在时会落到不同垂直位置。

## 做法

1. 读取源 addView/removeView、LayoutParams 和查找宿主的方法，写出运行时的父节点、索引、尺寸和对齐，再对应到同一范围的 ArkUI 容器。根容器索引 0 的铺满层放进根 Stack 最底层，XML 占位只承担源封面和原播放态显隐。
2. 若源把空态加到整页根并 CENTER_IN_PARENT，在根 Stack 中加独立居中覆盖层。若实际宿主锚在工具栏和标签栏之后，就在定高 Column 里用 layoutWeight(1) 定出剩余区并在其中居中。
3. 按源码条件一起迁移插入与撤下，按子项索引或生效的 Z 保留层次。需要下方仍可响应且上层为空态定位壳时，在壳上设 HitTestMode.Transparent，并将上层可点动作留给实际控件。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 框架源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 例外与边界 / 做法第 1、3 步〕ViewGroup.addView(child,index) 在给定索引插入；不传索引或索引为负时追加。未启用自定义绘制次序且子项 Z 值相同时，按子项索引绘制。
- 〔例外与边界 / 做法第 1 步〕没有显式传入参数且 child.getLayoutParams() 返回空时，ViewGroup 生成宿主的缺省参数，FrameLayout 给 MATCH_PARENT × MATCH_PARENT，RelativeLayout 给 WRAP_CONTENT × WRAP_CONTENT。
- 〔做法第 2 步〕RelativeLayout 对没有其它边约束且使用 CENTER_IN_PARENT 的子项，在该 RelativeLayout 的几何范围内计算居中位置。
- 〔做法第 1、2、3 步〕Stack 未设其它对齐时对齐点取 Alignment.Center，zIndex 在同一容器内使较大值的组件位于较小值上方。
- 〔做法第 2 步〕定高 Column 先给没有权重的兄弟分配主轴尺寸，唯一设置 layoutWeight(1) 的子项得到主轴余量。
- 〔做法第 3 步〕HitTestMode.Transparent 允许定位壳自身与子节点参与测试，同时允许兄弟和祖先参与。
