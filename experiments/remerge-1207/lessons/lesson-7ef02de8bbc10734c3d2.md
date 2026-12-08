<!-- lesson-7ef02de8bbc10734c3d2 · 由 lesson-368c4592e4c7075c1871 那组卡重新归并 · 改写库里的 lesson-7ef02de8bbc10734c3d2 -->

# 源端在宿主页 show 的底部弹窗保持宿主可见，规定系统半模态时从弹窗入口打开

## 何时使用

规格映射、批准后的批量改造与页面接线阶段，源端在当前 Activity 或 Fragment 上打开底部弹窗时。

## 适用情境

源端 BottomSheetDialogFragment、贴底 DialogFragment 或 BottomPopupView 一类底部弹窗经 show 覆盖原页，目标却提供 STANDARD NavDestination 入口、在壳内容区内以可见性和 Stack 内嵌，或把批准的系统半模态映射改述为页内弹层。也包括面板内嵌的二级日历或选择器被插进受 layoutWeight 约束的正文。

## 例外与边界

- 既有路由必须保留且验收允许弹层占一条栈记录时，用透明 NavDestinationMode.DIALOG，显式实现点背景关闭和只退出该弹窗路由。有明确要求完全不入栈时用弹窗 API。
- 任务允许同页自绘且宿主根能覆盖所需范围时，可用根 Stack 顶层遮罩与底板并接返回。已批准系统半模态，或内容宿主嵌在壳里且面板须盖住壳时，走系统承载。

## 原因

标准路由跳转会改变可见页面，内容区的条件叠层受父容器几何约束。只给自绘组件补关闭信号，仍会漏掉底部弹窗所在的承载层与平台半模态交互。

## 做法

1. 由实际 show/dismiss、贴底高度和宿主可见性识别底部弹窗。目标若用普通 push 和 pop 模拟、在壳内容区用 Stack 画蒙层，或用 visible、PanGesture 与返回信号代替已批准的系统半模态，则按源弹窗和批准映射重接入口。
2. 批准系统半模态时，用项目已验证的 DialogHelper.showBindSheet 或 ArkUI bindSheet/openBindSheet。需要贴底时在 API 11 起显式选 SheetType.BOTTOM，按源初始高度和可用挡位配置。一个宿主多个独立 bindSheet 分配不同的已挂载节点，例如独立的 Column().width(0).height(0)，嵌在壳内容区但需要盖壳的弹层使用窗口级承载。
3. 源端贴底但需要自定义模态几何且没有指定系统 Sheet 时，用 openCustomDialog 的 DialogAlignment.Bottom 和源高度，按源保留全宽或内距。对接方调用弹窗入口。必须保留且允许入栈的旧路由只按 DIALOG 模式呈现，并落实宿主可见、遮罩和关闭，不沿用 STANDARD 推入。
4. 打开时传入源端的选中值和回调，源端选中即回填并 dismiss 时只交付一次结果且关闭本次弹窗，取消保留原值。源端选择后继续编辑的分支让面板保持原位。
5. 批量改造先按每个入口登记源基类、目标 API、遮罩、返回、拖动及结果，移交沿用这些具体项。逐条验收时对照同类已验证样板，保留其已满足的系统拖动与关闭，自己写脚本检查仍在用 STANDARD 路由或在宿主嵌 Stack 的入口。
6. 允许宿主根自绘的二级日历或选择器放到根 Stack 中与底板并列的上层，覆在底板和自绘键盘上，不插进受 layoutWeight 约束的正文。一级已经是窗口级半模态时，把二级挂在一级之上的弹窗层。

## 可选检查

- 检查宿主在面板显示时仍可见，返回或点背景只关闭面板，并核对二级日历的层级。

来源支持：4 张卡 · 4 次迁移 · 4 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 com.google.android.material:material 1.1.0 与 1.14.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 做法第 1、4 步〕Material BottomSheetDialogFragment.onCreateDialog 返回 BottomSheetDialog，其 dismiss 在可做隐藏动画时等待动画，否则走父类 dismiss。
- 〔做法第 2 步〕Stage 模型自 API 10 起，CommonMethod.bindSheet(isShow: boolean, builder: CustomBuilder, options?: SheetOptions): T 在已上树的组件绑定半模态，isShow 控制显示，builder 生成正文，单向绑定下拖拽关闭不会同步 isShow，API 18 起可用 !! 双向绑定。
- 〔做法第 2、5 步〕SheetOptions 的 preferType?: SheetType 自 API 11 起可用，SheetType.BOTTOM 选择底部样式；未指定 preferType 时小于 600vp 默认底部，600vp 至小于 840vp 默认居中，840vp 起默认跟手样式。
- 〔做法第 2、5 步〕底部半模态下未设 enableOutsideInteractive 时显示蒙层并阻止对下层交互；未设 shouldDismiss 或 onWillDismiss 时，平台处理点遮罩、系统返回和下拉等交互关闭，设 onWillDismiss?: Callback<DismissSheetAction>（API 12 起）时交由回调决定是否放行。
- 〔做法第 2 步〕Stage 模型自 API 12 起 UIContext.openBindSheet<T extends Object>(bindSheetContent: ComponentContent<T>, sheetOptions?: SheetOptions, targetId?: number): Promise<void> 与 closeBindSheet<T extends Object>(bindSheetContent: ComponentContent<T>): Promise<void> 以同一内容对象开关半模态，未给 targetId 时层级为 OVERLAY，不能选 EMBEDDED。
- 〔做法第 2、6 步〕SheetMode.OVERLAY 把半模态放在应用窗口根层，自 API 12 起可用；EMBEDDED 需要相应 page 或 NavDestination 已挂载，位于页面路由层。
- 〔做法第 3、4 步〕Stage 模型下，组件取 getUIContext().getPromptAction()，自 API 12 起 openCustomDialog(options: promptAction.CustomDialogOptions): Promise<number> 返回 id，closeCustomDialog(dialogId: number): void 按 id 关闭，options.builder 必须以箭头函数调用当前组件的内部 @Builder。
- 〔做法第 3、4 步〕Stage 模型自 API 12 起，持有 UIContext 的调用方可从 @kit.ArkUI 导入 ComponentContent，调用 PromptAction.openCustomDialog<T extends Object>(dialogContent: ComponentContent<T>, options?: promptAction.BaseDialogOptions): Promise<void> 与 closeCustomDialog<T extends Object>(dialogContent: ComponentContent<T>): Promise<void>，根据同一个内容对象开关该弹窗。
- 〔做法第 3 步 / 例外与边界〕自 API 11 起 NavDestinationAttribute.mode(value: NavDestinationMode): NavDestinationAttribute 默认 STANDARD，DIALOG 默认透明且进出栈时保持下层 NavDestination 的可见性和 onShown/onHidden，API 17 起可用 onActive/onInactive 表达下层激活态，DIALOG 自 API 13 起支持系统转场。
- 〔做法第 3 步〕openCustomDialog 的 BaseDialogOptions.alignment?: DialogAlignment 可选 DialogAlignment.Bottom，百分比 height 以所在窗口高度扣除安全区后的范围为参照。
- 〔例外与边界 / 做法第 5、6 步〕壳的标题栏与底部导航位于内容区之外时，内容 Stack 里的排序覆盖层只出现在二者之间。
- 〔原因 / 做法第 6 步〕CommonMethod.zIndex(value: number): T 的层级只在同容器兄弟间有效；父容器尺寸确定时，CommonMethod.layoutWeight(value: number | string): T 在 Row、Column 或 Flex 中分配主轴剩余空间。
