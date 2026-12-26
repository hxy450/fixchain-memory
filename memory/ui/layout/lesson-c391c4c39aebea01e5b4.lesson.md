# BottomAppBar 带 FAB 时按库样式链定内嵌与对齐：embed 模式 FAB 放在导航行内、不自加阴影

ID：`lesson-c391c4c39aebea01e5b4` · 版本：2

[本主题](index.md)

## 何时使用

规格提取与界面实现阶段，确定 Material BottomAppBar 上 FAB 与底栏项的位置、阴影、内边距和标签排布时

## 适用情境

源布局用 Material 组件库的 BottomAppBar（内含导航控件），FAB 以 layout_anchor 指到底栏或其内部子控件；位置、内边距、阴影由组件库样式决定，应用 XML 里不写。

## 原因

BottomAppBar 上 FAB 的位置与海拔由库样式的 fabAnchorMode、removeEmbeddedFabElevation、对齐模式和边距决定。按“FAB 默认浮起带阴影”或“锚点不是底栏直接子节点，对齐属性无效”自推，按钮与底栏项整体错位。

## 做法

1. 读应用实际主题与库版本的 BottomAppBar 样式链，把 fabAnchorMode、removeEmbeddedFabElevation、fabAlignmentMode 与端边距、内边距逐项写进规格；FAB 锚在底栏内部子控件上，不据此判对齐属性无效。
2. fabAnchorMode 为 embed 时（例：material 1.14.0 的 Widget.Material3.BottomAppBar）FAB 画在导航行内、垂直居中（水平位置：fabAlignmentMode=end 时库从锚点水平中心向对齐端平移“底栏宽/2 − FAB 宽/2 − fabAlignmentModeEndMargin − 对齐端系统内边距”，锚在底栏本身时距对齐端即该边距加系统内边距，锚在内部子控件时子控件中心向对齐端偏几 dp、距对齐端就少几 dp（子控件中心离对齐端近到不足 FAB 半宽＋60dp 时，库的布局边距会先把 FAB 往里限，不按此式）；样式没设端边距时改按 FAB 中心距对齐端 60dp；center 时不平移、落在锚点水平中心）；样式声明移除内嵌海拔时不加阴影。
3. 底栏里的导航控件写 match_parent 时仍保留底栏容器的左右内边距与 Toolbar 的内容缩进（BottomAppBar 继承 Toolbar：应用没另设内边距和 contentInset、没有导航图标和菜单、从左到右布局时，material 1.7.0 起的 Material3 样式下子控件左侧让出 16dp、右侧 8dp；MaterialComponents 样式下左 16dp、右 0）；选中标签的行高、行数、图标间距和项内对齐按库样式或原版控件树取。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-5a7da0ade176aca8997d](../../../store/cases/case-5a7da0ade176aca8997d/3ccdd4bf602777aac56fec324b11bed6a2871dbadbd269ae6f9aeffa6d642519.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`3ccdd4bf602777aac56fec324b11bed6a2871dbadbd269ae6f9aeffa6d642519`
