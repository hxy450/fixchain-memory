<!-- lesson-5bc1b598c987bdbcd8f8 · 由 lesson-bc5b8558ab086168b462 那组卡重新归并 · 新建 -->

# TextView 的 lines 或 minLines 要给短文预留行高，ArkUI maxLines 只限制多行上限

## 何时使用

把 Android 内容决定高度的 TextView 移到 ArkUI Text 时，源有 lines 或 minLines，目标只写 maxLines 或短标题把卡片撑得比源端矮。

## 适用情境

固定 N 行的标题、设最小 N 行并允许增长的文字、以及仅设 maxLines 的标题外形相近，但内容不足时的占位要求不同。

## 例外与边界

- 源 TextView 的布局参数已经强制精确高度，或运行时 setter 改写行数模式时，按最终有效高度和显示规则转换。目标已同时落实上下限时保留。

## 原因

Android 的 lines 同时设置行数上下限。只复制上限会让短文按实际行数缩高；沿用固定高度又会把只有上限的标题撑高。

## 做法

1. 识别内容定高的 TextView 上实际生效的 android:lines、minLines、maxLines（含样式或 setter）以及目标只设上限的写法。lines=N 同时保留下限和上限，minLines 和 maxLines 单独出现时各只写对应限制。
2. 目标 API 22 起，在 Text 上以 .minLines(N).maxLines(N) 落实 lines=N；只有下限时仅设 minLines，只有上限时仅设 maxLines。按源配置给文字的行高和溢出方式，检查父级高度约束容得下预留行。
3. 目标 API 21 及以下，用文字外层容器的 constraintSize({ minHeight: ... }) 预留源端同字号、同字体缩放下 N 行盒的高度（含源首末行留白和内距，仅计一次）；源有上限时仍让 Text 设置 maxLines。只设置最小高度，让仅有最少行数的长文继续长高。

## 可选检查

- 以一行、恰好 N 行和超过 N 行的文案各跑一次，分别比较卡片高度、可见行数与溢出方式。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 原因 / 例外与边界 / 做法第 1 步〕对没有被 LayoutParams 强制精确高度的 TextView，setLines(int lines) 同时按行指定最大和最小高度；setMinLines 和 setMaxLines 分别控制一侧，后调用的 setter 可以改写对应的边界。XML 的 lines/minLines/maxLines 进入这些 setter。
- 〔做法第 1、2 步〕API 22 起 Stage 模型的 TextAttribute.minLines(minLines: Optional<number>): TextAttribute 为行数不足的文本预留最小显示高度，受 maxLines 对应高度与 constraintSize 共同约束；TextAttribute.maxLines(value: number): TextAttribute 自 API 7 起限制可显示行数，0 时隐藏文字内容，超长内容的截断方式由 textOverflow 决定。
- 〔做法第 2、3 步〕TextAttribute.lineHeight(value: number | string | Resource): TextAttribute 从 API 7 起设置行高，数值单位为 fp；非正值按字体大小自适应，与有效的 lineHeightMultiple 同设时后者生效。
- 〔做法第 3 步〕TextView 内容定高时 getDesiredHeight 会从文字布局取高度、加入 compound padding，再按行数模式的 mMinimum 补足缺少的行；includeFontPadding 和字体度量影响首末行高度。
- 〔做法第 3 步〕CommonMethod.constraintSize(value: ConstraintSizeOptions): T 从 API 7 起限制宽高范围，单设 minHeight 时可向上增长，最终仍受外层可用空间限制。
