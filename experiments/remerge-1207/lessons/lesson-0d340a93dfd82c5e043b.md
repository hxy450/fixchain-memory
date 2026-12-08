<!-- lesson-0d340a93dfd82c5e043b · 由 lesson-bdc493f5950835f9bfcc 那组卡重新归并 · 新建 -->

# 列表行的 TextView 样式给出行数或文字度量时，保留行盒并独立映射进度轨道

## 何时使用

把 Android 的列表项 XML 或共享条目迁成 ArkUI Text 与线性 Progress，源端引用 style、TextAppearance 或组件主题时。

## 适用情境

目标给标题统一 maxLines(1)、用 maxLines 代替源 lines、按字号名称给次要文字赋值，或把线性进度条的 trackColor 写成与行状态背景同一个通用颜色键。

## 例外与边界

- 实际生效的是 maxLines 时只限制上界，源样式另有 minLines 或 lines 才占足相应的行高。
- 同色由源端状态样式明确规定时保留源同色；源端没有 trackColor 覆盖时按所在依赖版本和选中主题解析库的轨道回退值。

## 原因

源端布局没有内联值时仍会从样式或主题得到行数与排版。最小和最大行数产生不同的行盒。轨道色与选中行底色分别由进度组件和行状态提供，合成一个目标资源键会丢掉源端区别。

## 做法

1. 看到列表项 TextView 的 style/TextAppearance 指定行数和文字度量，而目标省略或统一写了默认值时，按当前布局覆盖、控件 style 和 TextAppearance 继承链取每一项有效值。若进度轨道也被套同行背景，分别按 LinearProgressIndicator 的布局、style 和主题取 trackColor，按源状态获取行背景。
2. 把源 maxLines=N 写成 Text.maxLines(N)，源 minLines=N 写成 Text.minLines(N)，源 lines=N 同时写两者。Text.minLines 从 API 22 的 Stage 模型可用；更低版本用与源字体、缩放和行距匹配的 N 行占位盒配合 maxLines。源来的是最大行数约束时让短文字按实际行数定高。
3. 对生效的字号、字重、字距和行高分别写 fontSize、fontWeight、letterSpacing、lineHeight，或提成共用文字样式。源字距按 em 提供时乘源字号换成 fp；每个标题、摘要或进度标签用自己的生效样式值。
4. 对 ArkUI Linear Progress 将源轨道用 backgroundColor 单独设置，行背景跟随外层选中、播放等分支。源端浅色、深色或状态分支提供不同颜色时，为两个用途各自保留匹配的资源值与状态引用。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Android SDK 源码 android-36.1，Material Components 1.3.0、1.14.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 原因 / 做法第 1、3 步〕Android TextView 构造时先取 TextAppearance 的基础文字属性，再读 TextView 的 TypedArray，其中 XML、控件 style 与主题按 obtainStyledAttributes 合并，后读取的适用属性可覆盖 TextAppearance。
- 〔例外与边界 / 做法第 2 步〕TextView.setLines(int) 同时设置最大与最小行数；setMaxLines(int) 只设置最大行数，setMinLines(int) 只设置最小行数。
- 〔做法第 2 步〕全局 ArkUI TextAttribute.maxLines(value: number): TextAttribute 自 API 7 限制显示行数，TextAttribute.minLines(minLines: Optional<number>): TextAttribute 自 API 22 在 Stage 可用，最小行数抬高短文本的显示高度，仍受最大行数及 constraintSize 限制。
- 〔做法第 2 步〕全局 ArkUI CommonMethod.height(value: Length): T 自 API 7 支持显式组件高度；当父布局给出不足的垂直空间时，显式行框仍受宿主约束或可能溢出。
- 〔做法第 3 步〕Android TextView 的 setLetterSpacing(float) 输入单位为 em，0 表示零附加字距，附加距离按当前文字大小缩放。
- 〔做法第 3 步〕全局 ArkUI TextAttribute.fontSize(value: number | string | Resource): TextAttribute、lineHeight(value: number | string | Resource): TextAttribute、letterSpacing(value: number | ResourceStr): TextAttribute 都自 API 7 可用，这三项的数字按 fp。API 22 起，有效的 lineHeightMultiple 会覆盖 lineHeight；API 20 起 letterSpacing 支持 Resource。
- 〔做法第 3 步〕全局 ArkUI TextAttribute.fontWeight(value: number | FontWeight | ResourceStr): TextAttribute 自 API 7 可用，未开启可变字重时数值接收 100–900 的整百字重；API 12 的 fontWeight(weight: number | FontWeight | ResourceStr, options?: FontSettingOptions): TextAttribute 支持可变字重配置。
- 〔原因 / 例外与边界 / 做法第 1、4 步〕Material Components 的 LinearProgressIndicator 借 linearProgressIndicatorStyle 及构造器默认样式解析 trackColor；在核过的 1.3.0 与 1.14.0 中，合并样式仍无 trackColor 时使用首个 indicatorColor 并乘主题的 android:disabledAlpha，1.14.0 的 Widget.Material3.LinearProgressIndicator 则在样式里另设轨道色。
- 〔做法第 4 步〕全局 ArkUI CommonMethod.backgroundColor(value: ResourceColor): T 自 API 7 可用，Linear Progress 上设置的是进度条轨道底色，设置在包裹组件上才影响外围包裹区域的背景。
