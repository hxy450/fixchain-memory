# 源按压反馈来自 selector、RippleDrawable 或 Compose indication 时，按原图层绘制并写回 ArkUI 静止态

ID：`lesson-1ea7e8a4bc9436966e6b` · 版本：4

[本主题](index.md)

## 何时使用

源 Modifier.clickable、toggleable 或 Material3 点击卡片使用 indication，或框架 ListView/PreferenceActivity 继承可点行 listSelector；目标 Row、Column、Stack 只有 onClick，或因为找不到 stateEffect 省掉按压。外层描述卡仅在可展开时允许切换也命中。 源 GridView / ExpandableListView 或 ListView 用主题 listSelector，目标 stateStyles 把整格 opacity 调低、盖一层前景或跳过生效 values-vNN 样式时也命中。 源列表、图标动作或对话框按钮的选择器、背景解析为 ripple，目标把 colorControlHighlight 当纯色整面铺开，或 stateStyles 只有 pressed、松手留下背景时也命中。

## 适用情境

用于自绘交互外壳与复合行替代。按源实际热区、启用状态、主题和形状实现反馈。

## 例外与边界

- 源 indication 为 null、可点行当前禁用或 selector 明确为 null 时，保留该分支的实际反馈。组件自身已提供等效反馈时沿用。
- 源有自定义 mask、内容层、热点边界、显式半径或非稳定态要求时，按有效形状和时序。只按住稳态近似时，以参照设备同主题的实际渐变采样为准。

## 原因

点击回调和按下时绘制是两条路径。只接点击会使用户看不到按住、移出和取消的反馈，也可能把错误的反馈加到禁用行。 selector 在内容下绘制时，变更整格 opacity 会把文字和图标一起变淡；判断错主题代际也会换错高亮。 ripple 的资源着色还要经过热点、半径、遮罩和实际绘制，整面平铺会盖住本该透明的区域；stateStyles 单写 pressed 的变更可能在松手后留在通用容器上。

## 做法

1. 看到源有按压反馈而目标裸 onClick、整节点 opacity、把 ripple 着色平铺，或只写 stateStyles.pressed 时，让反馈和点击共用源热区。API 8 起可用 stateStyles 切通用属性，内联块和 @Styles 引用都在 normal 恢复 pressed 改过的静止属性，无底色写 Color.Transparent；Builder 内用带样式的自定义组件。
2. 源 Compose indication 或原本在内容上绘制的状态层，按实际热区、形状、底色和源透明度叠层，离开或松开时恢复。需要可见扩散就按触点和时序绘制实际涟漪；启用 Material3 tonalElevation 时用当前亮暗 surface 与 surfaceTint 得到底色供 normal 和 pressed 共用，显式其它容器色取原色。 禁用支沿源 enabled 和实际反馈处理。
3. 框架 GridView／ListView 沿有效 Activity 或局部主题和 values-vNN，解析 gridViewStyle/listViewStyle 的 listSelector、drawSelectorOnTop 与条目自身背景。false 时把层放在含源选择器内距的实际项内容下，由原本不透明的条目背景遮盖；true 时按源在内容上。纯色按压项可用 GridItem/ListItem 的 backgroundColor，图案或 ripple 保留其图形，文字与图标保持不透明。
4. 仅在描述卡实际可展开或收起时给外层绑定切换与状态层，不可切换时仍保留原有独立行内链接点击。
5. 有效 Holo 源默认选择器且常态未获焦、无覆写时，暗色短按底 #40CCCCCC、浅色内容区 #33999999，包括以浅色内容区为基的 DarkActionBar，用跟主题走的浅深资源；长按或禁用态沿各自状态图。若有效 drawable 或数值未能解析，把缺失的主题链或状态素材列为规格缺口。
6. Material 列表选中背景、有界对话框按钮和标题栏分别从实际 listChoiceBackgroundIndicator、按钮 background 或 actionBarItemBackground 到 XML。纯色 selector 随状态取有效主题色；ripple 的 colorControlHighlight 或 drawable 自己的 color 只作着色输入。有 mask 或内容层时按其有效形状裁切，无层的按实际父层可见范围外扩。源未设半径时稳态取热点矩形半对角线，显式 android:radius 时取该值；默认 Material 标题栏 drawable 的 20dp 圆按实际热点中心画在图标下。
7. 有界稳态可在真实反馈层用 radialGradient 画同中心、半径和主题停点，异形 mask 保留裁切；超出自身的无界层在可容纳它的宿主单独绘制。颜色和不透明度按参照设备、主题与按住取样转为亮暗资源，切换主题用其对应数据；要求源按触点扩散时用 onTouch 维护热点与按压态，移出、Up 或 Cancel 清除，Button 的 stateEffect 只用于 Button；通用容器靠自身状态样式或触摸变更。

## 可选检查

- 按住再滑出、正常释放、尝试不可切换状态，分别核状态层和原动作。
- 截取未按、按住及松开的同一格，核对内容像素、内距底色和点击热区，再走一次长按或禁用分支。
- 按住再松开实际的列表项、文字按钮和图标按钮，比较中心、边缘和圆外，并核静止层及时恢复。

来源支持：6 张卡 · 4 次迁移 · 4 个应用

## 来源（按需复核）

- [case-5a84af0e2f5c593b9f0c](../../../store/cases/case-5a84af0e2f5c593b9f0c/f6280a7d291a210e421e337c3b743766eb669f330a17e01f30c13dc5b5d87f0c.json) · 结论：diagnosis, recommendation:1, recommendation:4
  卡片版本：`f6280a7d291a210e421e337c3b743766eb669f330a17e01f30c13dc5b5d87f0c`
- [case-7ced02d9c41ab6f4919a](../../../store/cases/case-7ced02d9c41ab6f4919a/9fd2c38d185384a27ad8b217bf729215c10890cf8902cf113c94de01745a600d.json) · 结论：diagnosis, recommendation:5
  卡片版本：`9fd2c38d185384a27ad8b217bf729215c10890cf8902cf113c94de01745a600d`
- [case-94a16d75664ea9775e5e](../../../store/cases/case-94a16d75664ea9775e5e/f8f200e31f5d70cfeb7239a9ee00accae8260a00feb410a525e04da61f2180a9.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4
  卡片版本：`f8f200e31f5d70cfeb7239a9ee00accae8260a00feb410a525e04da61f2180a9`
- [case-a8bb009f2c5e1b854f32](../../../store/cases/case-a8bb009f2c5e1b854f32/2ad5b75a8506d9f60b20e5c1cf933e2abfb9372026badeeaf0e7ac0f6e07659a.json) · 结论：diagnosis, recommendation:4, recommendation:6
  卡片版本：`2ad5b75a8506d9f60b20e5c1cf933e2abfb9372026badeeaf0e7ac0f6e07659a`
- [case-b76baecf687e5ab5817a](../../../store/cases/case-b76baecf687e5ab5817a/9c83c994742f48def53ffcf3f91c75d939151c4bbdca2fd56ce57637bc165f4b.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:5
  卡片版本：`9c83c994742f48def53ffcf3f91c75d939151c4bbdca2fd56ce57637bc165f4b`
- [case-ecf6bf1e97fdf99c99a3](../../../store/cases/case-ecf6bf1e97fdf99c99a3/d5716cab92a9e3fd4fff5cac88d305c04d6f6ccbf742ced773b9dce8cf253802.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4, recommendation:5, recommendation:6
  卡片版本：`d5716cab92a9e3fd4fff5cac88d305c04d6f6ccbf742ced773b9dce8cf253802`
