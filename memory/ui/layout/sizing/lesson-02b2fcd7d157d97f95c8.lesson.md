# LinearLayout 以 gravity=center 摆放的 wrap_content 子项组转成 Row 时保留居中与按内容定宽，不给中间输入框 layoutWeight(1) 拉满

ID：`lesson-02b2fcd7d157d97f95c8` · 版本：4

[本主题](index.md)

## 何时使用

界面实现阶段，把数量步进器（减号、数量框、加号）一类居中的 wrap_content 子项组翻译成 ArkUI Row 时；把 Compose 居中 Column 里按内容测量的分段按钮行或按钮组转成 ArkUI Row 时

## 适用情境

源端 LinearLayout 设 gravity=center 与固定外边距，子项是 wrap_content 的按钮与 EditText；控件可能叠在带装饰的背景图（票券存根、竖虚线）上。也包括 Compose 源端把未写 fillMaxWidth 的 MultiChoiceSegmentedButtonRow、SingleChoiceSegmentedButtonRow 或按钮 Row 放在 horizontalAlignment = Alignment.CenterHorizontally 的 Column 里，调用处没给各段写 weight；目标准备给 Row 写 width('100%')、给各段 layoutWeight(1)。

## 例外与边界

- 只针对源端子项都是 wrap_content 的情形；源端中间项本来就是 layout_width=0dp 加 layout_weight，或 match_parent 撑满时，目标给它 layoutWeight(1) 是对的，保留，不改成按内容定宽。
- Compose 源端给分段按钮行或按钮 Row 写了 fillMaxWidth 或其他宽度修饰符时，按源端的修饰符定宽（fillMaxWidth 即撑满父宽），不改成按内容测量。

## 原因

给中间输入框 layoutWeight(1) 会把它拉满剩余宽度，两侧按钮被推到容器边缘，可能压住背景装饰；源端的居中与按内容定宽是需要同时保留的两条约束。来源中步进器把居中组改成拉伸，减号正好落在票券竖虚线上。

## 做法

1. Row 用 justifyContent(FlexAlign.Center)，子项按内容定宽（数量框按位数定宽），不给中间项 layoutWeight(1)。Compose 源端的组按内容测量时，Row 不写 width('100%')，由父 Column 的 alignItems(HorizontalAlign.Center) 居中，各段不加 layoutWeight(1) 去分父宽，组宽由各段文案、选中标记与段内留白决定：源端是 Material3 SingleChoiceSegmentedButtonRow 或 MultiChoiceSegmentedButtonRow 时各段等宽，每段取最宽那一段的内容宽，且不小于 58dp（源端没另传 contentPadding、icon 时，一段的内容宽是左右各 12dp 内边距加 18dp 图标位、8dp 间距与文案宽，未选中段不显示勾号也照算图标位；较短一段的内容在段内居中），目标给各段设同一宽度，不让各段按各自文案定宽；源端是普通按钮 Row 时，各按钮按各自内容定宽。
2. 控件叠在装饰背景图上时，先确定装饰在图中的相对位置，再按比例留出安全区。

## 可选检查

- 在选中、未选中与最长数值状态下对照源端截图，确认没有压住装饰。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-6ba16d2344b52f8fca51](../../../../store/cases/case-6ba16d2344b52f8fca51/049133935e593c3482e4b2a93c242f2508c140312c25adb8d809ab40065ca27c.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`049133935e593c3482e4b2a93c242f2508c140312c25adb8d809ab40065ca27c`
- [case-a7f3cebbbc21e262091b](../../../../store/cases/case-a7f3cebbbc21e262091b/79c8440d35b8c686a87d05d0adc53f3da53c0e4a31d66bacce1da972d62930d5.json) · 结论：diagnosis, recommendation:1
  卡片版本：`79c8440d35b8c686a87d05d0adc53f3da53c0e4a31d66bacce1da972d62930d5`
