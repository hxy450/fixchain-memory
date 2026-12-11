# 弹窗的确认区包含复合内容或充满交叉轴的分隔线时，保留整盒约束与提交顺序

ID：`lesson-4d08e60c13efbde98b8d` · 版本：6

[本主题](index.md)

## 何时使用

Activity 或 Fragment 经 Helper、Binding.inflate、inflate(R.layout…) 或 setContentView 打开专用弹窗。源可点确认区有勾选、图标或主次文案，目标只传单行 label，或公共弹窗接线准备替换更完整的局部 Builder。只画静态勾选、点击即提交、确认失败提示被固定键盘挤掉时也适用。源 wrap_content 卡片的按钮行带 layout_height=match_parent 的竖分隔线，而目标未定高 Row 用 Stretch 或百分比高并把卡片撑满时也适用。

## 适用情境

用于编写或实现主弹窗与二次确认契约，包括回填占位 Builder 和共享弹窗的普通、严格等实际变体。布局、反馈、守卫、持久化、关闭及退出由各变体实际装载的布局和监听共同决定。

## 例外与边界

- 现有公共弹窗完整表达源控件结构、时机、提示和关闭规则时沿用。
- 已批准的平台替代或需求变更按批准分支实施并登记可见差异。

## 原因

单行标签重载没有自定义内容槽，复合确认区会丢勾选、次文案和反馈。点击监听还可以先改变可见状态、排定提交或拒绝关闭，漏掉这段顺序会让用户直接跳页、看不到反馈或失去拒绝路径。填满交叉轴的分隔线需要独立确定的行高，未限定时有机会把父可用高度带进本应贴内容的卡片。

## 做法

1. 从 Helper 的当前触发分支追到实际 XxxBinding.inflate、inflate(R.layout…) 或 setContentView，读全布局、监听和待替换 Builder，把各变体的确认子树、反馈与守卫补进共享实现后再切换接线。常规 PascalCase Binding 对应 snake_case.xml，定制名称按生成绑定及实际配置定位，把主弹窗与确认弹窗的布局和处理器记入 android_source_anchors。源内容定高的按钮行若有填满该行的分隔节点，明确按钮决定行高与分隔线再填充两个约束。
2. 沿点外、关闭图标、主确认和拒绝的监听记录视觉状态、守卫顺序、通知、回调、持久化、dismiss、离页及二次确认。分类、日期或金额缺项沿用源返回与提示，定长格子口令保留位数、格区尺寸及错误反馈，源输满即比对或点独立按钮提交时分别接对应触发。
3. 按有效布局还原标题、正文、图标、输入 hint、字号、颜色、背景及各按钮文案。源确认热区由外层持有且内部是展示子项时，使用无 label 的 Button 版本包单个 Column 或 Row，保留实际图标或勾选、各行文案和状态，在整盒上接一次 onClick。
4. 分别落实外盒的 layout_margin*、padding*、背景、圆角和子项布局，定尺盒保留外距，有界满轴项扣除外距，随配置变化的值用对应配置的资源。源用自定圆角矩形时写 `Button({ type: ButtonType.Normal })` 并设置实际圆角，子项有独立动作时按对应热区接线。竖分隔线填满源按钮行时，先用同配置下的源行高，或按钮外高与实际内距算出的行高给 Row 定高，再用 alignSelf(ItemAlign.Stretch) 或绑定行内剩余高度实现分隔线，并保留自身上下边距。卡片高度随该行和其他内容累加；源行高随文本和配置变化时按该条件重算。
5. 源先切选中态再 postDelayed 时，同一点击先写可观察的选中状态并按源控件的过渡时长与样式播放勾选，再用 setTimeout 按源点击延迟执行成功回调及后续关闭，延迟从点击计且动画时长独立。Stage API 10 起可用所在 UIContext.animateTo 更新支持动画的属性，组件直接 getUIContext 自 API 11 起可用，选中与未选中都用源配置。
6. 等待期间把同一提交锁为一次，消费回调后清除待处理句柄。源契约规定弹窗取消或销毁即终止未提交动作时，在对应关闭回调或 aboutToDisappear 用 clearTimeout 取消，直接回调的分支保持即时，只有源以动效完成为提交条件时才绑定完成事件。
7. 公共组件缺少一支的布局或反馈且页面可写时，用 @Builder 建专用内容并按实际层级接入宿主。具备等效结构、守卫与反馈的共享变体接好后再替换局部调用，缺承载时登记缺的布局、反馈或动作，并保留待接标记。
8. 源确认失败弹 Toast 时按原顺序显示并保留弹窗打开，Stage API 10 起可从已挂载 UIContext 用 getPromptAction().showToast({ message })。固定键盘与可变长 Column 同列时，给页内反馈在键盘上沿或操作栏下方留固定可见行，剩余内容按需滚动，可与源 Toast 同时呈现。

## 可选检查

- 对照每个监听核按钮、点外及卡体的关闭边界，覆盖合法输入、错误定长口令、最大内容量下的首条失败提示。固定延时路径用替身时钟核延时前只反馈、到时仅提交一次、取消后无回调，直接确认分支即时提交。
- 从实际调用页分别打开受影响的共享变体，核确认热区的子树、文案与初始勾选样式，点击后看反馈出现在源规定的提交时点之前。
- 量卡片、按钮 Row 和分隔线三者高度，分隔线加上下边距等于行的可用高度，卡片贴内容。

来源支持：8 张卡 · 6 次迁移 · 6 个应用

## 来源（按需复核）

- [case-051eb9784dd65a84a1f8](../../../store/cases/case-051eb9784dd65a84a1f8/66066e6b802a73832bfac54dfc36bce55797ea8180f023da9bdd512974b8eb13.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`66066e6b802a73832bfac54dfc36bce55797ea8180f023da9bdd512974b8eb13`
- [case-89e7732b8a374944c6b2](../../../store/cases/case-89e7732b8a374944c6b2/810639d11dab94e726e28bbf772da715ae79949171acbf4ea64889179116cb69.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`810639d11dab94e726e28bbf772da715ae79949171acbf4ea64889179116cb69`
- [case-91f8e7d157380a2457fa](../../../store/cases/case-91f8e7d157380a2457fa/8a4c1a540d46c44dc344bf09c6d3da044f8195e0bfe2f99609096816d6dd39f8.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`8a4c1a540d46c44dc344bf09c6d3da044f8195e0bfe2f99609096816d6dd39f8`
- [case-a3404675917f8a352eb9](../../../store/cases/case-a3404675917f8a352eb9/251cba380648c037ead6cf198430233a569adb360f6b3ef5ae66404b79cb74ab.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`251cba380648c037ead6cf198430233a569adb360f6b3ef5ae66404b79cb74ab`
- [case-ae1e7b09c5cfe5214cd2](../../../store/cases/case-ae1e7b09c5cfe5214cd2/330b086d78a6625e9a9a7fa9cdcd53c10d3ecfef919ec81b12a73fcae4c061c4.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`330b086d78a6625e9a9a7fa9cdcd53c10d3ecfef919ec81b12a73fcae4c061c4`
- [case-bf55dc1aedfb0f2a965e](../../../store/cases/case-bf55dc1aedfb0f2a965e/bcb7663fe953c49cc6b18f293ae448fe649838e3a6f0e8e0e2d31020c4836d2d.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`bcb7663fe953c49cc6b18f293ae448fe649838e3a6f0e8e0e2d31020c4836d2d`
- [case-c89aab9f64f62b2e0de6](../../../store/cases/case-c89aab9f64f62b2e0de6/ba5f1db5d4a8b252d0b41db77771456ec1183cb2f946f734b5954851d7d8ab4f.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`ba5f1db5d4a8b252d0b41db77771456ec1183cb2f946f734b5954851d7d8ab4f`
- [case-d5caf639de4ba1e70e28](../../../store/cases/case-d5caf639de4ba1e70e28/aad7cc6e4136641bd8650afd37bf490a21d6d2f71fcbafdb80a0f351bf46b3b7.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`aad7cc6e4136641bd8650afd37bf490a21d6d2f71fcbafdb80a0f351bf46b3b7`
