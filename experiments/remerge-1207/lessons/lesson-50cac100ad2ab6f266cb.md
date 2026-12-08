<!-- lesson-50cac100ad2ab6f266cb · 由 lesson-4a4f8d845a204ffa244b 那组卡重新归并 · 新建 -->

# 加载或成功引导须盖满宿主页时，用无避让内边距的根 Stack 按状态挂遮罩

## 何时使用

迁移或改造需要覆盖整页的加载状态、操作成功引导，尤其页面正文自己承担系统栏避让时。

## 适用情境

源流程或交互要求加载遮罩、成功提示覆盖整个宿主，包括正文的安全区留白。目标把条件 `@Builder` 通过 `.overlay()` 挂在已有顶部或底部避让 `padding` 的内容 Column 上，或者用短时自动消失的提示承载需要用户读完再关闭的引导。

## 例外与边界

- 源端只盖某个控件或局部容器时，局部 `.overlay()` 可以保留。浮层仅展示且下方要继续可操作时，在 builder 的最外层设 `Transparent`。
- 源端要求覆盖到系统栏下时，根 Stack 需实际覆盖对应窗口范围，或在框架管理避让且遮罩与系统避让边界相接时延伸遮罩绘制层。源端只盖应用内容区时按内容区边界挂载。

## 原因

`.overlay()` 按宿主组件定位，带避让内边距的内容宿主不等同于覆盖全页的宿主。默认参与命中的浮层还可能遮住请求保存的控件，遮罩尺寸和命中取决于挂载节点。

## 做法

1. 识别整页遮罩挂在带避让 padding 的内容根 `.overlay()` 上的写法，把正文和遮罩作为同一根 Stack 的兄弟。根 Stack 按要求铺满宿主，正文的安全区 padding 留在正文列。
2. 让加载和成功引导在各自的可观察状态为真时才作为后声明的根 Stack 子项出现。遮罩按该根的可布局宽高铺满，需要屏蔽背景时让整幅遮罩承接触摸，纯展示且下方仍可操作时设 `Transparent`。引导按钮保留自身命中。
3. 宿主已经在系统栏下全屏布局时，没有避让内边距的遮罩子项就按该窗口范围铺满。若宿主由框架避让、需求仍要遮罩背景绘制至相邻的状态栏和底部导航区，自 API 10 起在 Stage 应用的百分比满幅遮罩绘制层写 `.expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM])`，交互卡片继续在安全区布局。
4. 成功引导在保存实际完成后进入显示状态，需由用户读完并确认或关闭时，把它留在该状态直到对应操作。停留时间按源流程或交互要求，沿用已有全页遮罩时连同根节点挂载和状态出口一起复用。

## 可选检查

- 可上机时点正常状态的主按钮并看命中日志，同时核对加载与引导显示期间遮罩是否盖到预期上下边缘。需要用户确认时再验证提示持续到确认或关闭。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 不涉及。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕`overlay(value: string | CustomBuilder | ComponentContent, options?: OverlayOptions): T` 相对绑定组件定位，从 API 7 起接受文本，API 10 起接受 `CustomBuilder`，API 12 起也接受 `ComponentContent`。
- 〔原因 / 例外与边界〕普通 `.overlay()` 的 builder 浮层默认挡住底下的交互，在 builder 根配置 `HitTestMode.Transparent` 时下层也可以参与命中。
- 〔原因 / 做法第 1 步〕自 API 7 起，`padding(value: Padding | Length | LocalizedPadding): T` 所设置的普通内边距位于边框与内部内容之间，缩小留给内容布局的区域，其中 `LocalizedPadding` 自 API 12 起可用。
- 〔原因 / 做法第 1 步〕全页条件遮罩通过 `.overlay()` 挂在带安全区 padding 的根 Column 时，设备上的保存按钮可出现空命中，遮罩显示时底部 padding 带在像素对照中没有变暗。
- 〔做法第 1、2 步〕根 Stack 中默认由后声明的子项盖在前面，包含可观察状态的 `if` 在分支切换时移除前一分支，无匹配分支时不创建对应组件。
- 〔做法第 2 步〕自 API 7 起，`width(value: Length): T`、`height(value: Length): T` 的百分比宽高在父容器尺寸确定时取对应父尺寸为基准，两个轴的 `100%` 只覆盖可用的父布局范围。
- 〔做法第 2 步〕自 API 9 起，`hitTestBehavior(value: HitTestMode): T` 在未设时为 `Default`，命中的遮罩可挡住较低兄弟；`Transparent` 使较低兄弟也能参与测试，遮罩和自己的子节点仍能响应。
- 〔例外与边界 / 做法第 3 步〕Stage 应用自 API 10 起的 `expandSafeArea(types?: Array<SafeAreaType>, edges?: Array<SafeAreaEdge>): T` 作用于当前组件的绘制，百分比尺寸组件在边界与系统避让区相接时，`SYSTEM` 配合 `TOP` 和 `BOTTOM` 可向相邻的系统避让区画出背景，系统栏可能仍优先接收这些区域的事件。
