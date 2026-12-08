<!-- lesson-b1006cf9981e5ff9bb2d · 由 lesson-368c4592e4c7075c1871 那组卡重新归并 · 改写库里的 lesson-b1006cf9981e5ff9bb2d -->

# Compose 锚定或居中 Popup 菜单保持无遮暗，级联在原位切层，保留 Surface 明暗与阴影参数

## 何时使用

规格映射、共享菜单实现和宿主接线阶段，把 Android Compose 下拉或居中 Popup 菜单迁为 ArkUI 时。

## 适用情境

源端 Material3 DropdownMenu、cascade 级联菜单、基于 Popup 的居中菜单或偏好行 DROPDOWN_MENU，目标使用蒙灰遮罩的普通 Stack、固定 top/right、平铺选项，或省掉了 Popup 中 Surface 的 tonalElevation。

## 例外与边界

- 源端为有暗化模态的 Compose Dialog 时按窗口对话框承载。
- 源端 Popup 未启用 focusable 时保留其非焦点行为，返回键与点外按 PopupProperties 及源处理分支映射。

## 原因

组件树中的菜单没有原弹窗层的定位和关闭语义，灰遮罩改变了源 Popup 的外观。Surface 的 tonalElevation 会影响容器色，shadowElevation 用于投影。

## 做法

1. 从 Popup 的 alignment、锚点所在 Box、焦点与关闭属性识别源形态。发现目标加灰遮罩、定死偏移或用 Stack 普通子节点时，把规格落实为锚定或窗口居中、透明关闭层和源点外/返回行为，锚定注明菜单顶接触发器底及起末端对齐，级联注明原位切层、返回 Header 以及源宽度规则。
2. 锚定菜单用 bindMenu 绑触发 View，偏好下拉绑该行，按源端布局方向选择对齐。必需自绘的锚定层保持透明并跟随实测锚点。屏幕居中且点外需被消费时，用 openCustomDialog 的 DialogAlignment.Center 承载，自定义内容保持透明外壳，通过 isModal 和透明 maskColor 截获点外，在 onWillDismiss 按源返回或点外调用关闭。
3. 透传源调用者的 Surface 颜色、tonalElevation 与 shadowElevation。按深浅 ColorScheme 各自解析 tonalElevation 影响后的颜色并用主题资源，投影用源 shadowElevation，与 tonalElevation 分别处理。
4. 级联菜单在一个容器里前进、返回与替换当前层，Header 负责回上一级。bindMenu 自定义内容内轻点即导致关闭时，在子菜单入口与返回 Header 的 onTouch 中 stopPropagation，保留它们的点击回调。
5. 采用已有菜单前用本次源定位、点外和遮罩对照。规格若声称当前容器做不到级联，先用既有的单容器原位切层方案验证。

## 可选检查

- 分别验证无遮暗的居中菜单与锚定菜单、按返回或点外关闭，以及层内前进和返回。

来源支持：3 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 androidx.compose.ui:ui-android 1.5.0 与 1.13.1，androidx.compose.material3:material3-android 1.2.0 与 1.5.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 例外与边界 / 做法第 1、2 步〕Android Compose Popup 以独立的 WindowManager 布局承载，默认无变暗；PopupProperties 的 dismissOnClickOutside、dismissOnBackPress 未覆盖时为 true，返回关闭要求 Popup 可获焦，而 focusable 未设置时为 false。
- 〔做法第 2、4 步〕CommonMethod.bindMenu(content: Array<MenuElement> | CustomBuilder, options?: MenuOptions): T 自 API 7 起通过组件点击打开锚定菜单，支持 CustomBuilder 内容；点击菜单内容区一般会自动隐藏。
- 〔做法第 2 步〕Stage 模型下，组件取 getUIContext().getPromptAction()，自 API 12 起 openCustomDialog(options: promptAction.CustomDialogOptions): Promise<number> 返回 id，closeCustomDialog(dialogId: number): void 按 id 关闭，options.builder 必须以箭头函数调用当前组件的内部 @Builder，居中场景的 alignment?: DialogAlignment 可设 DialogAlignment.Center。
- 〔做法第 2 步〕Stage 自定义弹窗自 API 12 起使用 BaseDialogOptions.isModal?: boolean 及 maskColor?: ResourceColor，isModal 为 true 时蒙层区域阻止向下传递事件，设置透明 maskColor 可保留事件隔离且不压暗画面；isModal 为 false 时无蒙层且周边可交互。
- 〔做法第 2 步〕Stage 模型自 API 12 起，BaseDialogOptions.autoCancel?: boolean 未设时默认为 true 并允许点击遮罩关闭，设 false 屏蔽这条路径；onWillDismiss?: Callback<DismissDialogAction> 拦截按返回、侧滑、ESC 或点遮罩等交互关闭，其中按返回、侧滑、ESC 为 DismissReason.PRESS_BACK，点遮罩为 TOUCH_OUTSIDE，调用 action.dismiss() 才在该回调放行。
- 〔做法第 3 步〕当 Material3 Surface 的颜色等于当前 ColorScheme.surface 且启用 tonal elevation 时，使用含父层的 tonalElevation 计算表面色；shadowElevation 单独决定阴影，普通 Surface 的两项参数都未设置时均为 0dp。
- 〔做法第 1、2 步〕bindMenu 采用 ContextMenuOptions 的 placement 分支时未指定位置取 Placement.BottomLeft；API 20 起 ContextMenuOptions.mask?: boolean | MenuMaskType，应用未指定时按有无预览决定，有预览时显示遮罩，无预览时不显示。
