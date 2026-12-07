# 用页内覆层承载 Activity 级 Dialog 时挂在覆盖整窗的宿主根，按钮行先按源取值定高再让分隔线撑满（平台 AlertDialog 的按钮条取平台样式或实测，不默认 48vp）

## 何时使用

界面实现阶段，按项目已采用的页内覆层写法（条件渲染的全幅遮罩 + 卡片，或整屏浮层）改写 Android Dialog，确定覆层挂载层级与卡片、按钮行的高度约束时

## 适用情境

源弹窗由 Activity 创建（如 Fragment 中 new XxxDialog(getActivity(), ...)），样式继承 Theme.Dialog、windowIsFloating=true，布局是固定宽、wrap_content 高的卡片，按钮行内有 layout_height=match_parent 的竖分隔 View；触发按钮位于 Tabs 子页或嵌套组件内。 也包括按钮由 AlertDialog.Builder 的 setPositive/Negative/NeutralButton 生成、源布局里没有按钮行，按钮条外观来自主题的平台对话框样式。 也包括源端 Compose 全屏 Dialog（usePlatformDefaultWidth=false，如图片查看器）改成页面根 Stack 里条件挂载的整屏浮层，同一 Stack 中顶栏等兄弟设了 zIndex（源端 Modifier.zIndex）。

## 例外与边界

- 改用 openCustomDialog、bindSheet 等系统弹窗 API 时，遮罩由框架负责（openCustomDialog 默认挂在应用窗口根节点、蒙层盖整窗；levelMode 设为 EMBEDDED 时挂在页面内、蒙层按父节点约束显示；isModal 为 false 或 bindSheet 为跟手样式时默认无蒙层），按真弹窗写法处理

## 原因

覆层挂在触发按钮所在的 Tab 子组件里，遮罩只盖到该子组件区域，底部 Tab 栏仍亮、仍可点；覆层挂进了宿主根 Stack，但同一 Stack 里顶栏等兄弟设了 zIndex 而覆层没设时，兄弟先按 zIndex 叠放、相等才按声明顺序，顶栏仍画在覆层之上；按钮行不定高而只给分隔线 Stretch 时，Stretch 子项会把行和卡片撑到父容器全高。来源中写者已读到 Dialog 由 Activity 创建、Theme.Dialog 浮动窗口、卡片 wrap_content 与按钮行实测高度，宿主根 Stack 上也已挂过同类弹窗，仍把覆层写进 Tab 内；真机 dump 显示卡片撑成全高、dim 未盖住 Tab 栏，随后才改为宿主根挂载并给按钮行定高。平台对话框的按钮条高度不在应用源码里；经验摘要里的“按钮行先定高（48vp）”会被直接当作取值。

## 做法

1. 源弹窗属于 Activity 窗口时，覆层挂在覆盖整个窗口的宿主根容器（如主页根 Stack），不挂在触发按钮所在的子组件；子组件通过共享状态或回调请求宿主显示和关闭，返回键拦截也放在宿主。 挂到宿主根后列出同一 Stack 里设了 zIndex 的兄弟（如顶栏），在覆层这一 Stack 直接子节点上设高于它们的 zIndex：同一容器的兄弟 zIndex 大者在上、相等才按声明顺序，zIndex 不跨容器比较，覆层声明在后也压不过带 zIndex 的兄弟。
2. 转换按钮行里 match_parent 高的分隔 View 时，先给所在 Row 确定高度：应用布局里的按钮取源按钮实测或由 padding 与字号计算；平台 AlertDialog 的按钮条取平台样式或源端实测（如 Holo 按钮条实测约 53.33dp，上方另有分隔线；平台样式只给按钮最小高 alert_dialog_button_bar_height：48dip，可用屏高 ≥720dp 时 54dip，Material 与 AppCompat 按钮条另有上下各 4dp 内边距），取不到标待核，不默认 48vp。再让分隔线 Stretch 或取 100%；不让未定高 Row 中的 Stretch 子项决定卡片高度。

## 可选检查

- 覆层写完用真机 dump 核两组 bounds：卡片高度接近源端实测，遮罩覆盖源 dim 覆盖的整个窗口（含底部 Tab 栏与设了 zIndex 的顶栏）。

来源支持：3 张卡 · 3 次迁移 · 3 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 android-30、android-36、android-37.0 的平台资源；android-36.1 的源码；androidx.compose.ui:ui 1.0.0、ui-android 1.13.1（Google Maven 源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕android.app.Dialog 构造时用传入的 Context 取得呈现对话框的 WindowManager 和基础主题：用 Activity 创建的 Dialog 是由该 Activity 的 WindowManager 添加的独立窗口，不在任何 Fragment 的视图树里
- 〔适用情境 / 做法第 1 步〕对话框主题继承平台 Theme.Dialog、应用的对话框主题和代码都没另设 windowIsFloating、backgroundDimEnabled、backgroundDimAmount（也没调 setDimAmount）时：Theme.Dialog 设 windowIsFloating=true；backgroundDimEnabled 在平台主题链上都没设，PhoneWindow 生成窗口时按 windowIsFloating 的值决定是否加 FLAG_DIM_BEHIND，所以浮动的对话框窗口默认让背后变暗；变暗程度取 backgroundDimAmount，基础主题 Theme 为 0.6（Theme.Holo.Dialog、Theme.Material.Dialog、Theme.Material.Light.Dialog 和 DeviceDefault 的 Dialog 主题同样是 windowIsFloating=true、0.6，其中 0.6 继承自基础主题 Theme.Holo、Theme.Material、Theme.Material.Light——这三个基础主题本身 windowIsFloating=false、不是浮动窗口；深浅色主题一样，手机和平板配置下 android-30 至 android-37.0 相同）：对话框是浮动窗口，背后整个窗口按 0.6 变暗；手表配置（values-watch）另有重定义：Material 与 DeviceDefault 的 Dialog 主题在 android-30 至 android-34 为 windowIsFloating=false（不浮动、背后不变暗），android-35 与手机相同，android-36 起 windowIsFloating=true 但 backgroundDimEnabled=false（背后不变暗）
- 〔适用情境 / 做法第 1 步〕Compose 的 Dialog(onDismissRequest, properties, content)（androidx.compose.ui:ui 1.0.0 与 1.13.1）在组合中存在期间显示，内容由一个用宿主 View 的 Context 新建的安卓 Dialog 承载（1.0.0 继承 android.app.Dialog，1.13.1 继承 androidx.activity.ComponentDialog），是 Activity 内容视图之外的独立窗口；DialogProperties.usePlatformDefaultWidth 没另设时为 true（内容宽度限在比屏宽小的平台默认宽度内），设为 false 时不受这个限制
- 〔适用情境 / 做法第 1 步〕Compose 的 Modifier.zIndex(zIndex: Float)（androidx.compose.ui:ui 1.0.0 与 1.13.1 相同）只决定同一父布局的子项之间的绘制顺序：值大的画在值小的上面，相等时按父布局放置子项的原顺序；同一布局上有多个 zIndex 修饰符时取它们的和；没设时为 0
- 〔做法第 1 步〕自定义组件的 onBackPress 只对 @Entry 装饰的组件生效；返回 true 表示页面自己处理返回，返回 false（默认）走默认返回逻辑
- 〔原因 / 做法第 1 步〕条件渲染的全幅遮罩加卡片挂在 Tabs 子页组件内时，真机上遮罩只覆盖该子组件的区域，底部 Tab 栏不被遮住、仍可点击
- 〔原因 / 做法第 1 步〕zIndex(value: number)（通用属性，首段 @since 7）只决定同一容器中兄弟组件的显示层级：值大的盖在值小的上方，不同容器内的组件不能靠 zIndex 跨容器改变层级；没设时为 0。新增或减少兄弟节点时（如用 if 条件挂载一个兄弟），zIndex 相等的按声明顺序显示、后声明的在上；不增减兄弟节点、只动态改 zIndex 时，在改动前的层级顺序上做稳定排序，改成相等时层级不变
- 〔原因 / 做法第 1 步〕页面根 Stack 里顶栏兄弟设了 zIndex(1)、条件挂载且声明在后的整屏浮层根没设 zIndex 时，设备上顶栏仍画在浮层上方
- 〔例外与边界〕bindContentCover(isShow: boolean, builder: CustomBuilder, type?: ModalTransition) 与 bindContentCover(isShow: boolean, builder: CustomBuilder, options?: ContentCoverOptions)（通用属性，首段 @since 10，只能在 Stage 模型下用）给组件绑定全屏模态页面，isShow 控制显示和隐藏；type 没设时为 ModalTransition.DEFAULT（上下切换转场），NONE 为无动画、ALPHA 为透明度渐变，与 transition 同时设时只有 transition 生效；全屏模态不支持横竖屏切换、不支持路由跳转；不能在 attributeModifier 里调用
- 〔原因 / 做法第 2 步〕ItemAlign.Stretch：除设了 FlexWrap.Wrap / WrapReverse 的 Flex 外，元素无论是否设了尺寸，都沿交叉轴拉伸到容器尺寸
- 〔原因 / 做法第 2 步〕按钮 Row 没有确定高度、其中的竖分隔线按 Stretch 拉伸时，真机上 Row 和外层卡片被撑到父容器的全高
- 〔原因 / 做法第 2 步〕Row 没设宽或高时，在该方向上按子组件大小自适应；alignItems(value: VerticalAlign) 没设时为 VerticalAlign.Center，子组件在 Row 里垂直居中
- 〔原因 / 做法第 2 步〕Row 没设高度、里面的 Blank 设 height('100%') 时，设备上 Row 被撑到父容器（整屏浮层）的全高，Row 里的按钮按默认的垂直居中落在屏幕中部
- 〔做法第 2 步〕平台 Material 警告框按钮样式 Widget.Material.Button.ButtonBar.AlertDialog（Theme.Material 的 buttonBarButtonStyle；Theme.Material.Light 用的 Widget.Material.Light.Button.ButtonBar.AlertDialog 继承它，DeviceDefault 主题用的 Widget.DeviceDefault.Button.ButtonBar.AlertDialog 取同一个尺寸）在按钮没有另设 style 或 minHeight 时，minHeight 取 alert_dialog_button_bar_height，值按配置分（android-30 至 android-37.0 相同）：竖屏手机可用高度 screenHeightDp 不到 720dp 时 48dip（values），到 720dp 及以上时 54dip（values-h720dp；targetSdk 35 以下 screenHeightDp 不含状态栏和导航栏，35 起含系统栏，常见手机竖屏两种情形都有）；手机横屏 48dip；平板竖屏 54dip，横屏时 sw 不到 720dp 为 48dip、到 720dp 为 54dip；手表（values-watch）为 0dp。这只是按钮最小高，不是按钮条总高
- 〔做法第 2 步〕平台 Material 警告框的按钮条布局 alert_dialog_button_bar_material（android-30 至 android-37.0 相同，只有 layout/ 一份）里 ButtonBarLayout 设 paddingTop、paddingBottom 各 4dp，paddingStart、paddingEnd 各 12dp；按钮横排放得下时按钮条高为 4dp + 按钮高 + 4dp，横排放不下时（allowStacking 没另设为 false）ButtonBarLayout 转为竖排堆叠，按钮条随之变高
