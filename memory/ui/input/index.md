# ui/input

输入与选择控件：源端输入约束到 TextInput 等组件属性的转换（含小数输入），用户输入校验正则（Android 平台 Patterns 常量）的逐段移植与全串匹配，格子式密码输入层，自定义控件 XML 属性的初值，Compose Slider 的 steps 取值，选择列表行的选中标记（条件勾选与 Radio 的取舍），选择器回填的多级字段（省市区），密码显隐图标、清除按钮等 ArkUI 默认装饰的显式关闭，未定制光标外观的取证基准与 caretStyle；inputType 键盘与候选提示和内容约束的分开映射，单行输入框的键盘动作键与焦点链，可编辑分段着色文本（RichEditor），同页多组表单收集执行请求时的取值来源；源控件显式内容槽（Switch thumbContent）在原生控件缺槽时自绘，受控输入非长度类拒绝条件用 onWillChange，受控勾选框接异步 ViewModel 时的本地控件值；EditText.setError 的错误图标与聚焦气泡，菜单 SearchView 迁成自绘搜索栏时展开、焦点、提交与收起的分立；获焦时机与软键盘见子主题；Spinner 转 Select 时选中索引与按钮文字分别绑定

[上一级](../index.md)

## 子主题

- [focus-ime](focus-ime/index.md) — 输入焦点与软键盘：首屏输入框按平台缺省获焦的时机（窗口获焦后再 requestFocus），对话框里 EditText 的焦点、软键盘与预填光标，会被子页覆盖再返回的页面里获焦来源的判别，只收键盘不清焦点的 IME 接口选择（hideTextInput 与需系统权限的接口）

## 本级经验

- [Android 平台公开正则常量按定义逐段移植并保持全串匹配语义](lesson-90e0f1db3e1e13a6fd6a.lesson.md)
  - 时机：界面实现阶段，移植 Patterns.WEB_URL、Patterns.EMAIL_ADDRESS 等平台正则对用户输入的全串校验（String.matches 或 matcher().matches()）时
  - 情境：源以 String.matches(Patterns.X.pattern()) 做全串校验，目标没有同名 API，需要自行提供正则。
  - 例外：源端用 matcher(text).find() 或 Linkify 一类在文本里查找链接的，是子串查找语义，移植同一正则时不要加首尾锚定；不加源端没有的输入规范化：源端校验和后续传递的都是原始文本（未 trim、未改大小写）时，目标也校验并传递原始文本
- [Compose Slider 的 steps 是两端之间的离散值个数：steps&gt;0 时取值共 steps+2 个，步长为区间/(steps+1)](lesson-d715fa78ada2e79a5fd2.lesson.md)
  - 时机：规格提取或界面实现阶段，把 Compose Slider 的 valueRange 与 steps 翻成目标滑杆步长和验收条款时
  - 情境：源端 Slider(valueRange = a..b, steps = n) 做离散取值，n 可能由表达式算出（如 (区间 / 某个名为 step 的常量).roundToInt() + 1）；当前值标签可能以 Float.toString 输出；目标用 ArkUI Slider 的 min、max、step。steps 为 0 时源端没有刻度、连续取值，不套本条的步长公式；这时 ArkUI 的 step 不写就按 1 处理（最小可设 0.01），源端区间小（如 0..1）时要显式写小步长，否则只剩两端两个值。
- [Compose Switch 的 thumbContent（如选中时的勾选图标）等显式子内容，在目标原生开关没有对应参数时自绘承载，不假定 Toggle 会自动显示](lesson-c3a3797da8b412c31aa7.lesson.md)
  - 时机：界面实现阶段（含公共组件抽取），把 M3 Switch 等带内容槽的源控件映射为 ArkUI Toggle 等原生控件时
  - 情境：源端 Switch 传了 thumbContent = { if (checked) Icon(Icons.Rounded.Check) } 一类显式子内容；目标准备用 Toggle({ type: ToggleType.Switch })，写者认为原生开关打开时会自带勾选图标，或计划中的图标在落盘时被省略。
- [EditText 的 inputType 键盘与候选提示和内容约束分开映射：textCapCharacters → autoCapitalizationMode、textNoSuggestions → enablePreviewText(false)、带符号数字用含 +/- 的键盘；只有源端有 digits/InputFilter 才过滤，程序写入按 maxLength 截断](lesson-0457a04c31208e1fb916.lesson.md)
  - 时机：界面实现阶段（含公共输入组件设计、页面规格的控件映射与页面转换），把 Android EditText 的 inputType、digits、InputFilter、maxLength 与粘贴回填翻译成 ArkUI TextInput/TextArea 属性时；为多个单行输入框确定键盘动作键与焦点链时
  - 情境：源布局用 textCapCharacters、textNoSuggestions、number、numberSigned 等 inputType 标志声明键盘与输入法行为，多数未配 android:digits 或 InputFilter，内容合法性在点击计算或保存时才校验；个别控件挂了 InputFilter.AllCaps；页面另有粘贴或扫描回填写入带 maxLength 的输入框。去掉目标端多出的输入期过滤或大写转换时，源端在点击、计算或保存时做的合法性校验与提示留在原处（目标只有过滤、没有这道校验的，按源端补回）；源端确实挂了 InputFilter 或 android:digits 的那几个控件保留对应约束，不随公共组件的默认过滤一起去掉。目标 ArkUI（SDK 6.x 可用 autoCapitalizationMode、enablePreviewText、InputType.Number/PhoneNumber）；映射参考只给 number → InputType.Number 与“capitalize 无直接对应，使用文本转换”。 也包括多个单行 EditText 未写 imeOptions，源端键盘动作键靠框架缺省形成“下一项”焦点链。
- [EditText.setError 迁为尾部错误图标加仅聚焦时显示的气泡、输入即清，不用 errorMessage 常显红字或行内文字](lesson-5d1c2c78b5c27d9c5e97.lesson.md)
  - 时机：规格提取与界面实现阶段，为源端 EditText.setError（含 AppCompatEditText）写转换决策并落实校验失败提示时
  - 情境：源端校验失败时对输入框调用 setError(文案)，没有自定义错误视图；目标为 ArkUI TextInput，候选是 TextInput.errorMessage、输入框下方的行内红字或自绘气泡；规格可能写成“实时校验”或“HarmonyOS 自带错误提示”。
  - 例外：源端用 Material TextInputLayout.setError（框下常显错误文字）而不是 EditText.setError：按该控件的呈现实现；源端调两参的 setError(文案, 图标) 时，错误图标用源端给的 drawable，不换成平台 indicator_input_error；出错期间错误图标暂占该框末端的复合图位置，框原有的末端图标（drawableEnd/Right）在错误清除后恢复，目标叠错误图标时不删掉原末端图标；源端在文本变化回调（TextWatcher）里调用 setError 时，源端本来就是边输入边校验，照源端在输入时重设错误，不按「输入即清」处理
- [SeekBar 进度条迁 ArkUI Slider：非拖动时跟随父组件传入的位置，点按轨道（Click）与拖动松手（End）都提交定位](lesson-e02cbf82d63d79ccedd1.lesson.md)
  - 时机：界面实现阶段，把源端由播放状态驱动的 SeekBar 或进度控件转换为 ArkUI Slider，确定滑块数值来源与提交定位的事件时
  - 情境：源端每次更新都把最新播放位置推给进度控件（只在拖动中忽略外部位置），onStopTrackingTouch 在点按轨道和拖动松手时都会提交定位；目标子组件用 @Param 接收位置，另设 @Local 保存拖动中的值。
- [Spinner 转 ArkUI Select 时同时绑定 selected(索引) 与 value(该项文字)：只设 selected 时按钮不显示当前选项](lesson-2cefa7995528999d02d3.lesson.md)
  - 时机：界面实现阶段，把 Android Spinner 下拉选择器转换为 ArkUI Select 并绑定当前选中状态时
  - 情境：源页面用 Spinner 加 ArrayAdapter（如 simple_spinner_item），以 setSelection 或偏好恢复确定当前项，折叠态直接显示选中项文字；目标 Select 的选中项由页面状态里的索引驱动。
- [受控值含文本与选区（TextFieldValue）时，选区经 TextAreaController.setTextSelection 落到输入框](lesson-bc79621b279ff82517ab.lesson.md)
  - 时机：公共组件实现阶段，把 Compose 受控输入组件（格式工具栏、插入链接、插图回填）转成 ArkUI 共享组件时
  - 情境：源组件以 TextFieldValue 同时回写文本与选区（工具栏加粗、插入链接后光标落到末尾）；目标 ArkUI TextArea/TextInput 的选区只能经 controller 设置，组件内另有 @Local 记录选区。
- [受控勾选框接异步 ViewModel 时 Checkbox 用页面本地控件值：select 读整份被替换的状态会经 onChange 发出反向命令](lesson-636341d350fb02035c61.lesson.md)
  - 时机：界面实现与功能接线阶段，把源端受控勾选框或开关（Compose Checkbox(checked, onCheckedChange)、Switch）映射为 ArkUI Checkbox/Toggle，并把 select 与 onChange 接到异步 ViewModel 时
  - 情境：源端选中值完全由 VM 状态驱动，点击只上报意图；目标 Checkbox 自己持有选中态，select 读自一份每次发布都被整体替换的 VM 状态，VM 完成命令后先发布提示、loading 等中间态再异步重读数据，onChange 直接下发业务写命令。
  - 例外：控件位于以业务字段为键的列表项里（键含完成状态），只改提示的发布不会重建该项、也不重新下发 select 时，不会回放旧值；onChange 仍只把真实切换当命令
- [把同页多组表单收集为执行请求时，按源执行方法实际读取的控件为每个模式设独立字段，不因同名复用其他表单的槽位](lesson-dee3401b34b8fab1a0fb.lesson.md)
  - 时机：功能实现阶段，把 Android Activity 上多组输入表单的字段收集为服务层执行请求、接到写入或计算方法时
  - 情境：源 Activity 在同一页面持有多组语义相近的输入控件（写块的扇区/块与值块的扇区/块、值块数值与另一模式的数值），各执行方法分别读取自己表单的控件；目标由页面收集参数构造一个请求对象交给共享服务，页面已为各表单建了独立状态。
- [按 EditText 对齐 TextInput 时，未声明 background 的输入框按主题状态背景（editTextBackground 的 9-patch，随聚焦切换并取其内边距）复刻，并显式关闭源端没有的 ArkUI 默认装饰：填充底与圆角、Password 显隐图标、清除按钮，核默认高度](lesson-1150c0c721e6dc0dede4.lesson.md)
  - 时机：界面实现或 1:1 对齐修复阶段，把安卓 EditText（含密码框、数字掩码的验证码框）转换或核对为 ArkUI TextInput，决定要显式覆盖哪些默认外观时；为未声明 background 的 EditText 写 TextInput 外观修饰链时
  - 情境：源输入框是裸 EditText 或其子类，用 android:password、inputType=textPassword/numberPassword 掩码，没有 TextInputLayout passwordToggleEnabled 或自绘显隐按钮，也没有清除按钮；目标用 TextInput，type 为 InputType.Password 或 Normal。 也包括源 EditText 未声明 background、padding 与高度，外观来自框架主题的 editTextBackground 状态选择器（Holo 为 textfield_default/activated_holo_dark 两张 9-patch，含端头竖线与内容内边距；Material 系为 &lt;inset&gt; 包着随状态切换的 9-patch 选择器 edit_text_material）。应用主题属于 AppCompat 一系（含以 Theme.AppCompat 为祖先的 MaterialComponents 主题）时，editTextBackground 来自 appcompat 库的 abc_edit_text_material（同样是 &lt;inset&gt; 包着按 colorControlNormal 等着色的 9-patch 选择器），第 1 步的选择器、inset 和 9-patch 按应用依赖的 appcompat 版本的库资源取，不取平台资源。
  - 例外：源端确有可见性切换（passwordToggleEnabled 或自绘眼睛按钮）或清除按钮，此时保留并按源端对齐样式
- [源码用 selectable 行加条件尾部勾选表示选中时按同一结构实现，不按“单选”语义换成 Radio](lesson-d53223f43ad454261f26.lesson.md)
  - 时机：界面实现阶段，把 Compose 排序、筛选等选择列表行转换为 ArkUI 行组件并确定选中标记时
  - 情境：源端每行是 Row(Modifier.selectable(selected) { ... })，行首图标加文字，选中时才出现尾部 Icon(ic_check, tint = brand)，未选中行不显示任何标记；目标有 ArkUI Radio 等现成单选控件可用。
  - 例外：源码本身使用 RadioButton/Radio 控件
- [源端以只读字段加选择器一次回填的多级值（省市区等），目标实现选择流程并一次写入各级字段，不退化成并列自由输入](lesson-b845647090bfeac053ed.lesson.md)
  - 时机：界面实现阶段，迁移表单中由选择器回填的地区等字段，确定输入方式与写回方式时
  - 情境：源端表单字段是只读文本框，点击覆盖层打开级联选择弹窗，选中后通过回调把省、市、区等多级值一次写回模型；目标准备用多个 TextInput 分别绑定。
  - 例外：只把源端由选择器回填的字段改成选择流程；源端本来就可自由输入的字段（如详细地址、门牌号）保持输入框，不一并改成选择；编辑已有记录时，选择流程要带出已保存的各级值作为当前显示，不因改成选择器而清空
- [源端受控输入框的拒绝条件要阻止文本显示：长度上限用 TextInput.maxLength，其他拒绝条件在 onWillChange 返回 false，不靠 onChange 里不写回](lesson-617ffbd840398cf95efc.lesson.md)
  - 时机：界面实现阶段，把源端输入框的长度上限等输入约束翻译成 ArkUI TextInput 属性与事件时
  - 情境：源端 Compose TextField/OutlinedTextField 以 value = 状态受控，在 onValueChange 中按条件决定是否写回（如 if (it.length &lt;= N) name = it，或数值格式不合法时直接 return、不回调上层）；目标端用 TextInput({ text: this.x }) 加 onChange 实现同一个输入框，可能由父组件持有值并以“父值不变即回退”设计公共输入组件。
- [源端同一控件既可编辑又分段着色（EditText + Spannable、Compose TextField 的 visualTransformation）时用 RichEditor 承载，不拆成只读着色与单色编辑两态，也不降级成纯文本；整体重建与焦点恢复照源实现](lesson-ef93bb2086aef9604aa1.lesson.md)
  - 时机：规格提取与界面实现阶段，为源端常驻可编辑、带分段着色的输入框（EditText + Spannable 与输入过滤，或带 visualTransformation 的 Compose TextField，如十六进制数据编辑器、编辑态 URL 高亮的描述框）选择 ArkUI 编辑组件并迁移刷新语义时
  - 情境：源端每个数据单元是常驻可编辑的 EditText：文本以 setText(text, SPANNABLE) 分段着色、挂 InputFilter.AllCaps、宽度 wrap_content，着色刷新靠删除重建整个编辑器并按序号恢复焦点；规格可能写“TextArea + 分段 Span 着色”这类不可实现的组合；材料与映射参考里没有提到 RichEditor。也包括 Compose TextField/OutlinedTextField 以 visualTransformation（如按正则给 URL 着色的 buildAnnotatedStringWithUrls）在编辑态显示样式，规格写成“输入框内富文本高亮能力受限，编辑态降级为纯文本”。
- [源端未显式定制的光标外观以用户指定页面的真机取证为基准：不借其他页面代取样，用帧差分定位光标](lesson-fb5a092e750a3101b862.lesson.md)
  - 时机：界面还原修复阶段，为输入框光标这类源端未显式定制、取决于页面主题或系统渲染的外观选取安卓基准，并写入 caretStyle 时
  - 情境：源 EditText 没有 textCursorDrawable，外观取决于所在 Activity 的主题和系统渲染；同一应用其他页面已有不同的光标配置；需要真机像素取证；目标为 TextInput 的 caretStyle({ width, color })。
  - 例外：源端显式设置了 textCursorDrawable，此时打开该 drawable 取宽度与颜色；一时无法真机取证时，可先按页面主题静态解析作为待核基准并注明：所在 Activity 主题属 Theme.Material 系且没有另设时，默认光标是 text_cursor_material（2dp 宽，颜色取 colorControlActivated，未设时取 colorAccent）；AppCompat、MaterialComponents 主题由依赖库覆盖，仍以取证为准
- [源端软键盘动作后仍保留焦点与键盘时，TextInput 的 onSubmit 里调用 keepEditableState()：空 onSubmit 默认会失焦收键盘](lesson-cff1e3b7125999388232.lesson.md)
  - 时机：界面实现阶段，把源端输入框的软键盘动作回调（Compose SearchBar 的 onSearch、TextField 的 KeyboardActions 等）转换为 ArkUI TextInput 的 enterKeyType 与 onSubmit 时
  - 情境：源端动作回调为空或只做本地处理（如 onSearch = {}），按搜索、完成等动作键后输入框仍有光标、软键盘不收起；规格或决策要求保留这一空提交行为；目标 TextInput 设了 enterKeyType。
  - 例外：源端在回调里主动清焦点或收键盘（如 focusManager.clearFocus()、keyboardController?.hide()）时，保留 onSubmit 默认的失焦与收键盘，不调 keepEditableState()
- [源输入框按文本状态显示尾部粘贴或清除按钮时，用 TextInput 叠尾部按钮逐分支实现，粘贴用 PasteButton](lesson-8567484c04cbea8b8025.lesson.md)
  - 时机：界面实现阶段，把 Compose TextField（含项目自封装的输入组件）的 trailingIcon/leadingIcon 映射为 ArkUI TextInput，并决定尾部按钮怎样承载时
  - 情境：源端输入框（常经项目自封装的输入组件转一层）在 trailingIcon 里按文本是否为空切换按钮：空时显示粘贴（读剪贴板首项文本，非空才写入），非空时显示清除；调用点只看到封装组件名和占位文案。目标 TextInput 没有尾部图标槽，写者可能以“读剪贴板要系统能力”“弹窗里保真次要”为由只留输入框。
  - 例外：源端输入框没有尾部按钮时不补出：TextInput 的默认清除按钮等装饰按源端关闭（见按 EditText 对齐 TextInput 一条）
- [自定义 View 上的 android:* 属性只有被该类读取才生效：控件初值取运行时生效值](lesson-a6edef3bb44e01a82b72.lesson.md)
  - 时机：界面实现阶段，把源布局中自定义控件的 XML 属性转换为目标组件初始状态时；联调修复判断是否为复刻缺陷时
  - 情境：源布局在继承 View 的自定义控件（非 CheckBox/CompoundButton）上声明 android:checked 等框架属性，该类构造只读取自己的 styleable 属性；目标用状态变量表示勾选或开关的首显状态。
  - 例外：由 View 自己的构造读取的通用属性（android:background、padding、alpha、focusable、visibility 等）在任何继承 View 的自定义控件上都生效，layout_* 由父布局读取也生效，照常迁移；要逐个核是否被读取的，是定义在某个子类 styleable 里的属性（如 checked、enabled 这类由 CompoundButton、TextView 等读取的属性）
- [色板、渐变方案、边框素材这类选项列表按源 Fragment/ViewModel 的数据源迁移，截图只核视觉；调色盘、相册、图库等动作项按源接到对应页面并写回编辑会话](lesson-60c1c37b0703e5d3b8d6.lesson.md)
  - 时机：界面实现阶段，为编辑页背景色、文字颜色、边框等选择区确定选项列表与点击行为时，尤其任务要求“根据截图转换”时
  - 情境：Android 选择区由各自 Fragment + ViewModel 以 RecyclerView 列表提供（背景含渐变方案与图片素材、文字为纯色列表、边框为位图素材且首项是调色盘），Fragment 泛型参数或布局 data-binding 指向对应 ViewModel；迁移任务同时给出设备截图作为视觉参考。
  - 例外：“原样迁移”指迁移源端产生列表的方式：源 ViewModel 的选项写在代码或本地资源里的，按项数、顺序、色值照搬；选项来自网络接口或下发的资源包的，迁移取数逻辑和源端的兜底默认项，不把某一次取到的结果写死成常量
- [菜单 SearchView 迁成自绘搜索栏时把展开、焦点、提交、收起与菜单重建分成独立状态和事件，焦点态取自 TextInput 焦点回调](lesson-edc9465d3902807c386b.lesson.md)
  - 时机：规格提取与界面实现阶段，把菜单 actionView 的 SearchView（collapseActionView）翻成自绘标题栏搜索框、决定工具栏菜单随搜索状态切换时
  - 情境：源端菜单项以 SearchView 为 actionView 且 showAsAction 含 collapseActionView，代码注册 OnActionExpandListener、OnQueryTextFocusChangeListener 与 OnQueryTextListener（onQueryTextSubmit 返回 false 才由 SearchView 投递 ACTION_SEARCH），收起时 invalidateOptionsMenu 重建菜单，提交后只收键盘不清焦点；目标为自绘标题栏加按条件构建的 TextInput。展开、收起回调只在菜单项带 collapseActionView 时存在：源端菜单项没有这个标志时 OnActionExpandListener 不回调，不给目标补展开态和收起时的清空、重载、菜单重建副作用，按源端实际注册的监听列状态。
- [透明 TextInput 叠在掩码格上时，输入层铺满格区并显式获焦，多段输入各用独立节点](lesson-90a7888a65eefb3e94b3.lesson.md)
  - 时机：界面实现阶段，把格子式密码框等自定义输入控件转成“透明 TextInput + 掩码格”叠层、尤其由页内条件挂载的浮层承载时
  - 情境：源端弹窗内是固定尺寸的格子式输入控件（如 4 位数字密码），多段流程（设置、再次确认）各弹独立 Dialog 并各带新输入框；目标用页内条件挂载的浮层，透明 TextInput 与掩码 Row 叠放，外层卡片有吞点击的 onClick。
  - 例外：defaultFocus 只在 Page、NavDestination、Dialog、PopUp 等层级容器初次创建后第一次进入时生效；目标用弹窗容器承载、每次打开都新建的，已有的 defaultFocus 不算错，第 3 步的 onAppear 里 requestFocus 针对的是页内条件挂载的子树；改成透明 TextInput 时保留源控件的输入约束（位数上限、数字输入类型等），不因换成叠层写法丢掉
- [金额类输入可含小数时不用 InputType.Number：按源端解析函数选择允许小数点的输入方式](lesson-a5aeed3d4c376cd085d1.lesson.md)
  - 时机：界面实现阶段，把源端输入弹窗的 EditText 转成 ArkUI TextInput 并确定输入类型时
  - 情境：源端 EditText 未设数字 inputType（或为 numberDecimal），保存时用 toDoubleOrNull 一类解析允许小数；目标 TextInput 准备用 InputType.Number。源端只收非负整数（inputType 为 number 且不带 numberDecimal、numberSigned，按 toIntOrNull 一类解析）时，InputType.Number 本来就对，不在这条范围。
