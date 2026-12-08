<!-- lesson-8117a3de6ca521b0ffac · 由 lesson-368c4592e4c7075c1871 那组卡重新归并 · 新建 -->

# Android 上下文菜单按调用是否传坐标选择弹窗层，点击保留居中标题图标，触点长按保留锚定

## 何时使用

规格提取与界面实现阶段，迁移 Android View 体系的 ContextMenu 入口时。

## 适用情境

同一 View 可能注册 registerForContextMenu，同时点击时显式调 Activity.openContextMenu(view)，也可能在触摸长按时经 View 的坐标分支弹出。目标把点击统一绑到锚定菜单、漏掉长按或省掉居中列表的标题图标。

## 例外与边界

- 无坐标长按或键盘触发最终走 showContextMenu() 时使用无坐标的居中分支。显式长按监听器已消费的入口按该监听器实现。

## 原因

Android 根据是否有触点选择对话框或浮动菜单。用同一个锚定组件代替两条路径会合并这些交互，普通菜单项也不会自动获得 Dialog 的标题槽。

## 做法

1. 从源调用判定点击显式 openContextMenu(view)/showContextMenu() 与长按经 showContextMenu(x, y)，遇到目标把两者合为 bindMenu 或只剩点按时恢复两个触发入口。
2. 无坐标入口在当前页调用 openCustomDialog 并设 alignment: DialogAlignment.Center，展示实际可见菜单条目。setHeaderView 用自定义头，否则保留源 setHeaderTitle、setHeaderIcon。没有可见菜单项时保持关闭。
3. 带坐标且需要跟随触点的长按入口在原 View 对应节点挂 bindContextMenu(builder, ResponseType.LongPress)，省略 placement 和箭头设置以随触点弹出。自定义内容复用菜单条目与动作。源端右键确实走同一坐标分支时接其右键触发，保留源触点定位。
4. 把点击、长按的菜单项接到源端同一选择分派，对话框关闭后再启动二级确认。分别验收居中标题图标、长按位置、点外与系统返回。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 做法第 1 步〕Activity.openContextMenu(view) 调用无坐标的 View.showContextMenu()；当应用未消费长按时，View.performLongClickInternal 在 x 与 y 都有效时调带坐标的 showContextMenu(x, y)，否则调无坐标版本。
- 〔做法第 1、2、3 步 / 例外与边界〕DecorView 在坐标有效时用 ContextMenuBuilder.showPopup，在无坐标时用 showDialog，两条路径都先填充菜单且有可见项才弹出；无坐标的 MenuDialogHelper 使用 AlertDialog，优先采用 headerView，否则使用 headerIcon 及 headerTitle。
- 〔做法第 2 步〕Stage 模型下，组件取 getUIContext().getPromptAction()，自 API 12 起 openCustomDialog(options: promptAction.CustomDialogOptions): Promise<number> 返回 id，closeCustomDialog(dialogId: number): void 按 id 关闭，options.builder 必须以箭头函数调用当前组件的内部 @Builder，居中场景的 alignment?: DialogAlignment 可设 DialogAlignment.Center。
- 〔做法第 3 步〕CommonMethod.bindContextMenu(content: CustomBuilder, responseType: ResponseType, options?: ContextMenuOptions): T 自 API 8 起在子窗显示自定义菜单，LongPress 对应触摸长按、RightClick 对应右键，未设 placement 或箭头时默认跟随触点；自 API 12 起 isShown 重载按 placement 定位，与触点无关。
- 〔做法第 4 步〕Stage 模型自 API 12 起，BaseDialogOptions.autoCancel?: boolean 未设时默认为 true 并允许点击遮罩关闭，设 false 屏蔽这条路径；onWillDismiss?: Callback<DismissDialogAction> 拦截按返回、侧滑、ESC 或点遮罩等交互关闭，其中按返回、侧滑、ESC 为 DismissReason.PRESS_BACK，点遮罩为 TOUCH_OUTSIDE，调用 action.dismiss() 才在该回调放行。
