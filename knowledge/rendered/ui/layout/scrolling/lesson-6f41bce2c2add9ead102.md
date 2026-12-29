# 源端 RecyclerView 用无参 CarouselLayoutManager 时按多浏览轮播实现，不写固定宽横滑

## 何时使用

规格提取、派工与界面实现阶段，为源端挂 Material CarouselLayoutManager 的横向 RecyclerView 决定各卡宽度和滚动布局时

## 适用情境

源端 RecyclerView 使用无参 CarouselLayoutManager()，item 根是 MaskableFrameLayout 并声明固定宽高；目标准备用 ArkUI 横向 Scroll/List 按该固定宽排卡，容器放不下下一张整卡。

## 例外与边界

- 源端给 CarouselLayoutManager 传了其他 CarouselStrategy 或改了对齐方式时，按所传策略与对齐实现

## 原因

无参构造是起始对齐的多浏览策略，卡宽由布局器按容器宽与滚动位置决定，item 声明宽只是大卡目标值；按固定宽横滑会让下一张卡在容器边缘被直接切断。

## 做法

1. 规格写成起始对齐的多浏览轮播：可见区按容器宽排大卡、中卡、小卡正好填满，item 声明宽只作大卡目标宽，卡宽随滚动位置在三档间连续变化，窄卡按 item 根上声明的圆角裁切（MaskableFrameLayout 没设 shapeAppearance 时裁切边是直角）、显示内容中段；不写成固定宽卡片居中、两侧露出。
2. 实现时按容器宽与滚动偏移计算每张卡的当前宽度（尺寸计算做成纯函数便于单测），卡内图片与文字按大卡宽布局、居中裁切；两张、三张与滑到末尾分别成排布。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 material 1.14.0-alpha05（另比对 1.8.0、1.9.0、1.10.0、1.11.0、1.12.0）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕应用没有另设策略和方向时，无参 CarouselLayoutManager()（material 1.9.0 起有轮播组件）使用 MultiBrowseCarouselStrategy、水平方向；XML 里用 app:layoutManager 声明时默认策略同样是多浏览，方向随版本：1.9.0 回落到无参构造（水平）；1.10.0 取 RecyclerView 的 android:orientation、没写时为竖向；1.11.0 起这个构造不再按 android:orientation 取值，没写 carousel_alignment 时为水平（写了它会影响方向取值，要别的方向用代码 setOrientation）。
- 〔原因〕material 1.11.0 起轮播对齐可设为 ALIGNMENT_START 或 ALIGNMENT_CENTER，代码和布局没设 carousel_alignment 时为 ALIGNMENT_START（大卡从起始端排）；1.10.0 还没有这个设置。
- 〔做法第 1、2 步〕material 1.9.0 起的多浏览策略里，大卡目标宽 = min(item 测得宽 + 左右 margin, 容器宽)；小卡目标宽取 item 测得宽的 1/3 并限制在 40dp 到 56dp 一档（margin 另计；1.12.0 起代码可用 setSmallItemSizeMin/Max 另设）；中卡目标为大、小两者的平均。
- 〔做法第 1、2 步〕material 1.9.0 起、起始对齐时，排布从 1 个小卡、1 或 0 个中卡、若干张大卡的组合里挑「大卡宽改动量 × 组合优先序（大卡张数多的排前）」最小的一种：先在小卡取值范围内伸缩小卡填满容器，再反算大卡宽，中卡可再让出或吸收约 10%（有小卡时要求大卡宽于中卡、中卡宽于小卡），所以实际大卡宽可以不等于 item 声明宽。
- 〔做法第 1、2 步〕多浏览策略在 material 1.11.0 起：容器太窄时不排小卡（容器宽小于两个最小小卡含 margin；1.13.0 起等于两倍时也算），item 总数少于排布所需位置时先减小卡、再减中卡（中卡最多减到 1 个，大卡不减）；1.13.0 起若中卡、小卡都为 0 而容器宽超过两个最小小卡，再补回 1 个小卡。
- 〔做法第 2 步〕横向轮播里每张卡都按排布的大卡宽测量（声明宽只用于首次测量算排布），滚动中变窄靠遮罩裁切：应用没有用 OnMaskChangedListener 改卡内内容时，卡内文字图片按大卡宽排版、不随可见宽重排；高取 item 声明高。
- 〔做法第 2 步〕起始对齐的多浏览轮播在起点和末端排布不同：默认排布大卡在起始端；滚近末端时大卡所在的位置段逐格移向结束端，末端时大卡靠结束端、窄卡在起始端（条目少到滚不动时没有这一变化）。
- 〔做法第 1 步〕轮播的容器宽取 RecyclerView 的整宽 getWidth()，算排布时不扣它的左右 padding（material 1.12.0 起 clipToPadding=false 时，起点和终点另按左右 padding 平移排布）；item 根必须是 MaskableFrameLayout（或其他 Maskable），否则抛 IllegalStateException。
- 〔例外与边界〕传入其他策略时排布不同，例如 UncontainedCarouselStrategy（material 1.11.0 起）不改大卡的 item 原宽、能排几张排几张，末端的卡被容器切掉；HeroCarouselStrategy（1.10.0 起）以大卡配小卡预览（起始对齐时一侧一张，居中对齐时两侧各一张，容器够宽可排多张大卡）；FullScreenCarouselStrategy（1.11.0 起）一次一张铺满。
- 〔做法第 2 步〕ArkUI Scroll 的 onDidScroll（API 12 起）给的 xOffset 是相对上一帧的偏移量（vp），不是总偏移；总偏移用绑定的 Scroller.currentOffset().xOffset 读。
- 〔做法第 2 步〕ArkUI 容器默认不裁剪超出自身的子组件，clip(true)（API 12 起）后按自身边缘轮廓（含 borderRadius 圆角）裁剪；Stack 默认 Alignment.Center，比 Stack 宽的子组件居中摆放，配合 clip 即只露中段。
