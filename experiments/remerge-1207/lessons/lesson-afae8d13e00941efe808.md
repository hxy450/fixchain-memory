<!-- lesson-afae8d13e00941efe808 · 由 lesson-cf018b76af68b4c00895 那组卡重新归并 · 改写库里的 lesson-afae8d13e00941efe808 -->

# 源端遮罩挡住底页、面板子控件可交互时，弹层祖先用 Default，自绘由叶子遮罩拦截，框架模态用内置蒙层

## 何时使用

实现页内模态浮层、或把它改成带框架蒙层的自定义弹窗或半模态时，为遮罩和交互容器设置触摸命中。交互无响应、回归受阻、界面风险待验或接口失败待归因时，按对应步骤复现和验证。

## 适用情境

源端用全屏空 clickable、可点击的 Android View 或点外关闭遮罩拦截底页，覆盖层内仍有可点、可拖或可滚内容。目标自绘 Stack 或框架弹窗的宿主、内容根、内层容器为防穿透设了 Block（含显隐表达式或拦截回调返回值）。也适用于已有 onClick 却无响应、整片控件失灵而命中和尺寸都待定、UI 测试在 Ability 启动时超时、宿主不可达、数据未加载、界面风险缺运行条件，或目标返回 404、静默响应而源端当前账号可能根本不发请求的缺陷验证。

## 例外与边界

- 源端允许背景交互时，按源端选透传形态。页内上层自身及子节点还要参与测试时用 Transparent，纯装饰叶子自身也无须响应时用 None。
- 源端明确要求隐藏态整棵子树停止命中、或要求拦住父节点但保留子节点时，分别按隐藏和父级拦截契约处理。API 20 起 Stage 模型的 BLOCK_DESCENDANTS 与 BLOCK_HIERARCHY 分别对应这两种用途。

## 原因

触摸测试先决定哪些节点能收到事件。祖先上的 Block 会跳过后代测试，点击、拖动和滚动可同时失效，外观却能与尺寸约束出错相同。自绘蒙层和框架模态各有独立的背景拦截范围。未复现、一次改动多个原因或以修改前已经成立的结构断言交付，会把候选原因误记成已验证结论。

## 做法

1. 源端靠遮罩挡背景、目标却把 Block 放在可交互子树的祖先上时，沿宿主、内容根到控件找到静态 Block、显隐分支或 onTouchIntercept 的 Block 返回值，故障已出现时先按第 4 步复现。把仅为挡背景的分支改为 HitTestMode.Default，或移除这项配置以回到默认值，保留弹层的显示开关以及已正确分工的拦截层。
2. 页内 Stack 保留覆盖原拦截区的独立叶子遮罩，放在内容面板下方、底页上方。遮罩需要点外关闭或空操作时用 Default 加对应 onClick，纯拦截叶子可用 Block，源端要求面板空白点击也留在面板内时为 Default 面板留空 onClick，子控件保持自己的点击。
3. 应用内模态 showCustomDialog 或 PromptAction.openCustomDialog 用 isModal: true 挡底页并按源端约定设 autoCancel，底部或居中的 showBindSheet、bindSheet 或 openBindSheet 在 API 11 起用 enableOutsideInteractive: false，API 12 起若源端点外只拦截则在 onWillDismiss 的 DismissReason.TOUCH_OUTSIDE 分支跳过 dismiss()，其余退出按原契约处理。框架蒙层覆盖原拦截区后，删掉重复的自绘遮罩和宿主仅为它设置的整条显隐命中表达式，内容根用 Default。
4. 用 hdc shell uitest uiInput click x y 复现无响应，先用 dumpLayout 确认弹层及控件是否出现，再结合触摸日志和回调入口区分未命中与回调未改变状态。日志出现 Touch test result is empty 时沿祖先链查 Block，控件树有该属性时核运行值，确认触摸可达后再调尺寸约束，每次只变一处并复测、记录结果。
5. 修完或换承载后，在设备上点面板内有独立动作的子控件，分别验证勾选、整行点击、滑杆或滚动等原有动作，并验证遮罩挡底页及点外按源端约定处理。发现一处把 Block 加到交互祖先后，自己写脚本在同类弹窗或浮层批量找 Block 及回调返回值，只看报出的交互祖先与重复遮罩。
6. UI 测试卡在 Ability 启动时，用可操作的设备会话执行 uitest 点击和 dumpLayout，以标题、日期等可见状态作修改前失败、修改后通过的 RED/GREEN 断言。编译或设备验证受阻、宿主不可达、数据未加载时标为未验证并回流，按实际覆盖范围报告静态检查。
7. 只可在界面观察且已点名的风险项列入验证阶段必测，或在收尾前做真机或模拟器往返验证。以实际观察结果更新验收清单。
8. 诊断接口 404 或静默返回时，先按当前账号的地区、用户类型和新用户门控核源端调用条件，再用源端真机复跑同一账号和操作并抓请求对照。条件不具备时将接口归因留为待对照。

来源支持：8 张卡 · 4 次迁移 · 3 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台源码 android-36.1，Compose Foundation 与 UI 1.0.0、1.11.1（BOM 2026.05.00 对应）、1.13.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 做法第 1、2 步〕Compose 启用的 Modifier.clickable 在正常命中的触屏轻敲中处理按下和抬起，即使 onClick 是空实现也是如此，indication 为 null 只去掉指示效果。
- 〔适用情境 / 做法第 1、2 步〕Android ViewGroup 未拦截普通单指按下且触点在多个可收指针的子 View 重叠区时，从靠前显示的子 View 尝试派发，普通已启用的可点击遮罩 View 消费该按下后，下面的兄弟 View 不会成为同一次触摸的目标。
- 〔标题 / 做法第 1、2 步〕ArkUI 应用组件自 API 9 起可用全局方法 hitTestBehavior(value: HitTestMode): T，未设属性且无回调覆盖时默认为 Default，自身和子节点可测试，自身命中时阻塞所覆盖的较低兄弟，Stack 上层节点采用默认模式且其子节点命中时也阻塞重叠的下层节点，Default 本身不屏蔽祖先。
- 〔原因 / 做法第 1、4 步〕节点取 HitTestMode.Block 时自身参与测试并屏蔽子节点测试，自身命中时也阻塞兄弟与祖先节点的测试。
- 〔何时使用 / 做法第 1、5 步〕Stage 应用自 API 12 起可用全局方法 onTouchIntercept(callback: Callback<TouchEvent, HitTestMode>): T，在按下触发的触摸测试中以返回值设置命中模式，因此返回 Block 和静态设 Block 一样会屏蔽子节点。
- 〔例外与边界〕Transparent 允许自身和子节点参与，且不阻塞较低兄弟，None 跳过自身但仍允许子节点参与，Stack 上层子节点已经命中时须由上层节点的 Transparent 让下层继续测试。
- 〔例外与边界〕Stage 应用从 API 20 起可用 HitTestMode.BLOCK_DESCENDANTS 让自身和所有后代退出测试而不影响祖先，也可用 HitTestMode.BLOCK_HIERARCHY 让自身及子节点参与测试并阻止较低优先级的兄弟及父节点参与。
- 〔做法第 2 步〕ArkUI 应用自 API 7 起可用全局方法 onClick(event: (event: ClickEvent) => void): T 注册点击，触屏点击遵循命中及触摸分发，父子都按普通优先级绑定同类点击时，触点落在已命中的子组件上由子组件先响应。
- 〔做法第 3 步〕Stage 应用可由 UIContext.getPromptAction(): PromptAction 获得实例，自 API 12 起可用 openCustomDialog(options: promptAction.CustomDialogOptions): Promise<number> 按构建器打开，或用 openCustomDialog<T extends Object>(dialogContent: ComponentContent<T>, options?: promptAction.BaseDialogOptions): Promise<void> 按内容节点打开，前者返回弹窗 ID。
- 〔做法第 3 步〕Stage 应用内的 BaseDialogOptions.isModal?: boolean 未设时为 true，模态蒙层阻止覆盖区域向底层透传并在未另设 maskRect 时覆盖应用窗口，设 false 时无模态蒙层且周围控件可交互。
- 〔做法第 3 步〕应用内自定义 Dialog 的 BaseDialogOptions.autoCancel?: boolean 自 API 12 起可设，未设或设为 true 时点蒙层触发关闭，设为 false 时点蒙层不会触发关闭，已注册的 onWillDismiss 可接管交互式关闭。
- 〔做法第 3 步〕Stage 应用的 bindSheet(isShow: boolean, builder: CustomBuilder, options?: SheetOptions): T 自 API 10 起可用，UIContext.openBindSheet<T extends Object>(bindSheetContent: ComponentContent<T>, sheetOptions?: SheetOptions, targetId?: number): Promise<void> 自 API 12 起可用，两种承载都以 SheetOptions 配置半模态蒙层。
- 〔做法第 3 步〕Stage 半模态的 SheetOptions.enableOutsideInteractive?: boolean 自 API 11 起可设，设 false 时显示蒙层且下层不能交互，设 true 时下层可交互且不显示蒙层、maskColor 无效，未设时底部和居中形态默认拦截、跟手形态默认可交互。
- 〔做法第 3 步〕Stage 半模态自 API 12 起可设 SheetOptions.onWillDismiss?: Callback<DismissSheetAction>，reason 为 DismissReason.TOUCH_OUTSIDE 时代表点蒙层，dismiss: Callback<void> 触发关闭，在两个关闭回调 onWillDismiss 和 shouldDismiss 均未注册时，点蒙层等交互式退场由系统直接关闭。
- 〔原因 / 做法第 4、5 步〕设备上，页内全屏 Stack 的根取 HitTestMode.Block 时，面板内选项点击和滑动无响应。
- 〔原因 / 做法第 3、4 步〕设备上，应用内 isModal 为 true 的自定义弹窗在内容根 Column 取 HitTestMode.Block 时，按钮点击未命中，控件树可见该祖先，日志显示 Touch test result is empty。
- 〔原因 / 做法第 3、5 步〕设备上，框架底部半模态的内容祖先仍取 HitTestMode.Block 时，面板内的勾选项和可点行同时无响应。
- 〔做法第 4、6 步〕在 HDC 可操作的设备会话中，hdc shell uitest uiInput click point_x point_y 注入坐标单击，hdc shell uitest dumpLayout 获取控件树 JSON，命令文档列明控件树和额外属性选项但未承诺输出 hitTestBehavior。
