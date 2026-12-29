# 源组件按实际行数切换单行/多行版式（Material3 ListItem 的说明折行）时，目标按实测布局判断，不看换行符

## 何时使用

界面实现阶段，把 Compose Material3 ListItem（设置行、带说明的条目）改写成 ArkUI 自绘行，决定前置图标纵向对齐与上下内边距时

## 适用情境

源行是带 supportingContent、以 headlineContent 参数写标题的 Material3 ListItem，调用处不写对齐，单行与多行两种形态由组件按测量结果切换（material3 1.2.0 起按说明实际行数定；更早版本只按有没有 overline 和 supporting 定，折行不切换；1.5.0 起另有以尾随 content 写标题的重载和带 onClick、选中状态的重载，它们在触屏上按内容区高度是否达到 60dp 定居中或顶部对齐、默认上下内边距固定 10dp，照它们自己的规则写，不套用多行时加大内边距）；说明来自字符串资源，会随宽度、语言、字号自动折行而不含换行符；目标自绘 Row 要自己判断是否多行。

## 原因

多行形态是排版结果，不是字符串内容。用有没有换行符判断时，自动折成两行的说明被当成单行：图标仍纵向居中、上下留白偏小；判断写在共享行组件里时波及全部调用点。

## 做法

1. 用实际布局结果驱动单行/多行状态：量说明 Text 的实测高度（onSizeChange），与按当前字号换算的一行行高比较（如超过 1.5 倍行高算多行），或按实际可用宽度做文本测量；图标纵向对齐与行内上下内边距随这一个状态切换，不用 indexOf('\n') 一类字符串判断。

## 可选检查

- 用一条不含换行符、在设备宽度下会折两行的说明和一条单行说明各看一次图标位置与行内上下留白。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1（本条未用）；material3 1.5.0（另比对 1.0.1、1.1.2、1.2.0、1.2.1、1.3.2、1.4.0）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕以 headlineContent 参数写标题的 Material3 ListItem（material3 1.2.0 至 1.5.0）：supportingContent 的首基线与末基线不同即判为多行；说明多行、或同时有 overline 和 supporting 时是三行形态，只有其一时两行，都没有时单行。1.0.1、1.1.2 只按有没有 overline 和 supporting 定形态，说明折行不改变形态
- 〔做法第 1 步〕上述写法（material3 1.2.0 至 1.5.0）：三行形态时前置、文字块、尾部内容都顶部对齐、上下内边距各 12dp；单行、两行形态时都垂直居中、上下内边距各 8dp；两种形态左右内边距都是 16dp，前置内容与文字之间 16dp
- 〔做法第 1 步〕上述写法的行最小高度（含内边距）：单行 56dp、两行 72dp、三行 88dp，内容加上下内边距更高时按内容撑高（material3 1.2.0 至 1.5.0 的 ListTokens）
- 〔适用情境〕material3 1.5.0 另有以尾随 content 写标题的重载，以及带 onClick、selected、checked 的重载（headlineContent 写法在 1.5.0 标为废弃）：它们默认的 verticalAlignment 不看说明行数，触屏设备上内容区（不含内边距）高度小于 60dp 时居中、达到 60dp 时顶部对齐；调用处没另传 contentPadding 时，触屏上为左右 16dp、上下 10dp，不随单行多行切换（精确指针设备上分界为 56dp、上下内边距 12dp）
- 〔做法第 1 步〕Material3 ListItem 的说明文字默认用 bodyMedium（14sp、行高 20sp），标题默认用 bodyLarge（16sp、行高 24sp）；应用主题另设了排版样式时以应用的为准
- 〔原因〕ArkUI Text 没设 maxLines 时默认按可用宽度自动换行，渲染行数由宽度、字号和内容决定，字符串里没有换行符也会占多行
- 〔做法第 1 步〕onSizeChange(event: (oldValue: SizeOptions, newValue: SizeOptions) => void)（API 12 起）在布局变化使组件尺寸改变时回调，给出组件实际绘制出的宽高（number 按 vp）
- 〔做法第 1 步〕Text 可以直接给出实际行数：声明 controller: TextController = new TextController()，写 Text(内容, { controller: this.controller })，布局完成后调 this.controller.getLayoutManager().getLineCount()（均 API 12 起）；控制器没绑定或组件已销毁时 getLayoutManager 返回 undefined，内容变化后要等布局完成再取
- 〔做法第 1 步〕Text 的 lineHeight 传 number 时单位是 fp；要和以 vp 表示的实测高度比较，用 UIContext 换算：px2vp(fp2px(行高))（两个接口 API 12 起）
- 〔做法第 1 步〕按可用宽度离屏测量用 this.getUIContext().getMeasureUtils().measureTextSize({ textContent, constraintWidth, fontSize, lineHeight })（API 12 起）：constraintWidth 默认单位 vp，不传时按单行测宽；fontSize 为 number 时单位 fp，lineHeight 默认单位却是 vp；返回的宽高单位是 px，参数异常或内部失败时返回 undefined
- 〔做法第 1 步〕ArkUI Row 的 alignItems 默认 VerticalAlign.Center，顶部对齐要显式写 alignItems(VerticalAlign.Top)
