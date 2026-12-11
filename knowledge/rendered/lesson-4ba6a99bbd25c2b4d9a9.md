# 框架或 AppCompat 菜单有 ifRoom 时，按可见项分配栏位并用生效主题锚定溢出

## 何时使用

框架 Holo ActionBar 有 showAsAction=never 或 ifRoom 溢出项，而规格直接套 Menu/MenuItem，目标面板只改底色和字色、默认圆角或点击返回退页时适用。 源菜单项有图标，或长按链接、条目时打开一组操作。目标出现 `MenuItem({ startImage: … })`、`uiContext.openMenu/closeMenu`，或对话框选项里的 `title` 替代了内容标题。 源 onCreateContextMenu 有标题、选择态守卫和按条目的操作规则，目标长按直接选中、漏标题、改顺序，或页面区段改成底部菜单。 源 showAsAction=ifRoom 或 always 且已有图标，目标全塞进溢出。源 checkable，目标只写 selected 而未显示勾选时也适用。 同一已登记 View 既可由无坐标 openContextMenu 点击，也可长按按触点弹出时，按源两条分支。AppCompat 支持菜单只写 android:showAsAction 却被目标放到工具栏时也适用。 AppCompat 溢出或 PopupMenu 中的资源标题会随语言变长，目标把某张截图的最小显示宽写成固定 width 时也适用。 同一 AppCompat 菜单在选项菜单和 StandaloneActionMode 之间复用、存在未声明项，或溢出分支丢子菜单箭头或标准子菜单标题时也适用。 源框架 ActionBar 在旋转或可用尺寸变化后重分 always、ifRoom 和溢出；目标只在普通函数读 display/getDefaultDisplaySync，或 ForEach 按下标和显示标志复用节点时也适用。 框架 Material 菜单把所有带图标的 ifRoom 项写进上栏，或把默认 Material 溢出画成贴栏下的白框时也适用。

## 适用情境

用于原生菜单项和自定义长按操作表。根据是否有可挂载的菜单锚点，以及现有 SDK 是否声明动态菜单 API，保留触发、选项和关闭语义。

## 例外与边界

- 现有锚定菜单已保留触发位置、图标、操作和关闭时沿用。把操作表替成对话框的分支仅用于允许模态呈现的源契约。

## 原因

菜单分流决定哪个动作进入栏位，宿主、锚点和有效主题决定另一层面板的外形和关闭。按名称直接套组件会丢行分隔与位置，可能让点外或按返回触发下层。 截图里的最短菜单宽可能只是条目 minWidth。按有效项测量的源菜单会随译文、图标或快捷键长大，固定宽会提早截断或折行。 框架分配的输入是当前配置和项尺寸，普通读取屏幕不会触发 ArkUI 重建。改变上栏子集后相同位置可能已是另一个操作，按索引复用会留下旧图标及处理器。

## 做法

1. 先辨认源打开方式及承载。框架 Holo／Material ActionBar 溢出按生效 actionOverflowMenuStyle 锚定。看到 ifRoom 一律上栏、栏位固定或 Material 面板贴栏下时按第 7 步落实。源图文项位置和 checkable 分别按第 2、8 步，看到 startImage 或在 UIContext 直接调菜单方法也按对应分支。长按先产生标题和选项时按第 3–5 步接回列表，实际有触点的用锚定分支，无坐标开法保留源居中或模态形态。 AppCompat 弹出菜单宽写成一档常数或随译文折成多行时，按第 7 步末段的内容约束实现。 XML 有 showAsAction、orderInCategory 或嵌套 menu 时，规格和实现把它们与组、动态可见状态及实际 inflater 一起交给第 7 步，常规菜单和 CAB 重新分配各自的动作位。 源有 showAsAction 而目标按固定配额、非响应式尺寸或槽位键画动作时走第 7 步。
2. API 9 起用 `MenuItem({ content, startIcon })` 绑定前导图，末尾图用 `endIcon`。原图为 Symbol 时，Stage API 12 起使用 `symbolStartIcon` 或 `symbolEndIcon`。保留菜单项的实际动作。
3. 源有可挂载的长按锚点时，用 `bindContextMenu(菜单Builder, ResponseType.LongPress)` 绑定在实际命中的节点。只有项目 SDK 确实声明 `PromptAction.openMenu/closeMenu` 且有有效目标节点时才用 `getPromptAction()` 得到菜单操作对象，并用同一 `ComponentContent` 打开、关闭。 Android 的长按实际传坐标时按触点一侧呈现并保留触发节点。没有坐标仍用实际源模态形态。
4. 源允许模态操作表且目标没有合适的菜单宿主时，Stage API 12 起用 `this.getUIContext().getPromptAction().openCustomDialog({ builder })`。在 Builder 内画标题和选项，按返回的 ID 调用 `closeCustomDialog(dialogId)` 并执行该选项的原动作。 源区段要求整窗居中时，由有效窗口宿主打开并使用居中卡。 源点击用无坐标 Activity.openContextMenu 且实际为居中菜单时，使用居中模态列表，标题、标题图标或自定义头随内容呈现。
5. 按完整 onCreateContextMenu、准备函数和菜单 XML 写出条目动作、标题和顺序。已有等价准备函数则直接复用。先按源在选择态阻止长按菜单，按条目与子类守卫合并可见性，宿主支持多选且用户点该项才入多选。仅待后续接线时显式登记菜单入口和前置条件。
6. 执行前有当前条目/队列成员校验时，动作从源同一分支回读再执行。条目可能已移除时让失效结果按源处理。
7. 按实际 inflater 读 showAsAction：框架读 android:showAsAction，AppCompat SupportMenu 读 app:showAsAction。无有效属性或 setShowAsAction 覆写时，AppCompat 常规 MenuBuilder 为 NEVER，StandaloneActionMode 为 IF_ROOM。按有效 orderInCategory 与框架 category 排序保留可见项，传 showAsAction、顺序、组、实测项宽和展开状态给同一共享栏，分配按参考的实际 Presenter 分支。 配额或可用宽随配置变化时，首显读取承载窗与源等价的配置，订阅窗口尺寸及相关方向变化，把当前宽高、所需最小宽和测量输入写到 @ComponentV2 的 @Local / @Param 或同等可观察状态，使动作数组直接读取；退出时解除该窗口订阅。 上栏和溢出 ForEach 以跨次刷新唯一的命令 ID 或资源/数据实体 ID 为键，分组时加稳定路径；显示标志、快捷键和位置不能充当项身份。never 或无上栏位的 collapseActionView 项按源进溢出。Holo 图文动作按 withText 生效条件，android-36.1 常规窄竖屏为图标，宽≥480dp 或横屏可并列 12sp 粗体大写字。以实际溢出钮逻辑末端为锚。Holo 默认在锚点下方，Material 的默认 Overflow 样式重叠锚点，横向偏移按实际锚点和 −4dp 样式值，实际可见的上沿和边缘按源取样，弹框底按当前 popupTheme 的 colorPopupBackground、投影按 popupElevation。普通 showAsDropDown 下拉按自身生效的 overlapAnchor 摆放。系统 Menu 不能还原框体、分线或位置时用页内叠层，点外和返回优先只关闭该层，动作与关闭守卫按源保留。AppCompat 标准或级联菜单按实际锚点，用最宽可见行与参考算 constraintSize({ minWidth, maxWidth })，窗口较窄时同步夹低 minWidth，背景内缘另算。原行跑马灯时设 TextOverflow.MARQUEE，静态单行设 maxLines(1)，源有尾省略时加 TextOverflow.Ellipsis。
8. 源可勾选项在 ArkUI MenuItem 上用 selected(源当前选中值) 加 selectIcon(true) 显示默认对勾。有源定制勾选图则按支持的重载绑定。点击仍按源切换单项或组内状态。 嵌套 menu 在溢出列表保留子菜单箭头。由 StandardMenuPopup 中的项打开子菜单时保留其有效标题头，直接动作键打开按源默认省标题，级联模式保留相邻列表和自身标题规则。若同窗 CAB 显示时源实际有顶区 status guard，用有效状态栏 inset 与源明暗外观绘制该层，只在本次 CAB 可见时显示，并在源遮住 Toolbar 投影时同步隐藏投影。 AppCompat 1.7.1 未另覆写 guard 资源的浅状态栏外观取 #FFFFFFFF，其它外观取 #FF000000，用日夜主题对应资源承载。

## 可选检查

- 量本次最宽译文的行盒，不只核仍贴下限的一种语言。核长标题会随内容扩宽且有效单行策略、锚点与关闭路径仍正确。
- 用一次会改变上栏子集的旋转或窗口缩放，核新旧图标、动作及溢出顺序；点击换槽后的两项确认触发各自的命令。
- 分别打开一次 Holo 栏下溢出或 Material 重叠溢出对应的当前分支，量面板可见边、底色与投影，核退出只收当前菜单及换槽后的动作。

## 参考

- 默认 Holo ActionBar 溢出面板：内容宽最小 196dp，随最长项、弹层可用宽约束，行高 48dp、标题 18sp、逻辑两侧各 16dp。按 actionOverflowMenuStyle 走 popupMenuStyle，取暗／浅 9-patch 菜单框带边与投影（暗基底 #FF303030，浅 #FFEFEFEF）。源有行分隔时按实际 drawable 及设备密度保留。源溢出锚在按钮逻辑末端，默认 style 横纵偏移 0dp，九宫格透明缘和可用空间形成实际可见偏移。
- AppCompat 默认条目盒，浅深同档：minWidth=196dp。测宽上限取 max(源 popup Context 的 DisplayMetrics 宽的一半, abc_config_prefDialogWidth)，其中 sw≥600dp 为 580dp，否则 large 为 440dp，其余为 320dp。内容盒取最宽可见行（含真实内距和图标等占位）夹入上述区间，再与当前窗口实际能摆放的内容宽取较小值，弹层背景若有 padding 另计。
- AppCompat 默认 ActionBarPolicy 动作键配额按顺序取第一条命中。最小宽或当前宽 >600dp，或宽高严格超过 960×720dp 或 720×960dp → 5。否则当前宽 ≥500dp，或宽高严格超过 640×480dp 或 480×640dp → 4。否则当前宽 ≥360dp → 3，其余 → 2。Presenter 使用实际有效参数，保留溢出键时按可见项和配额扣其占位，再量动作项。 若可见项内有永不上栏项，或 always 与 ifRoom 的总数超过配额，开启保留溢出时先扣一位，再扣 always 数量。按菜单顺序消耗位置和宽度预算。同组已上栏的 ifRoom 成员若在后续分配时无法容纳，按 Presenter 的组回退规则撤掉该组中此前计为动作的项。
- 框架 ActionBarPolicy 默认动作位按顺序取首条：sw>600dp，或宽高严格超过 960×720dp／720×960dp → 5；否则宽≥500dp，或宽高严格超过 640×480dp／480×640dp → 4；否则宽≥360dp → 3，其余 → 2。框架分支以实际 Configuration 为准，源码或库覆写配额时用有效规则。 框架默认宽预算为源 DisplayMetrics.widthPixels 整数除以 2，再减预留溢出钮的实测宽；名额在有非动作项或可见 always+ifRoom 超额时预扣溢出一位，再扣 always。按可见菜单顺序量项，always 直接占栏并扣宽；ifRoom 需剩名额或已进栏的同组、剩余宽为正，普通非严格模式扣本项宽后以「剩宽 + 首个动作宽 > 0」接纳。严格模式按单元格及剩宽 ≥0，后续失败按同组回退退回此前的动作项；展开 actionView 独占时按 Presenter 的零配额分支。保留未上栏项原顺序。
- 默认框架 Material 溢出使用 END 锚及 overlapAnchor=true、横向偏移 −4dp。普通手持默认 popupElevation 引用 floating_window_z=16dp；有效浅色内容主题的 colorPopupBackground → colorBackground 为 #FFFAFAFA，标准深色为 #FF303030，Light.DarkActionBar 的默认 popupTheme 取浅色。自设底色、投影或偏移时用对应配置资源。
