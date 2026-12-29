# 自绘框架或 Material 对话框时内部排法与行为按库：单选打开即滚到已选项，单选、复选在行首、字号取库行模板，图标与标题同行

ID：`lesson-a7846fda8312a801cca6` · 版本：4

[本主题](index.md)

## 何时使用

界面实现与规格提取阶段，用自定义弹窗复刻源端 ListPreference、setSingleChoiceItems、setMultiChoiceItems 列表框或带 setIcon 的确认框，决定打开时的滚动位置、行字号与控件、图标、文字相对位置时

## 适用情境

源端对话框由框架、AppCompat 或 Material 库生成（AlertDialog、MaterialAlertDialogBuilder），单选圆点或复选框在哪一侧、图标与标题怎么排、打开时列表停在哪由库布局和对话框主题决定，应用源码里没写；目标用 CustomDialog 或 openCustomDialog 自绘。

## 例外与边界

- 源端传了自定义 adapter 或行布局、用 setCustomTitle，或对话框主题改了列表项布局与标题样式时，按这些布局写

## 原因

对话框内部排法不出现在应用源码里，按印象写会把指示器放到行尾、把图标居中放到标题上方。

## 做法

1. 列表框的单选圆点和复选框放在行首（文字起始侧），文字在其后（AppCompat 的 select_dialog_singlechoice_material 与 Material 的 mtrl_alert_select_dialog_singlechoice 都是 drawableStart）。 行样式也取库行模板、不按正文习惯定字号：框架与 AppCompat 的 select_dialog_singlechoice_material.xml / select_dialog_multichoice_material.xml 为 textAppearanceMedium（18sp）、最小高 48dp、指示器与文字间距 20dp；MaterialAlertDialogBuilder 走 Material 库的 mtrl_alert_select_dialog_*，字号另按它核；应用代码按比例缩小的副行乘这个基准字号。
2. setIcon 加 setTitle 时图标默认与标题同一行、位于起始侧；只有对话框主题是 *.MaterialAlertDialog.Centered 一类、或标题面板样式改为纵向时，才写成图标居中在标题上方。图标尺寸与间距取该主题指向的库布局和样式。
3. 单选框打开时已选项滚入可视区（库调用 ListView.setSelection），没另加 setView 面板时，有标题且列表还能往上滚时上缘、有按钮条且还能往下滚时下缘各画一条 1dp 滚动指示线；目标自绘单选框时有已选项就按它的下标定位（源端复选框打开时停在列表开头，不定位）：List 传 initialIndex；Scroll 没有按下标定位的接口（scrollToIndex 不支持 Scroll），用 initialOffset({ yOffset: 行高×已选下标 })（API 12 起，只在首次布局时生效）。列表放在共享对话框外壳的 Scroll 里时，外壳向内容方开放它的 Scroller（或提供定位入口），否则内容方无法在打开时定位。
4. 规格的对话框外观契约除卡片圆角、底色、宽度、遮罩外，把控件所在侧、图标与标题排法、打开时定位写成确定值并注明库布局出处。

来源支持：4 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-1c54d4fa087790e5b984](../../../../store/cases/case-1c54d4fa087790e5b984/579dc3393e74b92a788406213d4c0f0ee3e98b7c66c141a84954036f55edbbd2.json) · 结论：diagnosis, recommendation:2, recommendation:5
  卡片版本：`579dc3393e74b92a788406213d4c0f0ee3e98b7c66c141a84954036f55edbbd2`
- [case-f25342af282fa35b68e7](../../../../store/cases/case-f25342af282fa35b68e7/0713187b6de092184f8ef2b4a7652626e8f2311e494433d79194efa88c629c39.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`0713187b6de092184f8ef2b4a7652626e8f2311e494433d79194efa88c629c39`
- [case-f53b8453533cace772fb](../../../../store/cases/case-f53b8453533cace772fb/718f7077487610ac99a7d27da14c350956bc280d13084f53d32ca099db947af7.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`718f7077487610ac99a7d27da14c350956bc280d13084f53d32ca099db947af7`
- [case-f7b19ed424503733c55a](../../../../store/cases/case-f7b19ed424503733c55a/d53d3edbd856345be7eb1a6659640c2c5ced9de811a8dea107c26f31f6247fa9.json) · 结论：diagnosis, recommendation:1
  卡片版本：`d53d3edbd856345be7eb1a6659640c2c5ced9de811a8dea107c26f31f6247fa9`
