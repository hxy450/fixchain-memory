# 播放器面等运行时 addView 挂到根部的层，按运行时层级实现，不按 XML 里的占位区域定几何

ID：`lesson-c3dcc5a25a0ad59c53c1` · 版本：4

[本主题](index.md)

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

## 来源（按需复核）

- [case-89bb66c3f41bb795c85a](../../../../store/cases/case-89bb66c3f41bb795c85a/4f0dd3a133d40cc52981a29d7f0d4441c425978a2dbd04fbf0974dc454150b5b.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`4f0dd3a133d40cc52981a29d7f0d4441c425978a2dbd04fbf0974dc454150b5b`
- [case-c85d8667f78c2cc8f53a](../../../../store/cases/case-c85d8667f78c2cc8f53a/6eac272c469021efc0fa86c1bd7b09b64347cd847ea3fb78fd57f022c9a82256.json) · 结论：diagnosis, recommendation:1
  卡片版本：`6eac272c469021efc0fa86c1bd7b09b64347cd847ea3fb78fd57f022c9a82256`
