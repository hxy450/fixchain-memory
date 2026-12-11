# TabLayout 由 fixed 的 fill／center 或 auto 定标签宽度时，按有效样式排页签

ID：`lesson-8664682ee6a61ecceefc` · 版本：2

[本主题](index.md)

## 何时使用

源 Material TabLayout 的 tabMode、tabGravity、标签样式或指示线由布局、主题或库默认决定。目标只用字符串页签或横竖恒定均分，导致条高、指示条、居中或溢出方式不符时适用。

## 适用情境

用于以文本和滑动条表达选中的水平页签，源样式可能来自库、主题或布局覆写。

## 例外与边界

- 源并非下划线页签或有自定义 Tab 视图时按其真实外观。已保留短列表和溢出两种呈现时沿用。

## 原因

字符串只指定标签文本，布局、字形和条状选中指示器仍走 ArkUI 默认值，容易与源高宽和选中状态不同。 固定页签的 fill 等分有效宽，center 同宽盒取实测最宽项并给整组留出两侧边距，放不下时固定模式才回到等分。auto 在放不下时保留可滚动。

## 做法

1. 读源有效 textAppearance、两态字色、条高、指示线及宽度策略。API 10 起在 TabContent 用 SubTabBarStyle.of(label).labelStyle({ font, selectedColor, unselectedColor }).indicator({ color, height, width })，Tabs 设置实得 barHeight。源线只随文字宽时 width 取 0，按整格时取实际格宽，色值按浅深资源。 源实例没写 tabMode、tabGravity 时，从实际 tabStyle 和控件的默认样式取值，Widget.Design.TabLayout 及未覆写这两项的子样式走第 2 步。
2. Widget.Design.TabLayout 的 fixed 默认布局，浅深在非横屏且 sw<600dp 时用 fill，横屏或 sw≥600dp 时用 center，实例或主题覆写取该分支实际值。源显式 tabMode=auto 时，用第 3 步相同的可容纳判定，能放下以最宽盒整组居中，放不下用 Tabs 的 Scrollable 保存原宽和滚动。
3. 固定 fill 时让页签盒等分实际条宽；固定 center 时按标签内容、实际内距与限宽量得最宽盒，Widget.Design.TabLayout 的默认左右内距各为 12vp，若它乘项数能放进条宽减去两侧各 16vp，按该宽等宽整组居中，放不下走固定 fill。用自定义页签盒时让下划线继续按源文字宽或实得格宽，并在窗口或文案变更后重算。

## 可选检查

- 在竖屏、横屏及一个标签变长的配置核当前选中项、标签盒与指示线，再核 fixed 放不下仍等分，auto 放不下可滚动。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-b0d293fe50601628c722](../../../store/cases/case-b0d293fe50601628c722/6d95f50479304037c98d6272e83476612b21381ffc2800d10c36764fcb11b018.json) · 结论：diagnosis, recommendation:3
  卡片版本：`6d95f50479304037c98d6272e83476612b21381ffc2800d10c36764fcb11b018`
- [case-c40332380c19d002090d](../../../store/cases/case-c40332380c19d002090d/20bb7342349e54c008f9c46196d69487091c394890d3a5be07f12a43862455f9.json) · 结论：diagnosis, recommendation:1, recommendation:5
  卡片版本：`20bb7342349e54c008f9c46196d69487091c394890d3a5be07f12a43862455f9`
