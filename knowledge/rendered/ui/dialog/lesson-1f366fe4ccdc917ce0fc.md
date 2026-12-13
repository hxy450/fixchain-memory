# 源弹窗按它实际加载的布局 XML、函数全文或依赖库模板逐控件还原并接通配置回调，不以行为代码、相邻弹窗外壳、通用确认弹窗或现成文案代替

## 何时使用

界面转换与接线阶段，为源端弹窗编写或补建 ArkUI 弹窗内容（包括解接线标记时顺带新建弹窗、补齐流程闭环时新建弹窗、考虑复用通用弹窗）时；用自绘弹层替代源端第三方 SDK 或 Helper 弹窗（隐私概要、协议弹窗），确定其内容分区、文案与操作区并接线交互回调时（含收口时重写弹窗正文或操作区）；规格提取阶段为这类库弹窗写验收条目与导航表时；无自定义布局的 AlertDialog.Builder 系统对话框不在此列

## 适用情境

源弹窗由 ViewBinding/inflate 或工具类加载独立布局（DialogXxxBinding.inflate、R.layout.xxx），含标题、关闭图标、专用图标、说明文字、输入框、单个或多个按钮及容器级 margin；目标工程已有“标题 + 确定/取消”的通用确认弹窗或相邻弹窗写法可参照，或只拿到“展示、复制、关闭”一类功能描述。也包括源确认区是带形状背景、可点击的复合容器（勾选控件＋主文案＋小字号次文案），目标准备复用只收单个文字 label 的主题按钮 builder，或用一个共享弹窗组件承载普通、严格等多个变体。也包括源页通过 PrivacyDialogHelper.showXxx(PrivacyConfig{…}) 一类库调用弹出隐私概要：标题、权限说明条目与图标、勾选两态图、链接色、服务协议与隐私政策链接回调、拒绝回调都在配置对象里，弹窗布局不在页面 XML，页面规格与合成快照没有弹窗节点；依赖库坐标可能只写在 app/build.gradle，工程源码只有 import 与调用，生成期没有实机截图；参考规格可能只在页面结构描述里提到“协议链接”，验收条目没有对应项；目标 WebView 页已存在，协议 URL 提供者可能由后续切片负责。 前提是源弹窗有自己的布局、模板或配置对象；源端只是用 AlertDialog.Builder 设标题、正文和按钮、没有 setView 或自定义布局的系统对话框时，不在本条范围，目标用系统弹窗或通用确认弹窗按按钮角色映射即可，不为此改写成自绘浮层。 也包括写者已读到源弹窗的结果承载控件（命中页列表及其点击跳页、搜索中与无结果状态）或聚合偏好面板的控件全集，却以“保持最小”“避免新增字符串”或依赖的引擎暂为占位为由，只写命中计数、只接其中一个已有子对话框，回执把该入口记为已接线。

## 原因

只读调用代码、功能描述或 toast 文案会漏掉布局里的控件：关闭图标被写成“取消”按钮、单按钮变双按钮、标题与图标缺失、hint 取自 toast；截断的 grep/head 读不到函数结尾的失败分支，会把“源端无提示”当成事实。通用确认弹窗缺任何一项都不等价，却常被注成“视觉由通用弹窗承载”后解除标记。另一应用里编排者写客服弹窗前只做了一次关键字搜索，输出被截断只见无关路径，便按功能自拟通用弹层：标题文案不同，缺专用图标、右上关闭与说明文字，多出整宽关闭按钮；工程 skill 已写明弹窗外观要取自布局抽取结果而非记忆。另一应用中，启动页隐私弹窗的实现者只读到 Activity 对 DialogHelper 的一行调用，没打开 helper 与它加载的布局，就断定源端没有拒绝路径，写成单按钮通用弹窗，缺了承诺卡片、权限图标与“不同意 → 二次确认 → 退出”；图标资源其实已迁移，只是没有引用。即使读全了布局，实现时把可点击的复合容器换成只收一个 label 的通用按钮，也会丢掉勾选控件与次行文案；共享组件承载多个变体时，只给带显式勾选状态的变体画勾选控件，其他变体同样缺件，而保留下来的延时等行为说明原结构曾被读到。配置对象驱动的库弹窗没有可读的布局文件，只按页面布局或“最小契约”收尾，会丢掉结构、按钮语义与链接跳转。反方向同样偏离：配置字段描述的是模板的输入，不是版面；把权限条目数组直接展开成独立摘要分区、保留占位的等宽双按钮并自拟按钮文案，会与依赖库模板实际的分区、文内协议链接和勾选确认式主操作不符。按“原文”重写正文时只对照文案、不对照回调，还会把尚未实现的协议入口一并删掉。

## 做法

1. 从调用代码定位实际加载的布局（XxxBinding.inflate → xxx.xml、setContentView/inflate 的 R.layout 名，或弹窗工具函数里的布局名），读完该 XML 与弹窗函数全文（被截断就继续读），工程提供弹窗 probe 时用其控件清单，再写。
2. 按源布局逐控件核对：标题文案、图标、正文与说明、按钮数量与文案、关闭控件类型与位置、遮罩点击行为，hint 取 android:hint；每个容器自身的 layout_margin/padding 与子控件属性分开检查。
3. 通用弹窗缺少任一项时不作为等价实现；公共组件不在写权限内时，在页面内用条件浮层复刻，确实做不到就登记未决项并写明缺口。以“保持最小”“避免新增字符串”、依赖的引擎或文本层暂为占位为由裁掉结果列表、点击跳转、状态分支或聚合面板的子项，同样不算等价：源字符串已转换成资源就直接引用，结果区与跳转按源接好，占位登记里写明当前结果为何为空；聚合面板关闭时按设置变化触发的效果（如重开文档重排）随面板一起接上；只接了部分子项时把未接控件登记为缺口，回执不把该入口记为已完成。
4. 源确认区是可点击的复合容器（勾选或图标与多行文本）时整体转成复合按钮，如 Button() { Column() { Row() { 勾选, 主文案 } 次文案 } }，点击挂在整体上；不要用只收单个 label 的通用按钮 builder 代替。共享弹窗承载多个变体时，每个变体分别对照自己的布局，不因只有某个变体有显式勾选状态就推断其他变体没有勾选控件；保留延时等行为时，同时核对它依附的视觉元素。
5. 源弹窗由 Helper 或配置对象生成时，把配置字段与回调逐项列成清单（标题、说明条目、勾选控件及两态图、链接色与协议链接、同意与拒绝分支），按字段表达的语义落实：勾选两态图对应协议确认状态，链接回调与链接色对应可点击的服务/隐私协议文本，每个回调绑定到控件 onClick 与路由。重写正文或操作区前先与目标 onClick 逐项对账，替换文案时不删除仍未实现的入口；目标页已存在而 URL 提供者在后续切片时，仍绑定点击并留下指向负责切片的前向引用，不把链接降级为只改字色的静态文字。
6. 配置字段不等于版面：库渲染弹窗的分区、文案与操作区以依赖库为准，从 build.gradle 定位库坐标，解包其 AAR 的 res/layout 与 values/strings，或取实机截图，再按其结构实现。暂时取不到时，不把条目数组等数据直接展开成独立分区、不自拟按钮文案、不自定简化形态，把未核的文案与面板几何列为待截图或真机核对的差异写进报告，不标为“Android 原文”。规格提取阶段为会弹出库弹窗的页面补一节弹层结构：源调用锚点、全部配置字段、“布局由依赖库提供”及结构基准来源，每个交互回调写成验收条目并在导航表登记去向页（如各协议链接 → WebView 页）；上下文压缩后再写这类 UI 先重开对应源码片段。

来源支持：14 张卡 · 已知 8 次迁移（部分未记录） · 已知 8 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 android-36 的平台资源（另用 android-36 的 api-versions.xml 核 API 级别）；android-36.1 的源码；另比对 android-30、33、34、35、36、36.1、37.0 的平台资源（对话框主题的 windowCloseOnTouchOutside）；依赖库 androidx.appcompat:appcompat 1.0.0、1.8.0，com.google.android.material:material 1.14.0（Google Maven 的 aar）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 2 步〕android.app.Dialog.setCancelable 的注释只说控制返回键能否取消，但 onTouchEvent 里点窗口外取消也要求 mCancelable 为真：setCancelable(false) 同时让点外部不关闭；setCanceledOnTouchOutside(true) 会把 mCancelable 置回 true
- 〔做法第 2 步〕安卓 layout_marginVertical 等于 layout_marginTop、layout_marginBottom 取同一值；与它们同时写时 layout_marginVertical 优先，layout_margin 又优先于包括 layout_marginVertical 在内的所有分边属性
- 〔做法第 2 步〕ArkUI 的 Length 取 number 时默认单位 vp；字符串不带单位时也按 vp
- 〔做法第 2 步〕组件没有另设 padding、margin 时都为 0（单位 vp）；padding、margin 设百分比时四边都以父容器的宽度为基础值，width 设百分比时以父容器宽度为基础值
- 〔做法第 2、3 步〕CustomDialogControllerOptions.autoCancel 不设时为 true，点遮罩层即关闭弹窗，设为 false 时点遮罩不关闭；注册了 onWillDismiss（API 12 起）时，点遮罩、侧滑、三键 back、键盘 ESC 这些交互式关闭不会立即关闭，要在回调里调 DismissDialogAction.dismiss() 才关闭
- 〔做法第 2、3 步〕Slider(options?: SliderOptions) 不设时 min 为 0、max 为 100、step 为 1、value 等于 min；min 大于或等于 max 时 min、max 回到 0 和 100；value 不在 [min, max] 内时取靠近的那一端；step 的取值范围是 [0.01, max - min]，设成小于 0 或超出上限时按默认值 1（上限文档写 max - min，声明注释写 max）
- 〔做法第 2、3 步〕安卓 ProgressBar（SeekBar 经 AbsSeekBar 继承它）的 android:min、android:max、android:progress 没设时分别为 0、100、0；android:min 和 setMin(int) 从 API 级别 26（Android 8.0）起才有，更早的系统上进度下限恒为 0
- 〔做法第 3 步〕if / else if 的条件可以用状态变量或常规变量：状态变量的值变化会实时重新渲染，常规变量变化不会触发界面更新
- 〔做法第 3 步〕ListView、GridView 等 AbsListView 上触摸点击一项时：这一项的 View 自身显式可获焦点、或含有可见且启用的显式可获焦点的子 View（平台 Button、ImageButton、CheckBox 等的默认样式都设 focusable=true），又没有用 descendantFocusability=blocksDescendants 挡住时，点这一项不走列表项点击；点在列表左右内边距里的也不走；adapter.isEnabled(position) 为 false 的项不分发。其余的项按 choiceMode 分：没设 choiceMode（默认 CHOICE_MODE_NONE）时调 OnItemClickListener.onItemClick(parent, view, position, id)，id 取 Adapter.getItemId(position)；CHOICE_MODE_SINGLE 时把该项设为选中并清掉其他项（点已选中的项仍保持选中），再调 onItemClick；CHOICE_MODE_MULTIPLE 时切换该项的选中状态，再调 onItemClick；CHOICE_MODE_MULTIPLE_MODAL 在多选 ActionMode 没开启时不改选中状态、照常调 onItemClick，已开启时切换该项的选中状态并回调 MultiChoiceModeListener.onItemCheckedStateChanged，不调 onItemClick。分发 onItemClick 时（AdapterView.performItemClick），有监听就先请求播放系统点击音效 SoundEffectConstants.CLICK 再调它（只在 View 的 soundEffectsEnabled 为 true——布局、style 和代码都没另设 android:soundEffectsEnabled、setSoundEffectsEnabled(false) 时即是——且用户在系统设置里开着触摸提示音时出声）；不论有没有监听，被点的项都发出无障碍点击事件 TYPE_VIEW_CLICKED
- 〔做法第 3 步〕Adapter.getItemId(position) 的返回值随适配器而定：ArrayAdapter、SimpleAdapter 返回 position 本身；CursorAdapter 在游标有效且能移到该行时返回 _id 列的值，否则返回 0；自定义 Adapter 取它自己 getItemId 的返回值。ListView 加了 header 或 footer（addHeaderView、addFooterView）时，列表实际用的适配器是外包一层的 HeaderViewListAdapter：onItemClick 收到的 position 把 header 行数算在内，id 取内层适配器的 getItemId(position − header 行数)，点到 header、footer 行时 id 为 -1（用 addHeaderView(View)、addFooterView(View) 加的行可点，用三参数重载传 isSelectable 为 false 加的行不可点）
- 〔做法第 3 步〕条件渲染 if/else 对父子关系是透明的，容器对子组件类型或数量的限制同样适用于分支里创建的组件：Grid 的子组件只支持 GridItem，在 Grid 里写 if/else 时分支里也只能放 GridItem；每个分支都要创建至少一个组件，不创建组件的空分支是语法错误
- 〔做法第 3 步〕LoadingProgress()（API 8 起，无参数、无子组件）显示加载动效，组件不可见时动效停止；enableLoading(value: boolean)（API 10 起，默认 true）设为 false 时只隐藏动效、组件仍然占位，通用属性 Visibility.Hidden 隐藏的是包括 border、padding 在内的整个组件范围
- 〔做法第 3 步〕$r('app.string.<name>') 引用本模块 resources 下 element/string.json 里定义的字符串资源（name 是定义资源时起的名字）；值里有 %1$s、%2$d 这类占位符时写成 $r('app.string.<name>', 参数1, 参数2) 依次替换；$r 得到的 Resource 里的资源 ID 重新编译后会变、不是固定值；在代码里也可经资源管理接口按名字取，如 getStringByNameSync('<name>')
- 〔做法第 3 步〕android.app.Dialog 的 cancel() 先投递 OnCancelListener 再调 dismiss()；dismiss() 只在对话框正在显示时移除窗口、调 onStop() 并投递 OnDismissListener。返回键在 mCancelable 为 true（默认即是，setCancelable(false) 关掉）时走 cancel()；点窗口外在 mCancelable 为 true 且窗口的 closeOnTouchOutside 为 true 时走 cancel()：closeOnTouchOutside 由代码 setCanceledOnTouchOutside(…) 设，代码没设时取对话框主题的 android:windowCloseOnTouchOutside，平台的对话框主题（Theme.Dialog、Theme.Holo.Dialog、Theme.Material.Dialog、Theme.Material.Light.Dialog.Alert、Theme.DeviceDefault.Dialog.Alert 等，取 @bool/config_closeDialogWhenTouchOutside，平台资源 android-30 到 android-37.0 都是 true）和 appcompat 的对话框主题与覆盖层（Theme.AppCompat.Dialog、Theme.AppCompat.Light.Dialog、Theme.AppCompat.DayNight.Dialog、ThemeOverlay.AppCompat.Dialog 及其 .Alert，appcompat 1.0.0 与 1.8.0 相同；material 1.14.0 的 MaterialComponents、Material3 对话框覆盖层以它们为父、没有改这一项）都设为 true，即应用和代码都没另设时点窗口外就取消。所以返回键、点窗口外、代码调 cancel() 或 dismiss() 都会触发 OnDismissListener，OnCancelListener 只在走 cancel() 的路径上触发；两个监听都经 Handler 消息投递，在 cancel() 或 dismiss() 返回之后才执行
- 〔做法第 3 步〕bindSheet(isShow: boolean, builder: CustomBuilder, options?: SheetOptions)（API 10 起）的半模态面板回退时，SheetOptions（继承 BindOptions）的 onWillDisappear（API 12 起）在回退动画开始前回调，onDisappear 在回退动画结束后回调；文档写明不允许在 onWillDisappear 里修改状态变量
- 〔做法第 3 步〕bindSheet 的 isShow 没用 $$ 或 !! 双向绑定时，用户以拖拽方式关闭半模态不会改 isShow 的值；注册了 SheetOptions.onWillDismiss（API 12 起）时，下拉、侧拉（侧滑、三键 back、键盘 ESC）、点遮罩、点关闭按钮这些交互式关闭不会立即关闭，要在回调里调 DismissSheetAction.dismiss() 才关闭
- 〔做法第 3 步〕CustomDialogController 的 CustomDialogControllerOptions.cancel 只在返回键、ESC 键和点遮罩层使弹窗退出时回调（未设置时什么都不做），文档没有把代码调 close() 关闭列进去；弹窗消失后的回调是 onDidDisappear（API 19 起，正常时序 onWillAppear → onDidAppear → onWillDisappear → onDidDisappear）
- 〔做法第 4 步〕Button(label) 形式的文本默认单行显示，文本长度超过按钮宽度时被截断
- 〔做法第 4 步〕Button 可以包含单个子组件；要放勾选图标和多行文字时子组件写成一个 Column 或 Row 容器
- 〔做法第 5 步〕Span 的通用事件只支持点击 onClick 和悬浮 onHover；Span 没有尺寸信息，点击事件 ClickEvent 的 target 属性无效
