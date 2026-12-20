# 用页内覆层承载 Activity 级 Dialog 时挂在覆盖整窗的宿主根，按钮行先按源取值定高再让分隔线撑满（平台 AlertDialog 的按钮条取平台样式或实测，不默认 48vp）

ID：`lesson-0a26e0cfc44a183d3a02` · 版本：5

[本主题](index.md)

## 何时使用

界面实现阶段，按项目已采用的页内覆层写法（条件渲染的全幅遮罩 + 卡片，或整屏浮层）改写 Android Dialog，确定覆层挂载层级与卡片、按钮行的高度约束时

## 适用情境

源弹窗由 Activity 创建（如 Fragment 中 new XxxDialog(getActivity(), ...)），样式继承 Theme.Dialog、windowIsFloating=true，布局是固定宽、wrap_content 高的卡片，按钮行内有 layout_height=match_parent 的竖分隔 View；触发按钮位于 Tabs 子页或嵌套组件内。 也包括按钮由 AlertDialog.Builder 的 setPositive/Negative/NeutralButton 生成、源布局里没有按钮行，按钮条外观来自主题的平台对话框样式。 也包括源端 Compose 全屏 Dialog（usePlatformDefaultWidth=false，如图片查看器）改成页面根 Stack 里条件挂载的整屏浮层，同一 Stack 中顶栏等兄弟设了 zIndex（源端 Modifier.zIndex）。 也包括 Compose AlertDialog/Dialog 写在页签页的 Composable 函数体里：调用写在页面内，弹窗仍是 Activity 内容视图之外的独立窗口、遮罩盖住整窗；目标页面是宿主 Navigation 里的 NavDestination，宿主在页面容器之外放顶栏、底栏或 FAB。

## 例外与边界

- 改用 openCustomDialog、bindSheet 等系统弹窗 API 时，遮罩由框架负责（openCustomDialog 默认挂在应用窗口根节点、蒙层盖整窗；levelMode 设为 EMBEDDED 时挂在页面内、蒙层按父节点约束显示；isModal 为 false 或 bindSheet 为跟手样式时默认无蒙层），按真弹窗写法处理

## 原因

覆层挂在触发按钮所在的 Tab 子组件里，遮罩只盖到该子组件区域，底部 Tab 栏仍亮、仍可点；覆层挂进了宿主根 Stack，但同一 Stack 里顶栏等兄弟设了 zIndex 而覆层没设时，兄弟先按 zIndex 叠放、相等才按声明顺序，顶栏仍画在覆层之上；按钮行不定高而只给分隔线 Stretch 时，Stretch 子项会把行和卡片撑到父容器全高。来源中写者已读到 Dialog 由 Activity 创建、Theme.Dialog 浮动窗口、卡片 wrap_content 与按钮行实测高度，宿主根 Stack 上也已挂过同类弹窗，仍把覆层写进 Tab 内；真机 dump 显示卡片撑成全高、dim 未盖住 Tab 栏，随后才改为宿主根挂载并给按钮行定高。平台对话框的按钮条高度不在应用源码里；经验摘要里的“按钮行先定高（48vp）”会被直接当作取值。

## 做法

1. 源弹窗属于 Activity 窗口时，覆层挂在覆盖整个窗口的宿主根容器（如主页根 Stack），不挂在触发按钮所在的子组件；子组件通过共享状态或回调请求宿主显示和关闭，返回键拦截也放在宿主。 挂到宿主根后列出同一 Stack 里设了 zIndex 的兄弟（如顶栏），在覆层这一 Stack 直接子节点上设高于它们的 zIndex：同一容器的兄弟 zIndex 大者在上、相等才按声明顺序，zIndex 不跨容器比较，覆层声明在后也压不过带 zIndex 的兄弟。 Compose AlertDialog/Dialog 不论调用写在哪个 Composable 里都按窗口级处理：页面是挂在宿主 Navigation 里的 NavDestination、覆层挂不到覆盖整窗的宿主根时，不在页面根 Stack 里自绘遮罩，改用窗口级弹窗 API 承载（如 openCustomDialog，默认挂在应用窗口根、蒙层盖整窗），弹层面板可沿用页内写法，源端的关闭回调接到弹窗的关闭路径。
2. 转换按钮行里 match_parent 高的分隔 View 时，先给所在 Row 确定高度：应用布局里的按钮取源按钮实测或由 padding 与字号计算；平台 AlertDialog 的按钮条取平台样式或源端实测（如 Holo 按钮条实测约 53.33dp，上方另有分隔线；平台样式只给按钮最小高 alert_dialog_button_bar_height：48dip，可用屏高 ≥720dp 时 54dip，Material 与 AppCompat 按钮条另有上下各 4dp 内边距），取不到标待核，不默认 48vp。再让分隔线 Stretch 或取 100%；不让未定高 Row 中的 Stretch 子项决定卡片高度。

## 可选检查

- 覆层写完用真机 dump 核两组 bounds：卡片高度接近源端实测，遮罩覆盖源 dim 覆盖的整个窗口（含底部 Tab 栏与设了 zIndex 的顶栏）。

来源支持：4 张卡 · 4 次迁移 · 4 个应用

## 来源（按需复核）

- [case-bf55dc1aedfb0f2a965e](../../../store/cases/case-bf55dc1aedfb0f2a965e/64bfcac10c7b33c934740edbacbee5aca4f0e086db8de44976d856a492206cc1.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`64bfcac10c7b33c934740edbacbee5aca4f0e086db8de44976d856a492206cc1`
- [case-ce4d0b414da4dc3e98b9](../../../store/cases/case-ce4d0b414da4dc3e98b9/ce58b9fc1a4ea8741e65c8d819f90b2216e4c7358a87b047d732e7a9d19d10c7.json) · 结论：diagnosis, recommendation:1
  卡片版本：`ce58b9fc1a4ea8741e65c8d819f90b2216e4c7358a87b047d732e7a9d19d10c7`
- [case-ed0c3a60e7342aa867b4](../../../store/cases/case-ed0c3a60e7342aa867b4/2cd09b6ecc39c171d4e3f0094aae63505079180d3e29302037ca2285d6a83226.json) · 结论：recommendation:5
  卡片版本：`2cd09b6ecc39c171d4e3f0094aae63505079180d3e29302037ca2285d6a83226`
- [case-fc010c42141943fb219e](../../../store/cases/case-fc010c42141943fb219e/aa9de214e8e597d5f9d78513346ad5fd7b43537862f481ec6e66c2c7aa575aad.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`aa9de214e8e597d5f9d78513346ad5fd7b43537862f481ec6e66c2c7aa575aad`
