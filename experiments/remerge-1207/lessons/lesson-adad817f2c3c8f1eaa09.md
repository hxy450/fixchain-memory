<!-- lesson-adad817f2c3c8f1eaa09 · 由 lesson-75f4743dff663f50966b 那组卡重新归并 · 改写库里的 lesson-adad817f2c3c8f1eaa09 -->

# LinearLayout 权重轴先扣 margin：常规 0dp 权重项把间距移到容器，weightSum 不符或有自然尺寸时按源分配

## 何时使用

规格或布局实现阶段，把 Android LinearLayout 的 layout_weight、weightSum 及带权子项的间距落到有界 Row 或 Column 时。

## 适用情境

带权子项可能是同轴 0dp 且以单侧 margin 承担卡间距，也可能是 wrap_content、match_parent 或显式 weightSum 不等于参与布局的子项权重和。目标直接用 layoutWeight，导致子项可见宽不相等，或吞掉自然尺寸、留白与裁切行为。

## 例外与边界

- 源主轴确定、带权子项同轴均为 0dp、未设有效 weightSum 或它等于参与布局的权重和，且源同轴间距已由父级或非权重槽扣除时，保留按原权重的 layoutWeight。
- 源端是 Scroll 中的交叉轴跟随兄弟实际高度时，按该高度关系实现；主轴尺寸未确定或配置 measureWithLargestChild 时保留对应 LinearLayout 首测和复测规则。

## 原因

LinearLayout 在按权重分余量前已计入带权子项的主轴边距和自然尺寸。ArkUI 权重直接分配剩余主轴份额，带在加权节点上的边距会占掉该节点的可见尺寸，自然宽高及 Android 的 weightSum 起点也无法直接表达。

## 做法

1. 读源主轴尺寸、参与布局的子项权重和、weightSum、子项主轴尺寸和同轴边距。若源是有限主轴的 0dp 权重项且 weightSum 等于参与布局的权重和或未设，目标在加权子项上直挂同轴 margin 时走第 2 步；weightSum 不符或带权子项有自然尺寸时走第 3 步。
2. 规则间距由 Row/Column 的 space 承担；仅部分位置有间距时，在对应位置放固定主轴尺寸的非加权容器，或在 API 10 及以上用显式定尺寸的 Blank。外沿间距写父 padding，带权项只按原权重分扣完间距后的余量。
3. 需要复现源权重算法时，先测自然尺寸并扣边距等已占长度，在 px 域沿子项顺序用 share = (int)(w × 剩余余量 / 剩余权重和) 分配，每项算完同时扣 share 和 w。负余量也按此扣减。确定主轴上 0dp 带权项取份额，其余项用自然尺寸加份额，按 0 夹紧；分到 0 的项保留自然尺寸。显式写出尺寸和位置，剩余的有效空份额可用占位，超出边界的末项沿用源端裁切。
4. 带权 wrap_content 图片未设 adjustViewBounds 时，先按源位图密度取固有尺寸，照源 padding 和最小尺寸测量，只夹父级真正限制的那一轴。源图未另设 scaleType 时使用 ImageFit.Contain 在测出的图盒内等比绘制，将盒尺寸代入权重计算。
5. 规格写明 weightSum、参与布局的子项权重和、先扣的间距与无份额或超限项的处理。

## 可选检查

- 在权重与间距均可见的状态比对实际边界。自然尺寸分支抽查两到三个位置，含源端裁切或留白的末项。

来源支持：3 张卡 · 3 次迁移 · 3 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 做法第 1、2、3 步〕LinearLayout 在主轴 EXACTLY、带权子项主轴为 0dp 的常规路径中先将该子项的同轴 margin 计入 mTotalLength，扣除父 padding、间隔与其余已测占位后才分配余量；GONE 子项跳过。
- 〔适用情境 / 做法第 3、5 步〕LinearLayout 把大于 0 的显式 weightSum 用作分母，未设或非正时取非 GONE 子项 layout_weight 之和；在重新分配分支中每项 share 为 (int)(权重 × 剩余余量 / 剩余权重和)，然后逐项从余量和分母扣除本项，初始余量可以为负。
- 〔做法第 3、4 步〕LinearLayout 在主轴 EXACTLY 时，主轴为 0dp 的参与分配项复测尺寸取 share，原先已测量的 wrap_content、match_parent 或固定尺寸项对应已测尺寸加 share，复测的尺寸下限为 0；非 EXACTLY 的首测与 measureWithLargestChild 路径另有复测分支。
- 〔做法第 4 步〕Android ImageView 没设 adjustViewBounds、padding 为 0 且无更大建议最小尺寸时，wrap_content 的宽高各自按 drawable 固有尺寸与父测量上限求值，一轴被夹小不使另一轴随之等比缩小；未另设 scaleType 时为 FIT_CENTER。
- 〔做法第 4 步〕启用资源密度缩放的位图以相应 dpi 作源密度：ldpi 120、mdpi 160、hdpi 240、xhdpi 320、xxhdpi 480、xxxhdpi 640；目标密度不同且两者均非零时，Bitmap.scaleFromDensity 以 (像素 × 目标 dpi + 源 dpi / 2) / 源 dpi 做整数换算。
- 〔原因 / 做法第 1、2、3 步〕ArkUI layoutWeight(value: number | string): T 自 API 7 提供，仅在 Row、Column、Flex 的主轴起作用。父轴确定时，零权重或未配置权重的子项先占位，正权重项按比例取余量并忽略自身的显式 width/height，但保留最小尺寸；同一个容器已有正权重时各子项不再按 flexGrow/flexShrink 分配。
- 〔做法第 2 步〕Row 的 RowInterface(options?: RowOptions): RowAttribute 与 Column 的 ColumnInterface(options?: ColumnOptions): ColumnAttribute 自 API 7 提供，RowOptions.space 和 ColumnOptions.space 的类型均为 string | number，设置相邻子项的主轴间距；API 18 另有接受 RowOptionsV2 或 ColumnOptionsV2 的重载，未设 space 时相邻项无这项间距。
- 〔做法第 2、3 步〕ArkUI Blank(min?: number | string): BlankAttribute 自 API 7 提供；自 API 10 起在 Row/Column 主轴显式给 Blank 固定 width/height 且不设更大 min 时，固定尺寸不自动拉伸或压缩。没有布局权重的固定尺寸槽先于正权重项计入。
- 〔做法第 4 步〕Image 的 objectFit(value: ImageFit): ImageAttribute 自 API 7 提供；未另设时采取 Cover 并可能裁边，ImageFit.Contain 让图片保持比例缩放并在既定显示边界内完整显示。
- 〔适用情境 / 原因 / 做法第 2 步〕同一有界 Row 内，两子项各设 layoutWeight(1) 且仅一项在同轴设 margin 时，设备布局树显示带外边距的项可见宽度较小；两项同轴无 margin、间距由 Row.space 承担时，设备上两项宽度相同。
