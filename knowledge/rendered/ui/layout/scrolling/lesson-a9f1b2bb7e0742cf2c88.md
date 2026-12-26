# 源列表开了 fastScrollEnabled 时，用绑定列表 Scroller 的 ScrollBar 组件做可拖动快速滚动条

## 何时使用

规格提取与界面实现阶段，为启用快速滚动（fastScrollEnabled 加自定义 thumb/track）的列表决定目标控件时

## 适用情境

源 RecyclerView 设 app:fastScrollEnabled=true 与 thumb、track drawable，常同时写 scrollbarSize=0dp 隐藏系统滚动条；目标是 ArkUI List/Scroll，规格准备写“无等价接口”、只关掉系统滚动条或自绘细条。

## 原因

快速滚动条是独立于系统滚动条的可拖动控件，scrollbarSize=0dp 只隐藏后者；只写 BarState.Off 就丢了快速定位能力，自拟细条则样子与原版不同。

## 做法

1. 列表关掉系统滚动条（.scrollBar(BarState.Off)）的同时，在与列表叠放的层里接上 ScrollBar({ scroller }) 组件（与 List 传同一个 Scroller），子组件画滑块、轨道另画在其下，颜色取源 thumb、track drawable。
2. 规格把快速滚动条单列为控件要求：哪些页面有、何时出现、滑块与轨道颜色、可拖动；不以“登记差异”代替做法。
3. 多个页面共用同一套 thumb、track 时做成一个公共组件；粗细和长度照 AndroidX FastScroller 的算法取，不直接抄 drawable 里写的尺寸：应用没有覆盖 fastscroll_default_thickness 时，滑块和轨道的边界宽各是 8dp 与该 drawable 固有宽度中的较大者（drawable 写的宽小于 8dp 时边界仍是 8dp）；滑块长度是可见高度² ÷ 内容总高、不超过可见高度，drawable 里写的高度不参与，库里也没有最小长度，要给目标定最小长度时量原版截图，不自拟。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 平台资源 android-36；recyclerview 1.2.1、1.4.0。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 原因〕AndroidX RecyclerView 在 fastScrollEnabled=true 时另建一个 FastScroller 画在列表内容之上（竖直条贴右边缘，RTL 布局贴左边缘），它的粗细不取 android:scrollbarSize；竖直、水平两个方向的 thumb、track 共四个 drawable 缺任何一个都会抛 IllegalArgumentException
- 〔做法第 3 步〕FastScroller 的竖直滑块宽和轨道宽各取 max(fastscroll_default_thickness, 该 drawable 的固有宽度)；fastscroll_default_thickness 在库里是 8dp、fastscroll_margin 是 0dp（应用资源没有同名覆盖时）
- 〔做法第 3 步〕FastScroller 的滑块长度是 min(可见高度, 可见高度² ÷ 内容总高)，库里没有滑块最小长度，内容很长时滑块很短；fastscroll_minimum_range（50dp，应用没有覆盖时）是 RecyclerView 自身高度低于它就不显示快速滚动条的门槛，内容总高不超过可见高度时也不显示
- 〔做法第 2 步〕FastScroller 在列表滚动时出现（500ms 淡入；布局后可见条目范围变了，库也发同样的滚动回调，需要滚动条时同样出现），停止滚动 1500ms 后、拖动松手 1200ms 后开始淡出（500ms）；只有它可见时按在滑块范围内才进入拖动，按轨道空白处不会开始拖动
- 〔做法第 1 步〕ScrollBar({ scroller: Scroller, direction?: ScrollBarDirection, state?: BarState })（API 8 起，内置组件不用导入）：scroller 传与 List({ scroller }) 同一个 Scroller 实例即联动，两者方向相同才联动；direction 默认 ScrollBarDirection.Vertical，state 默认 BarState.Auto；一个可滚动组件可绑多个 ScrollBar，一个 ScrollBar 只能绑一个
- 〔做法第 1 步〕ScrollBar 提供滚动位置的指示和控制，可以拖动它滚动所绑定的组件；它可含单个子组件，有子组件时该子组件就是自定义滑块、随滚动位置移动（官方示例给子组件写固定 width、height，给 ScrollBar 写 width 和 backgroundColor 作轨道）；API 12 起没有子组件时显示默认样式，API 20 起可用 scrollBarColor(ColorMetrics) 设默认样式的颜色（有子组件时该属性不生效）
- 〔做法第 1 步〕ScrollBar 主轴方向不设大小时取父组件布局约束的最大值；父组件里有可滚动组件时，这个最大值可能为无穷大，文档建议给 ScrollBar 设主轴尺寸
- 〔做法第 2 步〕BarState：Off 不显示、Auto 按需显示（触摸时显示，2s 后消失）、On 常驻显示
- 〔原因 / 做法第 1 步〕List、Grid、Scroll 的内置滚动条默认 BarState.Auto（List 在 API 9 及以下默认 Off），WaterFlow 默认 Off；内置滚动条本身可以拖动：Auto 下触摸滚动条区域时显示，可上下拖拽快速浏览，拖拽时变粗，不操作 2 秒后消失
- 〔做法第 1 步〕内置滚动条可设 scrollBarColor（API 11 起；Resource 类型 API 22 起）和 scrollBarWidth（API 11 起，默认 4vp，正常与按压状态同宽，超过组件主轴可视尺寸时回到 4vp）；本机 API 23 声明的滚动组件通用属性里没有滚动条轨道颜色的接口
