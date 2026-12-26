# clipToPadding=false 的首尾留白写 contentStart/EndOffset，不用 .padding 或 .clip(false)

## 何时使用

规格提取与界面实现阶段，为列表、瀑布流等滚动容器映射源布局的 clipToPadding、clipChildren、决定首尾留白写在哪个属性上，并把子页面嵌入宿主页内容区时

## 适用情境

源 RecyclerView 设 clipToPadding=false 并带滚动方向内边距（含运行时按系统栏避让值追加的底部内边距），内容要能滚进并显示在留白区；或它约束在搜索框、筛选栏或宿主工具栏之下；目标 List/WaterFlow 上方有同级的输入框、筛选按钮或顶栏，子页面嵌在宿主页的内容区里；映射参考里可能只有 clipToOutline 一行。

## 原因

clipToPadding=false 只让条目画进列表自己的内边距区，列表仍在自身边界内裁切（列表的父布局保持默认 clipChildren=true 时；父布局设了 clipChildren=false 时条目还能画出列表边界；不论哪种，画出列表边界的部分都接不到触摸）；ArkUI 的 .clip(false) 关掉组件边界裁切，滚动内容越过边界画到兄弟控件上，盖住顶栏、搜索框和筛选按钮，点击也落到卡片上。宿主内容区不裁切时，嵌入的子页面同样会越界。另一头，用 List.padding 加 clipContent(ContentClipMode.BOUNDARY) 承接留白时，裁剪模式只决定内容画到哪里：HarmonyOS 6.1.0 模拟器实测，整个落在底部内边距区里的行仍不绘制，停在初始位置时该处是空白。

## 做法

1. 滚动容器保持默认的组件边界裁切，不写 .clip(false)。源容器在滚动方向带内边距时，首尾值写成 .contentStartOffset()/.contentEndOffset()（底部内边距连同系统避让值一起放进 contentEndOffset），不写成 .padding 的滚动方向两边，也不用 .padding 加 clipContent(ContentClipMode.BOUNDARY) 代替。
2. 源布局把滚动区约束在顶栏、搜索框或筛选栏之下时，确认滚动容器或其宿主内容区至少有一层 .clip(true) 裁到该区域；把子页面嵌入宿主内容区时，也给宿主内容区加裁切。
3. 交叉轴方向的内边距仍用 .padding（要让阴影等画进这段内边距时设 clipContent(ContentClipMode.BOUNDARY)）。Grid、WaterFlow、Scroll 自 API 22 起也有 contentStartOffset、contentEndOffset，要兼容更低版本时这几种在内容首尾加等高占位。

## 可选检查

- 准备超过一屏、含高图片或长正文的列表与网格，滚动后点顶栏按钮、搜索框和筛选按钮，确认仍可见且点击不落到卡片上
- 放超过一屏的数据，列表停在初始位置不滚动，对照源端同一位置看底部留白区里下一行是否画出来

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 本次只核文档与鸿蒙声明；android.view 出处的旧条目沿用此前按 android-36.1 源码的核实、本次本机无源码未重核。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕安卓 ViewGroup 在布局 XML、style 和代码都没另设 clipToPadding 时默认 true，这项裁切只在内边距不为 0 时起作用：为 true 时 dispatchDraw 先把画布裁到内边距以内再画子 View（EdgeEffect 只按内边距区调整大小、不裁），为 false 时子 View 可以画进这个 ViewGroup 的内边距区
- 〔原因〕安卓 View 会不会被裁在自身边界内，由它的父 ViewGroup 的 clipChildren 决定（父布局的 XML、style 和代码都没另设时默认 true；硬件加速时经 RenderNode.setClipToBounds(父的 getClipChildren())，软件绘制时由父按子 View 边界 clipRect；View 另设了 clipBounds 或 clipToOutline 时还会按它们再裁）：列表的父布局保持默认 clipChildren=true 时，列表设 clipToPadding=false 只让子项画进列表自己的内边距区、画不出列表边界；父布局设 clipChildren=false 时，列表（clipToPadding=false 或没有内边距）的子项才能画出列表边界，但仍被裁在父布局自己的边界内，除非再上一层也设了 clipChildren=false
- 〔原因〕安卓 ViewGroup.dispatchTouchEvent 只把按下事件派给边界包含触点（按滚动和变换换算后）的子 View（isTransformedTouchPointInView → View.pointInView），与 clipChildren、clipToPadding 无关；子 View 画出父 View 边界的那部分接不到触摸
- 〔原因 / 做法第 2 步〕ArkUI 通用属性 clip(value: boolean)（CommonMethod，API 12 起；API 7 起的 boolean | 形状联合重载自 API 12 起废弃；API 18 起另有 clip(clip: Optional<boolean>)，传 undefined 恢复不裁剪）：true 时子组件超出当前组件范围的部分被裁掉、并且不响应绑定的手势事件；false 时不裁剪；没有设置时默认不裁剪，Stack、Column 这类容器的子组件可以画出容器之外
- 〔原因 / 做法第 1 步〕List、WaterFlow、Grid、Scroll 的通用属性 clip 默认值是 true（各组件「属性」的说明里写明），不写 clip 时按组件边界裁切子组件；对它们写 .clip(false) 就关掉这层按组件边界的裁切
- 〔做法第 1 步〕滚动组件通用属性 clipContent(clip: ContentClipMode | RectShape)（ScrollableCommonMethod，API 14 起）设内容层裁剪区域，只裁子节点、不影响背景；ContentClipMode.CONTENT_ONLY = 0 按内容区（内边距以内）裁，BOUNDARY = 1 按组件区域（含内边距）裁，SAFE_AREA = 2 按组件配置的安全区裁；默认值 Grid、Scroll 为 BOUNDARY，List、WaterFlow 为 CONTENT_ONLY（内边距区的内容裁掉不显示）；传 RectShape 时只认宽高和相对组件左上角的 offset，不支持圆角
- 〔做法第 1 步〕List 的内容首尾偏移：contentStartOffset(value: number)、contentEndOffset(value: number)（API 11 起），API 22 起另有 (offset: number | Resource)；单位 vp，默认 0，负数按默认值处理；列表滚到起始（末尾）位置时内容与列表显示区域边界保留这段距离；两者之和超过 List 内容区长度时两个值都置 0
- 〔做法第 3 步〕Grid、WaterFlow、Scroll 的 contentStartOffset(offset: number | Resource)、contentEndOffset(offset: number | Resource) 是滚动组件通用属性，API 22 起；单位 vp，默认 0；两者之和超过滚动组件内容区长度时两个值都置 0
- 〔原因 / 做法第 1 步〕List 只布局显示区域加其外 cachedCount 行的内容，预加载的 ListItem 默认不参与绘制；cachedCount(count: number, show: boolean)（API 14 起）的 show 默认 false，设 true 时显示预加载节点，配合 clip 或 clipContent 能画出显示区域外的这些节点（只有懒加载场景会预加载，非懒加载场景全量加载，两种场景都只布局显示区域加其外 cachedCount 的内容）
- 〔原因 / 做法第 1 步〕clipContent 文档注明：API 版本 26.0.0 起内容层裁剪区域内的子组件支持正常显示；此前版本当 List 的内容层裁剪区域大于组件自身时，完全在组件区域外但在裁剪区域内的子组件默认不显示（26.0.0 超出本机 SDK 的 API 23）
- 〔原因〕ArkUI 命中测试在按下时自上而下、自右向左遍历组件树收集手势和事件；组件树里排在后面的兄弟（右子树）显示在排在前面的兄弟之上；触摸测试模式为默认 HitTestMode.Default 的组件命中后会阻塞兄弟组件
- 〔原因〕List、WaterFlow 写了 .padding(…).clip(false)、放在同一父容器里的顶栏、搜索框或筛选按钮下方时，设备上滚动内容越过列表上边界画在这些控件之上，点这些控件时点击落到越界的卡片上；子页面嵌在宿主页内容区的 Stack 里、这个 Stack 只设了宽、layoutWeight 和 padding 而没设 clip 时，子页面列表的越界内容同样盖住宿主的标题栏和菜单按钮
- 〔原因 / 做法第 1 步〕List 写 .padding({ top, bottom }) 加 .clipContent(ContentClipMode.BOUNDARY) 时，HarmonyOS 6.1.0 模拟器上整个落在底部内边距区里的项不绘制：列表停在初始位置时那里是空白，上滑一段后这一项才出现
