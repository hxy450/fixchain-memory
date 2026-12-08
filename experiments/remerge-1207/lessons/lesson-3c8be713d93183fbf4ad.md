<!-- lesson-3c8be713d93183fbf4ad · 由 lesson-bdc493f5950835f9bfcc 那组卡重新归并 · 新建 -->

# 源列表或宫格只固定部分轴时按源测量定项尺寸，撑满子层取本级剩余空间

## 何时使用

把 Adapter 行、GridView/ListView 项或 RecyclerView 的横向列表行迁入 ArkUI Grid/List 时，为 GridItem/ListItem 与其中的填充层确定宽高。

## 适用情境

源 GridView 只分配列宽，项根高由 Adapter 内容测出，目标为了让子层撑满，用 aspectRatio 或固定数字给项定高。也包括源端内容定高的横向行内有交叉轴 match_parent，或列内 match_parent 卡片带 layout_margin，目标直接用百分比代替源测量。

## 例外与边界

- 源端 Adapter 或运行期实际给了明确宽高的轴按那个值处理。实装布局的可见展开态若与静态 XML 矛盾，以同状态实测几何为准，缺展开态依据时只按源布局推导并标明该状态未核。
- 已经给本级正确的确定尺寸、子层百分比只填这个内容盒且边距已扣除时，保留百分比。

## 原因

Adapter 决定了每个轴的测量模式，百分比取的是有确定尺寸的祖先，宽高比又会让原本独立的两轴互相驱动。

## 做法

1. 先认出源端哪一轴由 Adapter 或父盒固定，哪一轴由条目内容测量。目标对内容定高用了 aspectRatio、猜测高度或子层 height('100%')，或者对定宽格同时写 width('100%') 和同层外边距时，按下面对应分支恢复源尺寸。
2. 仅 GridView 定列宽而行高随内容时，在确定列宽后按源项的测量条件算行高并给 GridItem 写高度；ListView 对无正数固定高的项同样取内容测量高度写给 ListItem。若叠放条目由 wrap_content ImageView 撑高且 adjustViewBounds=false，独立测量宽高，受列宽限制的宽只影响盒内绘制；高取密度缩放后的固有高加图片内距，并按项布局纳入根内距和其他子项，不从列宽推高。
3. 在只有 columnsTemplate 的垂直滚动 Grid 把源定列与行高分开写。源 XML 的 GridView 行列间距按 Android getDimensionPixelOffset 在 px 域截断后传给 rowsGap、columnsGap；代码传入的 px 数据按原来整数值映射。按项高和间距判断可见行数与滚动需求。
4. 内容定高的横向 Row 中，源 match_parent 装饰层要等行定高再填交叉轴。可把该子层设 alignSelf(ItemAlign.Stretch) 并去掉百分比高度；图标等有独立绘制尺寸时在拉伸层内按源图形尺寸居中。需要让子层使用百分比时，先按源兄弟内容、行框与 padding 给当前行定高。
5. 源端卡片 match_parent 加 layout_margin 时，把各侧 margin 放到 GridItem 或外层的 padding，卡片填扣除边距后的内盒；实测若给出独立固定卡宽与居中槽，按该宽和槽内居中实现。

来源支持：3 张卡 · 3 次迁移 · 3 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Android SDK 源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 例外与边界 / 做法第 1、2 步〕AbsListView 没收到条目的 LayoutParams 时用 MATCH_PARENT 宽和 WRAP_CONTENT 高；GridView 布局子项把 EXACTLY 列宽、UNSPECIFIED 高作为父规格，再结合子项 LayoutParams 生成实际规格，子项 match_parent 宽得列宽，wrap_content 宽最多为列宽，固定宽或高用指定值。
- 〔适用情境 / 例外与边界 / 做法第 2 步〕ListView.setupChild 从列表宽度规格扣掉两侧列表内距，再按条目 LayoutParams 生成宽度规格，高度参数为正数时按 EXACTLY 重测，其余传 UNSPECIFIED。
- 〔原因 / 做法第 2 步〕源 ImageView 未启用 adjustViewBounds 时，对固有宽高加各自轴的 padding、考虑建议最小值后各用自己的 MeasureSpec 取尺寸，CENTER_INSIDE 在内容盒按较小倍率缩小并居中，图形较小则保持原大小。
- 〔做法第 2 步〕Android 以 Bitmap 密度规则把位图宽、高由非零源 dpi 换算到不同的非零目标 dpi 时，每轴取 (px × 目标 dpi + (源 dpi >> 1)) / 源 dpi 的整数商；同密度或带 DENSITY_NONE 时保留原像素。
- 〔适用情境 / 做法第 2、3 步〕固定列数且只用列宽生成正方形 GridItem 时，固有高大于列宽的源条目会在纵向被压低，设备同一屏可见条目数增加，原本需滚动的内容可能全部显示。
- 〔做法第 3 步〕GridView 构造器使用 TypedArray.getDimensionPixelOffset 读取 horizontalSpacing、verticalSpacing；对于 XML 中的 dp 长度，偏移像素向零截断，代码 setHorizontalSpacing、setVerticalSpacing 直接接收整数 px。
- 〔做法第 2、3 步〕全局 GridAttribute.columnsTemplate(value: string): GridAttribute、columnsGap(value: Length): GridAttribute 和 rowsGap(value: Length): GridAttribute 自 API 7 可用；只设列模板的垂直 Grid 用模板定列，行由内容项决定，行列间距分别由两项 gap 指定。
- 〔标题 / 原因 / 例外与边界 / 做法第 1、2、4、5 步〕全局 ArkUI CommonMethod.width(value: Length): T、height(value: Length): T 自 API 7 可用，百分比参考有确定尺寸的容器，父级未定该轴时可能参考最近固定尺寸的祖先。
- 〔做法第 4 步〕Android 横向 LinearLayout 的交叉轴测量规格不是 EXACTLY 且子 View 高为 MATCH_PARENT 时，容器先完成自身高度测量，再给非 GONE 的 MATCH_PARENT 孩子按自身已测高度与 padding、margin 重测；纵向 LinearLayout 对 MATCH_PARENT 宽有对称处理。
- 〔原因 / 做法第 4 步〕ArkUI List 的内容定高行里给装饰子层 height('100%') 时，卡里记录了各条目被撑成视口高的表现。
- 〔做法第 4 步〕全局 CommonMethod.alignSelf(value: ItemAlign): T 自 API 7 可用；Row 或 Column 子项的 alignSelf 覆盖父级交叉轴对齐，ItemAlign.Stretch 填本行或本列交叉轴。
- 〔例外与边界 / 做法第 5 步〕Android 父级按 margin 量子 View 时从可用尺寸扣除父级 padding 和该子 View 两侧 margin；EXACTLY 约束下的 MATCH_PARENT 子 View 取扣除后的尺寸。
- 〔做法第 5 步〕全局 CommonMethod.padding(value: Padding | Length | LocalizedPadding): T 和 margin(value: Margin | Length | LocalizedMargin): T 自 API 7 可用，Localized 参数从 API 12 支持；padding 留在父盒内部，交叉轴上子组件外置 margin 计入它的占位尺寸。
