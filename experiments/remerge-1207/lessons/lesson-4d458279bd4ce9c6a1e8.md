<!-- lesson-4d458279bd4ce9c6a1e8 · 由 lesson-df1f691759f84ba9e688 那组卡重新归并 · 新建 -->

# 源底部弹层只展开已有内容时用 FIT_CONTENT：高度跟随内容，溢出的 Scroll 显式保留边缘效果

## 何时使用

规格提取、弹层实现或宿主接线阶段，把 Material View 或 Compose Material3 的底部弹窗改成 ArkUI Stage 的底部 bindSheet，遇到高度、内滚或外壳默认值与源端不一致时。

## 适用情境

Material BottomSheetDialogFragment 或 BottomSheetDialog 的内容根是 wrap_content，或是放在 wrap_content 面板中的 match_parent。源端可能保持默认自动 peek，也可能仅回填原 LayoutParams 后切到 STATE_EXPANDED。Compose ModalBottomSheet 可能设置 skipPartiallyExpanded = true，或仅启用 Hidden、Expanded，内容高度仍由布局决定。目标可能写了 LARGE 或 MEDIUM/LARGE、给内容根定成满高，或复用宿主选项后漏设外壳和滚动边缘效果。

## 例外与边界

- 源端实际填满窗口、指定固定高度、用 fitToContents=false 加 expandedOffset，或具有可见的部分展开档时，按源端实测几何和可达状态配置高度。
- 横屏或宽窗下仍需保持底部形态时传 preferType: SheetType.BOTTOM，源端明确改用居中、侧边或全屏形态时按相应形态处理。
- HarmonyOS 6.1.0 的长内容交互只在内容超过上限的 FIT_CONTENT 底部半模态、竖向 Scroll 和源端预期有越界效果的组合中核实。源端显式关闭越界、其他弹层档位或内用 List 时，保留源端边缘策略并分别验证拖动。

## 原因

源端 Expanded 选的是按已测量高度停靠的位置。ArkUI 固定挡位和根节点的百分比高度会改掉这个尺寸。内容超过上限与 Scroll 响应拖动也是两个条件，沿用目标的边缘和外壳默认值会改变可达内容与可见控件。

## 做法

1. 源端按内容测量时，Material 仅回填原 LayoutParams 并设 STATE_EXPANDED、或默认自动 peek 已容纳全部内容，Compose 仅保留展开档，遇到目标 LARGE、MEDIUM/LARGE 或漏设高度，就写 height: SheetSize.FIT_CONTENT 并移除 detents。源端实际有固定高度或可达多档时，以 height 或 detents 分别映射已确认尺寸，detents 的首项对应初始挡位。
2. FIT_CONTENT 的 builder 根按内容自然测量，去掉 Scroll 或 Column 的百分比高度，保留原有的子节点高度、内距和滚动结构。源端在竖向有越界反馈、内容可能超过面板上限时，为内容 Scroll 显式写 .edgeEffect(EdgeEffect.Spring, { alwaysEnabled: false })，短内容关闭越界反馈，并保持超高内容可拖到末项。
3. 逐个宿主传入可见外壳。源端无关闭图标或无拖拽把手时，分别写 showClose: false 或 dragBar: false，源端有自定义关闭按钮时保留其节点与回调，单档需保留源自定义把手或 Compose 默认把手时在内容顶端实现其外观和实际控制行为。多个宿主共享同一内容时，自己写脚本批量核对同族 bindSheet 的 height、detents、showClose、dragBar、backgroundColor 与 maskColor，只看报出来的缺项。
4. 对依赖 Material3 默认样式的 View 弹层，直接把实际 backgroundTint 与窗体蒙层分别映射到宿主 backgroundColor、maskColor。未覆盖的静态 Light/Dark 主题在 material 1.5.0 至 1.10.0 各次版本的首个正式版用 colorSurface（浅 #FFFBFE、深 #1C1B1F），1.11.0 至 1.14.0 各次版本的首个正式版用 colorSurfaceContainerLow（浅 #F7F2FA、深 #1D1B20），均用成对的主题资源。应用未覆盖的 material 1.12.0、1.13.0、1.14.0 的 Material3 底部弹窗主题用 0.32 的 dimAmount，按同等不透明度写蒙层资源。其他版本、动态色或应用覆写时取生效的底色和遮罩值生成资源。
5. 源端已由样式加底部系统栏内距时，目标贴底内容保留一次避让。若宿主已经消耗避让区，沿用该内距；API 12 起若内容仍伸入窗口底部系统栏，在内容层把窗口 TYPE_SYSTEM 和 TYPE_NAVIGATION_INDICATOR 的相交底部避让高度取较大值，转成 vp 后加给前景，背景延伸和源业务内距分别保留。

## 可选检查

- 同一内容在各宿主打开时检查短内容贴底、无多余 X 或把手，并核对浅深主题底色与遮罩。
- 在手机竖屏和横屏分别将超长内容拖至末项，确认末项可见可点。源端需要底部避让时，核对手势和三键导航下的底部按钮。

来源支持：3 张卡 · 3 次迁移 · 3 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1，平台资源 android-36；material 1.0.0、1.5.0 至 1.14.0 各次版本的首个正式版，AppCompat 1.0.0、1.3.1、1.7.1；Compose Material3 1.2.0、1.4.0-alpha17、1.5.0，Compose Foundation 1.12.1、1.13.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 原因 / 做法第 1、3 步〕ArkUI 声明式 bindSheet(isShow: boolean, builder: CustomBuilder, options?: SheetOptions): T 自 API 10 支持，在 Stage 模型中由 isShow 控制显示，选项随每个绑定传入，未设高度或挡位时底部样式取 LARGE。
- 〔适用情境 / 原因 / 做法第 1 步〕Material BottomSheetDialog 把内容放入高度为 wrap_content 的 design_bottom_sheet FrameLayout，库布局承载容器无内置关闭 X 和把手，自行加入的布局节点另计。
- 〔适用情境 / 做法第 1、2 步〕Android ViewGroup 给孩子分配高度时，父约束是 AT_MOST 则 MATCH_PARENT 和 WRAP_CONTENT 都取得 AT_MOST 上限，父约束是 EXACTLY 时 MATCH_PARENT 才直接取得等于剩余尺寸的 EXACTLY。
- 〔适用情境 / 例外与边界 / 原因 / 做法第 1 步〕Material View 的 BottomSheetBehavior 在应用未另设 fitToContents 的默认 true 分支，展开的顶边为 max(0, 父高度 − 已测量面板高度)，受测量与系统栏限制，setState(STATE_EXPANDED) 选择该位置；fitToContents=false 时展开顶边由 expandedOffset 与顶部 inset 约束决定。
- 〔适用情境 / 例外与边界 / 做法第 1 步〕Material View 模态样式和代码未另设 peekHeight 或 skipCollapsed 时，默认行为取 peekHeight=auto、skipCollapsed=false，自动 peek 取 min(面板已测量高度, max(最小 peek, 父高度 − 父宽度×9/16)) 加底部 inset，fitToContents 时短面板的折叠偏移可与展开偏移重合，超过自动 peek 的内容可形成另一可见挡位。
- 〔适用情境 / 例外与边界 / 原因 / 做法第 1 步〕Compose Material3 ModalBottomSheet 的 Expanded 锚点在面板非零高时取 max(0, 可用高度 − 已测量弹层高度)，禁用 PartiallyExpanded 时只跳过半展开锚点；1.2.0、1.4.0-alpha17 的半展开只在内容高过可用高度一半时生成，1.5.0 开启确定性半展开时允许生成与内容高度重合的部分挡位。
- 〔标题 / 例外与边界 / 原因 / 做法第 1、2 步〕底部 bindSheet 的 SheetOptions.height?: SheetSize | Length 自 API 10 支持，SheetSize.FIT_CONTENT 自 API 11 依据 builder 根节点的布局取高度且根高度不能为百分比；同为 API 11 的 detents 是 [SheetSize | Length, (SheetSize | Length)?, (SheetSize | Length)?] 元组，竖屏及 API 12 起的横屏有生效挡位时覆盖 height，第一个是初始高度。
- 〔例外与边界 / 做法第 1、2 步〕SheetOptions.preferType?: SheetType 与 SheetType.BOTTOM 自 API 11 支持，窗口宽度不足 600vp 默认底部，600vp 至不足 840vp 默认居中，840vp 及以上默认跟手；底部样式竖屏上限为状态栏下方 8vp，API 14 起横屏上限距状态栏或无状态栏时距屏顶 8vp。
- 〔标题 / 例外与边界 / 原因 / 做法第 2 步〕ScrollAttribute.edgeEffect(edgeEffect: EdgeEffect, options?: EdgeEffectOptions): ScrollAttribute 的边缘效果自 API 7 支持，Scroll 省略它时为 None；Spring 在边缘回弹，API 11 的 options 在 Stage 设 alwaysEnabled=false 时短于视口的内容没有边缘效果，省略该选项时 Scroll 默认 true。
- 〔例外与边界 / 原因 / 做法第 2 步〕HarmonyOS 6.1.0 在超高的 FIT_CONTENT 底部半模态里，竖屏长选项使用 None 时只能拖到中途，使用 Spring 且 alwaysEnabled=false 时可滑到末项；横屏表单采用后者时底部按钮位于可点击区域。
- 〔适用情境 / 做法第 2 步〕在 Compose foundation Android 版 1.12.1 和 1.13.1，当应用未另设越界效果时，Modifier.verticalScroll 使用平台越界工厂，Android 12 起默认绘制拉伸，较低版本绘制发光；提供 null 工厂或在显式 overscrollEffect 重载传 null 时该平台效果不启用。
- 〔适用情境 / 原因 / 做法第 3 步〕SheetOptions.showClose?: boolean | Resource 自 API 11 提供，在支持关闭图标的半模态样式中不传时为 true，false 隐藏图标，2in1 默认无按钮底板，全屏模态样式不支持这个图标。
- 〔适用情境 / 做法第 3 步〕SheetOptions.dragBar?: boolean 自 API 10 提供，false 关闭半模态系统控制条；未配置时，存在多个不同且生效的挡位才默认显示控制条，单挡或未设置多挡时默认不显示。
- 〔做法第 3 步〕Compose Material3 的 ModalBottomSheet 在未提供 dragHandle 时渲染 BottomSheetDefaults.DragHandle，传 null 时没有此把手；跳过半展开控制的是锚点，独立于 dragHandle 参数。
- 〔原因 / 做法第 4 步〕SheetOptions 继承 BindOptions.backgroundColor?: ResourceColor，底板色与 SheetOptions.maskColor?: ResourceColor（底层蒙层色）均自 API 10 支持，分别默认 Color.White 和系统 mask_thin 资源；允许下层交互时蒙层色无效。
- 〔做法第 4 步〕未覆写的 Material3 View 底部模态弹层在 material 1.5.0 至 1.10.0 各次版本的首个正式版中用 colorSurface（静态 Light #FFFBFE、Dark #1C1B1F），在 1.11.0 至 1.14.0 各次版本的首个正式版用 colorSurfaceContainerLow（静态 Light #F7F2FA、Dark #1D1B20）；DayNight 随当前模式切换，动态色和主题覆写取对应属性解析的颜色。
- 〔做法第 4 步〕material 1.12.0、1.13.0、1.14.0 的默认 ThemeOverlay.Material3.BottomSheetDialog 在父级 Base.ThemeOverlay.Material3.Dialog 将 android:backgroundDimAmount 解析为 m3_comp_scrim_container_opacity=0.32，Light/Dark 均如此；1.11.0 未声明这项覆盖，具名主题或代码另设时结果取生效的 dimAmount。
- 〔做法第 5 步〕Material View 的 BottomSheetBehavior 在 paddingBottomSystemWindowInsets=true 时将分发给面板的底部系统窗口 inset 加到初始 padding；在应用未另设行为或弹窗主题时，material 1.6.0 至 1.14.0 各次版本的首个正式版中 Widget.Material3.BottomSheet.Modal 继承 Widget.Material3.BottomSheet 的 true，1.5.0 则由默认 Material3 底部弹窗主题叠层给 true。
- 〔做法第 5 步〕从 @kit.ArkUI 导入 window 可调用 Window.getWindowAvoidArea(type: AvoidAreaType): AvoidArea（API 9），区域 bottomRect 是像素矩形，TYPE_SYSTEM 包含状态栏与三键导航，TYPE_NAVIGATION_INDICATOR（API 11）表示底部导航区；窗口所属 UIContext.px2vp(value: number): number（API 12）按该 UI 实例密度换算。
