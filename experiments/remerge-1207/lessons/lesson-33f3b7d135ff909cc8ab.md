<!-- lesson-33f3b7d135ff909cc8ab · 由 lesson-80dd4e626e1c207028e6 那组卡重新归并 · 新建 -->

# 源滚动条进页会先亮再淡出时，Scroll 到时关条、触摸再恢复 Auto，宽色按源主题

## 何时使用

把有框架滚动条的 Android ScrollView/HorizontalScrollView、GridView/ListView 转成 ArkUI Scroll、Grid/List，需要复现进页短亮、滚动再显和滚动条样式时。

## 适用情境

源控件按实际内容尺寸能滚动，滚动条沿该轴启用、进页先亮再淡出。目标只用默认 Auto 或 Scroll 定时 On→Auto 时，首显会缺失或多亮一段；条宽和条色也可能沿用目标默认或取错滚动轴。

## 例外与边界

- 源轴禁用滚动条，或没有滚动范围且也未要求常画轨道时，保持该轴隐藏；内容以后可能超出视口时，按实际滚动范围启用。
- 源设置 fadeScrollbars=false 且条可见时，目标用 BarState.On 保持显示；源只在滚动时显示时用 BarState.Auto。
- Scroll 的 Off→触摸 Down→Auto 分支覆盖触摸滚动入口；页面没有触摸按下也会滚动时，用对应的滚动入口单独验证该次条能否显示。

## 原因

Android 在窗口可见时能独立唤醒可淡出的滚动条，外观和时间取自当前控件及其主题；ArkUI 用滚动条状态控制显隐，在已测的 Scroll 上，程序切入 Auto 本身会开始一段新的显示时间。

## 做法

1. 先用参照设备的内容与视口确认源滚动轴和范围，网格按实际行高、行数、间距和内边距核。源进页先亮再淡出时，若目标只写 Auto 或 Scroll 定时 On→Auto，则补独立唤醒；若目标沿用默认宽色或用了另一轴样式，则单独补对应轴的条宽和条色。
2. 沿控件和设备命中的主题 parent 链取对应轴的 thumb、track 和 tint，优先采用 drawable 固有粗细，退回 `scrollbarSize`；Holo 九宫格压成单色条时按可见宽色取样，框架 Material 无覆写的手机用 4dp 和 `#84FFFFFF` 经主题 `colorControlNormal` 着色的结果。用 `scrollBarWidth`（vp）和 `scrollBarColor` 写入随源主题切换的值，API 22 起可直接传颜色资源，旧版传该主题的 ARGB 值，取不到就在转换报告登记。
3. 唤醒时长用参照机从页面可见到条开始淡出或消失的录屏对拍，已有实测的目标时长沿用；只有主题资源可用时以 `4 × scrollbarDefaultDelayBeforeFade` 作为开始淡出的基线，未覆盖的 Holo 是 1200ms、Material 是 1600ms，两者淡出段均为 250ms。
4. 触摸滚动的 Scroll 在宿主可见时设 `BarState.On`，到设定时长切 `BarState.Off` 收起，收到 `onTouch` 的 `TouchType.Down` 且当前为 Off 才设 `BarState.Auto`。同一可见周期只保留一个计时器，页面隐藏时撤销，重进页时重新唤醒。
5. 可滚动的 Grid 在宿主可见时先 On，源同档的录屏显示约 1.2 秒后淡出且目标对拍未出现额外停留时，到时转 Auto；List 同样先录目标从 On 转 Auto 的结果，按自身测得的时序选择。Grid/List 若出现 Scroll 那样的 Auto 额外停留，再以这类容器自己的录屏验收 Off 后由 Down 恢复 Auto 的写法。

## 可选检查

- 同一设备上录下进页、空等收起、触摸后第一次滚动和退回重进；比较参照机与目标的可见时长、条宽和背景合成色，分别核水平和垂直样式。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台资源 android-30、android-33、android-36.1；源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 原因 / 做法第 1、3 步 / 例外与边界〕Android View 在窗口变可见时触发首次唤醒，仅对已启用的轴和可淡出的滚动条调度，首次延迟按有效 scrollbarDefaultDelayBeforeFade 四倍，之后按 scrollbarFadeDuration 淡出，滚动会再次唤醒；fadeScrollbars=false 时启用的条保持显示，没有滚动范围时只会绘制显式要求常画的轨道，thumb 不绘制。
- 〔做法第 1 步〕AbsListView 判断能否在某方向继续滚动时，查看首尾可见位置及首尾子项与上下内边距的关系；HorizontalScrollView/ScrollView 的轴上滚动范围由子内容和本身尺寸决定。
- 〔做法第 2 步〕Android View 分方向读取 scrollbarThumbHorizontal/Vertical 和 track，滚动条粗细先取该方向 track 的固有粗细（没有 track 时取 thumb），无正值才用 scrollbarSize，位图透明边缘属于 drawable 的固有范围。
- 〔做法第 2 步〕所核 Android 手机上，框架 Material 的主题和控件未另设时，默认 scrollbarSize 为 config_scrollbarSize 即 4dp，横向 thumb 为 scrollbar_handle_material，竖向在深色 Theme.Material 由 config_scrollbarThumbVertical 解析为同一 drawable，于浅色 Theme.Material.Light 及其 DarkActionBar 内容样式直接引用同一 drawable；手表可另选竖向 drawable，应用和配置覆盖时按有效值。
- 〔做法第 2 步〕未另设 tint 的框架 Material 手机 thumb 为 #84FFFFFF，经 SRC_IN 叠乘默认 colorControlNormal（textColorSecondary）的 alpha 后，浅色含 DarkActionBar 内容在 android-30 的 0.54 黑约为 #47000000，在所核 android-33、36.1 的 0.60 黑约为 #4F000000，深色三个版本的 0.70 白约为 #5DFFFFFF；主题覆盖时由实际 tint 决定。
- 〔做法第 2 步〕手机上的框架 Theme.Holo 和 Theme.Holo.Light 未另设时，两轴的 scrollbarSize 均为 10dp，theme 分别选 scrollbar_handle_holo_dark/light；所核 mdpi、hdpi、xhdpi、xxhdpi 九宫格均有透明外缘，中心色分别为 #80808080 和 #99808080，固有粗细含透明外缘。
- 〔做法第 3 步〕未另设 scrollbarDefaultDelayBeforeFade 和 scrollbarFadeDuration 的手机框架主题中，Holo 深浅主题的默认延迟为 300ms、Material 深浅主题及 Light.DarkActionBar 内容为 400ms，两组淡出段均为 250ms，首次调度分别在 1200ms 和 1600ms 后开始淡出。
- 〔原因 / 做法第 1、4、5 步 / 例外与边界〕ArkUI `scrollBar(barState: BarState): T` 在 Scroll/Grid/List 的组件接口自 API 7 起可用，List/Grid/Scroll 的通用接口自 API 11 起可用；Off 隐藏、On 持续显示、Auto 按需显示（枚举文档记载触摸时显示、2 秒后消失），Scroll 和 Grid 在本机 API 23 未覆写时为 Auto，Grid 在 API 9 及以前默认 Off。
- 〔做法第 2 步〕ArkUI 内置 Scroll/Grid 的 `scrollBarWidth(value: number | string): T` 自 API 7 起用 vp 设置正常及按压态条宽，零宽隐藏，未设置通常为 4vp；List 通过 API 11 起的 ScrollableCommonMethod 获得同类签名。
- 〔做法第 2 步〕ArkUI 内置 Scroll/Grid 的 `scrollBarColor(color: Color | number | string): T` 自 API 7 起，List 的通用接口自 API 11 起，各自在 API 22 起支持 `scrollBarColor(color: Color | number | string | Resource): T`；普通手机未设置时默认相当于 #66182431，通用文档另列儿童智能表的默认白色。
- 〔做法第 4、5 步〕ArkUI 自 API 7 起在 @Entry 页面用 `onPageShow?(): void`、`onPageHide?(): void` 接收显示和隐藏，NavDestination 自 API 10 起有 `.onShown`、`.onHidden` 回调，API 21 起回调提供 VisibilityChangeReason。
- 〔做法第 4、5 步〕ArkUI 的 `onTouch(event: (event: TouchEvent) => void): T` 自 API 7 起响应触摸，`event.type` 为 TouchType.Down 表示手指按下；全局 `setTimeout(handler: Function | string, delay?: number, ...arguments: any[]): number` 返回计时器 ID，`clearTimeout(timeoutID?: number): void` 可用该 ID 取消。
- 〔原因 / 做法第 3、4 步〕HarmonyOS 6.1.0 的实测横向 Scroll 进页设 On 后于 1.2 秒切 Auto，或切 Off 隔 50ms 切 Auto，都要约 3 秒才消失；到时只切 Off 会立即隐藏。
- 〔做法第 3、5 步〕Android 参照机上，Holo 网格在实际可滚时进页出现细灰条，约 1.2 秒后淡出；横向框架 Material 工具带的另一次取样只确认约 1.2–1.8 秒仍可见、2.4 秒时已消失。
