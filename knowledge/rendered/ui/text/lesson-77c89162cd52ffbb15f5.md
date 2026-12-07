# 段落内有多段行内样式时写成一个满宽 Text 包 Span，不拆成 Flex 里各自收缩的多个 Text

## 何时使用

界面实现阶段，把源端一段一个 Text 的富文本（Compose AnnotatedString、HTML 行内标签、Markdown run）重建为 ArkUI 组件结构，决定段落对齐与换行挂在哪一层时；对某种写法能否编译没有把握、考虑换替代结构时

## 适用情境

源端每段是一个占满内容宽度的 Text(annotatedString, style)，段落对齐来自 TextStyle 的 textAlign（常由正文对齐设置决定），粗体、斜体、链接、行内代码是同一段内的 span；目标准备用 Flex({ wrap: FlexWrap.Wrap }) 或 Row 把每个 run 写成独立 Text，并在每个小 Text 上设 textAlign。

## 例外与边界

- 源端本来就是若干独立组件在 FlowRow 一类流式容器里排列（标签、chip），每项自成一块、不跨项连续折行时，照源端用 Flex 换行

## 原因

Flex 里的每个 Text 收缩到自身字形宽度，textAlign 只在各自框内生效，Flex 仍从起点排放子项，段落居中、末端对齐对短行失效；各 run 是独立换行单元，不能接着上一 run 的行尾续排，跨 run 的选择复制也被切断。源端一段只有一个 Text，对齐、行高、换行与选择都作用于整段。

## 做法

1. 每段写成一个 Text，行内样式写成子 Span：Text() { ForEach(runs, (run) => { Span(run.text).fontWeight(...).fontStyle(...).decoration(...) }) }；段落 Text 设 width('100%')，textAlign、lineHeight、copyOption 放在它上面；文档列出的 Span 从父 Text 继承的属性不含 lineHeight，要让行高确定作用到每段文字，各 Span 上也写同值的 lineHeight（Span 的 lineHeight 自 API 10 起）。
2. 设 textAlign 前确认承载它的组件占满栏宽：收缩到内容宽的组件设 textAlign 不改变它在父容器中的位置。
3. Span 缺某种样式时用 Span 自身能力补（行内代码底色用 textBackgroundStyle，链接点击用 Span 的 onClick），不为一种样式把整段换成多个 Text。
4. 对某写法能否编译没把握时先用最小样例编译确认；仍要换替代结构，先列出源段落的可见行为（对齐、整段连续换行、选择复制），写明替代会丢哪项并登记为待修差异，不静默落地。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1 步〕Text 的子组件可以是 Span、ImageSpan、SymbolSpan 和 ContainerSpan（Text 文档「子组件」一节只列这四种，没写 ForEach 等渲染控制语法）；Text 同时有文本内容参数和 Span 或 ImageSpan 子组件时只显示子组件的内容。
- 〔做法第 1 步〕OpenHarmony 文档「使用文本常见问题」里「Text组件如何实现表情与文字一起显示」的示例在 Text() { } 里用 ForEach 按数组生成 Span 和 ImageSpan 子组件；文档没有写这种写法的起始版本。
- 〔做法第 1 步〕段落写成 Text() { ForEach(数组, (item) => { Span(item.text).fontWeight(...).fontStyle(...).decoration(...) }) } 的写法，用 HarmonyOS 6.1.0（API 23）SDK 编译通过，安装到设备上段落正常显示。
- 〔做法第 1、2 步 / 原因〕Text.textAlign(value: TextAlign) 设置文本段落的水平对齐，不设时为 TextAlign.Start（Wearable 设备上为 Center）；文本段落宽度占满 Text 组件宽度，所以 Text 宽度收缩到文字宽时对齐只在这个宽度内起作用；不能用 align 控制段落水平位置（align 只管垂直方向）；textOverflow 为 TextOverflow.MARQUEE 且文本可滚动时 textAlign 不生效；设为 TextAlign.JUSTIFY 时最后一行贴首部、不参与两端对齐。
- 〔做法第 2 步 / 原因〕Flex({ wrap: FlexWrap.Wrap }) 里把一段文字的每个行内片段写成各自不设宽度的 Text、并在每个 Text 上设 textAlign(TextAlign.Center) 时，单行短段落在设备上切换起点对齐与居中对齐，字形中心位置不变，停在行首一侧。
- 〔做法第 1 步〕Span 从 API 10 起继承父组件 Text 的属性（Span 没设而 Text 设了时）：文档写明支持继承的只有 fontColor、fontSize、fontStyle、fontWeight、decoration、letterSpacing、textCase、fontFamily、textShadow，不含 lineHeight；Span 自己有 lineHeight(value: Length)（API 10 起，number 单位 fp，可写带单位的字符串，不支持百分比）。
- 〔做法第 1 步〕Text.lineHeight(value: number | string | Resource) 设置文本行高：number 单位 fp，设值不大于 0 时不限制、按字号自动算；与 lineHeightMultiple（API 22 起）同时设且后者为有效值时 lineHeight 不生效。
- 〔做法第 1 步〕Text.copyOption(value: CopyOptions)（API 9 起）不设时为 CopyOptions.None、不能复制；设为 CopyOptions.InApp 或 LocalDevice 时，长按文本弹出选择菜单、可选中复制和全选，选中的文本默认可拖拽（draggable(false) 关掉），Ctrl+C 复制还要 textSelectable 设为 TextSelectableMode.SELECTABLE_FOCUSABLE；同时 Text 会监听 onClick、手势事件不冒泡，单击 Text 区域不传到父组件的单击手势（父组件用 parallelGesture 绑定才能同时响应）；API 20 起复制时向剪贴板加入 HTML 格式内容，Text 含子组件时只有 Span 和 ImageSpan 参与。
- 〔做法第 3 步〕BaseSpan.textBackgroundStyle(style: TextBackgroundStyle): T（声明首段 @since 11，Span 继承）设置文本背景，不设时背景 Color.Transparent、圆角 0；作为 ContainerSpan 的子组件时可继承它的值、自身设置优先；TextBackgroundStyle { color?: ResourceColor; radius?: Dimension | BorderRadiuses }（API 11 起）；文档另列 borderWidth、borderColor（标起始版本 26.1.0，超出本机 SDK 的 API 23，本机声明里没有）。
- 〔做法第 3 步〕Span 的通用事件只支持 onClick 和 onHover（Span 没有尺寸信息，ClickEvent 的 target 无效）；通用属性只支持 accessibilityText、id、key 和 allowForceDark，其他通用属性要设在 Text 上，或改用属性字符串的 CustomSpan 自绘。
