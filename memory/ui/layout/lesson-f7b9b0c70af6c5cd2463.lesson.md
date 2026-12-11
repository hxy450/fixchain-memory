# 源滚动容器有越界或滚动条定制时，按实际溢出、指示来源和能见期映射

ID：`lesson-f7b9b0c70af6c5cd2463` · 版本：5

[本主题](index.md)

## 何时使用

Android ScrollView 或 HorizontalScrollView 的 overScrollMode 在 XML 和代码未设，或写成 ifContentScrolls、always、never。ArkUI Scroll 没有 edgeEffect 或所有实例都只写 EdgeEffect.Spring。 源 GridView/ListView 在实测高度下可滚，用主题或显式 scrollbars，目标 Grid/List 仍用默认指示、进页不亮或边界无效果时也适用。 源 ScrollView、HorizontalScrollView 或列表网格在可见时唤醒滚动条，目标缺宽色、进页几乎不亮，或 Scroll 的 On→Auto 令静置条又亮一轮时也适用。 Compose verticalScroll／horizontalScroll 或 LazyColumn／LazyRow 使用默认平台边缘效果，目标 Scroll 或 List 漏写 edgeEffect，以及源覆盖工厂但目标总启用 Spring 时也适用。 Compose LazyColumn 或 verticalScroll 没有自绘指标却被加系统条，或源自定义滚动条被省掉、替换 Auto 时也适用。

## 适用情境

用于页面与同样承载 Scroll 的对话框。先判当前实际滚动轴能否溢出与源边界策略。 条目按压选择器按条目热区处理，本条控制滚动宿主。

## 例外与边界

- 源有非弹簧的明确边缘特效或不同业务拦截时，保留效果性质和原门控。目标已有同样的长短内容表现时沿用。
- 同一 Grid/List 若 On 转 Auto 已满足源的能见期和交互，沿用原路径；实测出现切换重亮才按第 4、5 步选择交互或自绘分支。源常显、无滚动条或非触摸路径各走自身契约。

## 原因

Android 缺省跟着能否滚动，ArkUI Scroll 缺省无效果。单独启用 Spring 又默认允许短内容越界，用户会同时看到长内容没回弹或短内容被拉动。 滚动条由容器可见与滚动唤醒，主题决定实际 thumb；目标只留 Auto 会漏首次显示，照抄目标默认宽色也会改变观察结果。 所测 Scroll 在空闲切 Auto 时可再次唤醒指示。把 Auto 同时当成收起和待滚动，会延长首次可见时间。

## 做法

1. 看到源 View 的 overScrollMode 或 Compose verticalScroll／horizontalScroll、LazyColumn／LazyRow 时，先分滚动轴、实际溢出、边缘策略和是否唤醒指示。Compose 按生效的 overscrollEffect、LocalOverscrollFactory 或旧版 LocalOverscrollConfiguration 分支；默认 Android 工厂且内容可滚才有拉伸回弹时，在 ArkUI 的 Scroll 或 List 写 .edgeEffect(EdgeEffect.Spring, { alwaysEnabled: false })。 源会短暂初亮而目标略过指示、外观不符或静置切 Auto 又亮时，按第 3–5 步接外观和显隐。 源 Foundation scroll / lazy 没有单独的滚动条绘制时走第 3 步的 Off，有独立修饰时走第 5 步的自绘分支。
2. View 回弹按 IF_CONTENT_SCROLLS 或相同默认条件传 alwaysEnabled:false，ALWAYS 传 true，NEVER 或 Compose 明确关闭越界时用 EdgeEffect.None，源发光或定制效果按实际效果与门控实现。options.alwaysEnabled 自 API 11 起可用，低版按可用重载和实际溢出切换，Grid 自 API 10 支持 edgeEffect；Scroll 与 List、Grid、WaterFlow 的短内容默认不同，能传选项时显式传源条件。
3. 有可滚动的原指示时，沿生效 scrollbars 和当前轴的 scrollbarThumbHorizontal 或 scrollbarThumbVertical 解析 drawable、tint、scrollbarSize、有效宽度和透明边。将实际可见宽度和合成色写入 scrollBarWidth、scrollBarColor，用浅深资源或当前主题实值承载。命中手机框架 Holo 或 Material 的未覆写默认链时，按参考取计时、Material 指示宽色，并用当前浅深资源承载；Holo 宽度看原九宫格实际可见部分，其余主题、手表另项或显式覆写按生效 drawable 和取样，有缺值登记规格。源无指示或明确不绘制不溢出指示时用 Off，常显时用 On。
4. 源按初次可见唤醒时，在相应 show 入口以 BarState.On 展示，先按同机已知的停留与淡出画面，无精确取样时用源有效 delay × 4 确定淡出起点。Scroll 在静置切 Auto 会再亮的场景，到时切 Off 并保持 Off，Scroll.onTouch 收到下一次真实 TouchType.Down 且为 Off 时才切 Auto。若触摸已在初亮期间进入滚动，从这次触摸进入 Auto 并清掉静置定时。
5. 宿主隐藏或重新显示前清上次定时。Grid/List 在 onPageShow 进页时先 On，切 Auto 与源能见期等效时仍沿用；实测切 Auto 又唤醒且交互为触摸时可用第 4 步入口。源还依赖键盘、程序滚动或要求精确淡出，而内置切换无法同时交付时，用实际滚动与可见状态驱动自绘条。 源独立滚动条按条目数、可视范围和首项来定位 thumb 时，保留其逻辑方向、宽度、实时主题色、比例和 alpha 曲线，由 List 的 onScrollIndex、onScrollStart、onScrollStop 接实际滚动生涯，同时关闭重复系统条。源按连续像素比例算时用真实偏移与内容尺寸。

## 可选检查

- 分别在页面和弹层试短内容、刚能放下以及超出视口的长内容。只在对应条件下观察到边缘效果。
- 先确保用源行高能滚，再录进页、停留、滚动、两端拉动及回前台；分别比 thumb 的能见期、宽色和越界效果。

来源支持：5 张卡 · 5 次迁移 · 5 个应用

## 来源（按需复核）

- [case-4f6e04418ec9319dbb6d](../../../store/cases/case-4f6e04418ec9319dbb6d/bb01e6deb195d9ff1dd5b3584c47776c4b9297bd9bae41385d007261dc0497e9.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`bb01e6deb195d9ff1dd5b3584c47776c4b9297bd9bae41385d007261dc0497e9`
- [case-6d1435e3e9257286cfbf](../../../store/cases/case-6d1435e3e9257286cfbf/8c08b8945b1b30675cb22e23c59f23cee921bbbbb57ec78442df66ea581c8341.json) · 结论：diagnosis, recommendation:4
  卡片版本：`8c08b8945b1b30675cb22e23c59f23cee921bbbbb57ec78442df66ea581c8341`
- [case-cdc263993782c99990b7](../../../store/cases/case-cdc263993782c99990b7/65fe34b35c12ba1fb3fa8932c505408e3d127754cf0883d637a7da9585330199.json) · 结论：diagnosis, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`65fe34b35c12ba1fb3fa8932c505408e3d127754cf0883d637a7da9585330199`
- [case-ecf6bf1e97fdf99c99a3](../../../store/cases/case-ecf6bf1e97fdf99c99a3/d5716cab92a9e3fd4fff5cac88d305c04d6f6ccbf742ced773b9dce8cf253802.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`d5716cab92a9e3fd4fff5cac88d305c04d6f6ccbf742ced773b9dce8cf253802`
- [case-f0512caa793e1ad8016c](../../../store/cases/case-f0512caa793e1ad8016c/79d02279686f94bcea5a9985313b86d9688fe54b12a0ac5d08a82d3464ddb832.json) · 结论：diagnosis, recommendation:2, recommendation:4, recommendation:5
  卡片版本：`79d02279686f94bcea5a9985313b86d9688fe54b12a0ac5d08a82d3464ddb832`
