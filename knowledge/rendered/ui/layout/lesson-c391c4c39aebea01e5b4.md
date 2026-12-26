# BottomAppBar 带 FAB 时按库样式链定内嵌与对齐：embed 模式 FAB 放在导航行内、不自加阴影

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 material 1.5.0～1.14.0（含 1.14.0-alpha05，资源与源码）；appcompat 1.0.0、1.7.1、1.8.0；coordinatorlayout 1.0.0、1.1.0、1.3.0（源码与资源）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1、2 步〕Widget.Material3.BottomAppBar 在 material 1.7.0～1.14.0 里：fabAnchorMode=embed、removeEmbeddedFabElevation=true、fabAlignmentMode=end、fabAlignmentModeEndMargin=16dp、左右内边距 4dp、menuAlignmentMode=start、elevation 3dp、minHeight 80dp（应用主题、样式和布局没另设时）。
- 〔做法第 1、2 步〕其他情况不内嵌：material 1.5.0、1.6.0 的 Widget.Material3.BottomAppBar 没有 embed 与端边距设置（FAB 按凹槽 cradle 方式、居中）；Widget.MaterialComponents.BottomAppBar 是 cradle、居中、高 56dp；Widget.Material3.BottomAppBar.Legacy 是 cradle、居中、不去 FAB 阴影。embed 模式自 material 1.7.0 起有。
- 〔适用情境 / 原因 / 做法第 1 步〕layout_anchor 可以指向 CoordinatorLayout 的任意后代：指向 BottomAppBar 内部子控件时，CoordinatorLayout 仍把这个 FAB 记为依赖 BottomAppBar 的视图，BottomAppBar 照样按自己的 fabAlignmentMode、fabAnchorMode 摆放它。
- 〔原因 / 做法第 2 步〕BottomAppBar 在首次布局 FAB 时改写它的 anchorGravity（embed 为锚点底边居中、cradle 为顶边居中），布局里写的 layout_anchorGravity 被覆盖；embed（material 1.7.0 起）且 removeEmbeddedFabElevation=true 时，库同时把 FloatingActionButton 的 elevation 与 compatElevation 置 0，静止时没有阴影（ExtendedFloatingActionButton 不做这一步）。
- 〔做法第 2 步〕material 1.7.0 起，embed 加 end 对齐、样式设了 fabAlignmentModeEndMargin、从左到右布局、底栏贴在 CoordinatorLayout 底部、FAB 没设 layout_margin 与 layout_gravity 时，FAB 右边距＝fabAlignmentModeEndMargin＋右侧系统内边距−（锚点水平中心−底栏水平中心）；没有系统内边距、锚点底边即底栏底边时 FAB 在底栏高度内垂直居中。锚在底栏本身且无系统内边距时，右边距就是 fabAlignmentModeEndMargin（Widget.Material3.BottomAppBar 默认 16dp）。上式要求锚点水平中心距右缘不小于 FAB 半宽＋60dp＋右侧系统内边距：锚点更靠右时，库给 FAB 设的右 layout_margin（系统内边距＋60dp）先把布局位置往左限住、再平移，右边距比上式大。样式没设端边距时改按固定偏移摆放：锚在底栏本身时 FAB 中心距右缘 60dp（加右侧系统内边距）。
- 〔做法第 3 步〕BottomAppBar 继承 Toolbar，内部子控件还要让出内容缩进：应用样式和布局没另设时 contentInsetStart 默认 16dp（有导航图标时用 contentInsetStartWithNavigation）、contentInsetEnd 默认 0。没有导航图标和菜单、从左到右布局时，material 1.7.0 起的 Widget.Material3.BottomAppBar（左右内边距 4dp）里 match_parent 子控件左侧缩 16dp、右侧缩 8dp（宽为底栏宽−24dp，中心比底栏中心右移 4dp）；左右内边距为 0 的样式（MaterialComponents，及 1.5.0、1.6.0 的 Material3）左侧缩 16dp、右侧不缩。
- 〔做法第 3 步〕Material3 样式的 BottomAppBar 里放 match_parent 底部导航控件、FAB 锚在该控件上时，原版模拟器上：导航行左内缩 16dp、右内缩 8dp，FAB 在 80dp 导航行内垂直居中、距右缘 12dp、没有阴影。
- 〔做法第 3 步〕Widget.Material3.BottomNavigationView（material 1.14.0，应用没另设时）：最小高 80dp，项内边距上 12dp、下 16dp，选中指示器 64×32dp、与标签间距 4dp，图标 24dp，标签用 textAppearanceLabelMedium（12sp、行高 16sp、medium 字重），选中项标签另默认加粗（itemTextAppearanceActiveBoldEnabled 默认 true），项内容靠上居中（itemGravity=TOP_CENTER）。
- 〔做法第 3 步〕底部导航标签行数随版本和样式而定：material 1.13.0、1.14.0 的 labelMaxLines 默认 1（超出省略），1.14.0 的 Widget.Material3Expressive.BottomNavigationView 设为 999（可换行）；1.12.0 及更早的 NavigationBarView 没有这个属性。
- 〔做法第 3 步〕ArkUI Text 默认自动换行，限一行要写 maxLines(1)；lineHeight 传数字时单位为 fp，不大于 0 时按字体自适应。
- 〔做法第 2、3 步〕Row 的 alignItems 默认 VerticalAlign.Center（子组件垂直居中），可设 VerticalAlign.Top、Center、Bottom。
