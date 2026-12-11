# 偏好行由框架或 Compose 库装配时，按有效模板还原装饰、控件与锚定选择

ID：`lesson-61aeef9b0a3b01c5d7e0` · 版本：4

[本主题](index.md)

## 何时使用

源用 PreferenceActivity 或 PreferenceFragment 加偏好 XML，规格或 ArkUI 把方形勾选写成 Switch、给仅有 icon 或跳转的行加箭头，或把分类头、分隔线和列表留白套成通用设置页。AndroidX PreferenceFragmentCompat 的尾槽、分组或图标被样板覆盖时同样适用。 源 android.preference.PreferenceFragment 从 XML 装配、行未自绘，目标估计行距、改用目标系统色、缩短分隔线，或把默认 SwitchPreference 直接写成独立可点的 Toggle 时也适用。 me.zhanghai.compose.preference 的普通 Preference 被加分隔线或尾箭头，或 ListPreference(DROPDOWN_MENU) 被写成行内展开时也适用。

## 适用情境

用于设置、帮助或关于等实际装载偏好 XML 的列表规格与行组件，区分 Android 框架 Holo 的内置布局和 AndroidX 的 preferenceTheme。 框架 Material 的普通行与开关行按生效的 preference_material 和 widgetLayout 处理。 Compose 行由 ProvidePreferenceTheme 和实际组件槽决定，列表选择按源 type 决定承载。

## 例外与边界

- 以实际装载的 layout、widgetLayout、节点 style、子类和运行时绑定为准。明确画出箭头或开关的定制分支保留对应控件和点击。
- 局部主题、实例字号、分组色或图标 tint 有覆写时用有效资源。源与目标的槽、控件和线条已经等效时沿用。
- 源使用独立可拖动的 Switch、定制 widgetLayout 或覆盖行点击时，各自保留有效命中和焦点。目标开关已具相同可见两态与点击归属时沿用。

## 原因

行类决定 layout 和 widgetLayout，宿主样式另管列表内距和分隔线。把点击当尾槽或把整个列表套成通用设置页会改变图形、行尺寸和分类边界。 框架默认尺寸和色值也由资源定义，直接映射 Toggle 还可能在整行之外另开一条切换路径。

## 做法

1. 先从源偏好类和有效主题分出框架 `android.preference` 与 AndroidX：框架 `Theme.Holo*` 的行、列表及状态图从 Android SDK `platforms/android-<api>/data/res` 的实际布局、style 和 drawable 展开，AndroidX 走库的 `preferenceTheme` 与布局。规格或实现已有 Switch、凭跳转加尾箭头或统一通栏分隔线时，按这两个分支复原。 框架 Material 走第 8 步。遇到规格里的估计尺寸或 ArkUI sys.color 文本和分隔线键时，从该行实际安装的 Android 资源取值，基线与覆盖逐项写入规格并绑定目标同值资源。 源为 Compose 的 ProvidePreferenceTheme 时走第 5 步的库分支，规格按锁定制品的实际组件和主题写。未获得制品时记录未确定的缺省，调用点只证明其已传入的槽和修饰。
2. 框架 Holo 的普通行取 `preference_holo` 的最小高和文字列，列表取实际 `preferenceFragmentStyle`（配置见参考）。`CheckBoxPreference` 在原行的单一点击热区更新勾选，尾槽用匹配明暗的 `btn_check_holo_*` 方框及选中、普通、按下、焦点、禁用图；既没有有效 widget 也没有绑定尾标的图标行只画源图、标题及实际摘要，`centerInside` 保留小源图的固有尺寸。若派工另加 Switch 或箭头，用源类与最终布局收回这项冲突，只有已批准的差异决策才增设。
3. 框架 Holo 分类标题取 `listSeparatorTextViewStyle` 的 14sp 粗体大写与底线。按实际 ListView 分隔线布局，在普通正向、没有 overscrollFooter 与覆盖底图的单列表里，只在相邻两个可选项之间及可选末项后画缩进线，分类等禁用项两侧留原有空隙；可点行保留真实 selector，未点或禁用时按源状态绘制。
4. 源 SeekBarPreference 子类另供 RelativeLayout、数值和滑条同锚在标题下方时，在同一层以原锚点叠放两者，接回源进度与数值更新；继承平台 `preference_widget_seekbar` 时，按摘要下的实际控件槽排滑条。
5. 从实际节点类和 preferenceTheme 找有效 layout、widgetLayout 和 onBindViewHolder。普通行的有效 widgetLayout 为零、布局和绑定又没画尾标时，在规格及渲染中省略尾槽与箭头，点击和原导航入口仍保留。 me.zhanghai.compose.preference 1.0.0 或 1.1.1 的普通 Preference 未提供 widgetContainer，且外层无 Divider 时，在原 Column 对应位置只渲染实际标题、图标和摘要，无分隔线和尾箭头。未覆写 preferenceTheme 时，取其 16dp 内距、实际有图标时 56dp 最小图槽以及当前浅深色板和字阶，应用覆盖时使用有效值。ListPreference 的 DROPDOWN_MENU 用同一偏好行的实际锚点及水平内距挂弹出菜单，选中调用原回调并关层，ALERT_DIALOG 走模态选择。
6. 有效 Material 偏好行从当前主题取 android:textAppearanceListItem，当前 Material3 主题的有效样式解析到未覆写的 TitleMedium 时，以 16fp 绑定同值资源。分组标题用有效 preferenceCategoryTitleTextColor 或该版本的 layout 标题色，API 21 起默认 Material overlay 的分组标题跟随当前 colorAccent；旧配置基线 fallback 浅深同为 #FF008577。应用另设时用对应浅深主题资源。
7. 行图标绑定真实 drawable 和它的有效 tint。源素材已有主题色或实例 tint 时分别用基础、深色的有效资源；源未要求统一 tint 时保留源图及其颜色。
8. 框架 Material 普通行命中 preference_material 时，用参考中的行盒和主题文字资源。列表命中默认 list_divider_material 且分隔线范围到列表内边时用 1vp 通栏，普通正向 ListView 的连续可选行保留行间和实际可选末项后线。SwitchPreference 命中不可点、不可获焦的 preference_widget_switch 时，整行只执行一次变更，尾槽为无命中的纯展示开关。按源两态的细轨、外凸有投影的圆形拇指及行程绘制，使用浅深状态资源，已附着并完成布局的框架 Switch 用 250ms 位移，首帧直接显示持久状态。

## 可选检查

- 检查本次移植的普通导航行、分组和带实际 widget 的行，核尾槽与主题资源来源。
- 量本次普通行的逻辑内距、标题和摘要落点及线条物理像素。设置开关核两态、初始持久值、单击整行与尾槽不会重复切换。

来源支持：5 张卡 · 4 次迁移 · 4 个应用

## 来源（按需复核）

- [case-01ea7d8b923cd659dbba](../../../store/cases/case-01ea7d8b923cd659dbba/47a9f8cf52b0f7110a910cabd68145e781df2e4650e126db023c482fd2521561.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`47a9f8cf52b0f7110a910cabd68145e781df2e4650e126db023c482fd2521561`
- [case-69c1c089176794fbe5db](../../../store/cases/case-69c1c089176794fbe5db/b6131de55c36c64007547c63dde577de0ce2d2dc6c6b56d93289e389777e5a27.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`b6131de55c36c64007547c63dde577de0ce2d2dc6c6b56d93289e389777e5a27`
- [case-85baa9234cc4f4798784](../../../store/cases/case-85baa9234cc4f4798784/1243dc28f5a4e89619d55835bc7a7b43cb63a97563ee91bef4b9ea9ed506757a.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`1243dc28f5a4e89619d55835bc7a7b43cb63a97563ee91bef4b9ea9ed506757a`
- [case-a8bb009f2c5e1b854f32](../../../store/cases/case-a8bb009f2c5e1b854f32/2ad5b75a8506d9f60b20e5c1cf933e2abfb9372026badeeaf0e7ac0f6e07659a.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`2ad5b75a8506d9f60b20e5c1cf933e2abfb9372026badeeaf0e7ac0f6e07659a`
- [case-fe1caa813d814978decf](../../../store/cases/case-fe1caa813d814978decf/bb305d041d425a8b483114db46cb3c1ee12f6182a6539259a9fd9aeb76c8c0cf.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4, recommendation:7
  卡片版本：`bb305d041d425a8b483114db46cb3c1ee12f6182a6539259a9fd9aeb76c8c0cf`
