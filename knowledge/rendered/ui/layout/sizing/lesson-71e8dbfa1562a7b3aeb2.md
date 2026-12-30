# 复用根节点带 layoutWeight 的 @Builder/子组件先看调用处父容器主轴：Row 里分宽，Column 里分高并挤走后续兄弟

## 何时使用

界面实现阶段，抽出或复用根节点带 layoutWeight 的标题/说明 @Builder、子组件，把它放进上下排列的区块时

## 适用情境

ArkUI 页面抽出共享的标题+说明列（Column 根节点带 alignItems(HorizontalAlign.Start).layoutWeight(1)，供各设置行的 Row 里占剩余宽度），同一 builder 又作为纵向 Column 的首项使用，下面还有其他控件（如一排选择按钮）；区块常在按内容定高的半模态或面板里。

## 原因

layoutWeight 按直接父容器的主轴分配剩余空间。写给横向行的权重进了 Column 就变成分配高度：标题列吃掉剩余高度，面板被撑高，后面的兄弟控件被推出可视区；编译不报错。

## 做法

1. 调用前看直接父容器：只有横向 Row 里的调用点让它带 layoutWeight(1)。纵向调用点在 builder 外套 Row().width('100%')；或让 builder 根节点不带权重，在各横向调用处用 Column().layoutWeight(1) 包一层（标题列要靠起始侧时包裹列设 alignItems(HorizontalAlign.Start)：Column 默认 HorizontalAlign.Center，按内容定宽的标题列会在包裹列里水平居中）。
2. 给这个共享 builder 新增调用点时，按名称搜出全部调用点逐个核父容器主轴；源布局各项为 wrap_content 时，纵向上不应有子项吃剩余空间。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 原因〕layoutWeight(value: number | string) 是通用属性（声明在 CommonMethod 上，任何组件都能链式调用，本机声明首段 @since 7），只在 Row、Column、Flex 布局中生效，按父容器主轴分配：Row 里分宽度，Column 里分高度，Flex 里随 direction（默认 FlexDirection.Row，即分宽度）
- 〔原因〕父容器尺寸确定时，没设 layoutWeight 或生效值为 0 的子组件先占位，主轴上剩下的空间由生效值大于 0 的子组件按权重分，分配时忽略这些子组件自身的 width/height 设置（minWidth/minHeight 约束仍保留）；默认值 0，小于 0 按 0 处理
- 〔适用情境 / 做法第 1 步〕Column、Row 不设宽高时在主轴和交叉轴上都按子组件自适应大小；文档写的 layoutWeight 适用场景是父容器主轴尺寸确定（如 Row 设了 width('100%')）
- 〔原因〕按内容定高的面板里，纵向 Column 的子项带 layoutWeight(1) 时，设备上面板被撑到接近全屏：该子项内容下方出现大片空白，同一 Column 里排在它后面的控件在可视区里看不到
- 〔做法第 1 步〕Column 的 alignItems(value: HorizontalAlign) 默认 HorizontalAlign.Center：Column 没另设 alignItems 时，比它窄的子组件（如不设宽、按内容定宽的内层 Column）水平居中
