<!-- lesson-c7cbe0dfe11d26953e89 · 由 lesson-fde79829831c2269e925 那组卡重新归并 · 新建 -->

# 有滚动范围的 GridView／ListView 迁 ArkUI：还原初显和滚动条样式，按源系统设置越界效果

## 何时使用

Android GridView 或 ListView 已能滚动，源未写 scrollbars 或 overScrollMode，目标 Grid 或 List 准备全用默认时。

## 适用情境

源列表按实测行高与可视区高能滚动，主题提供滚动条；进页短暂亮起，再随滑动显示。目标 Grid 或 List 默认 Auto，Grid 默认无越界效果，可能在恢复正确格高后才暴露偏差。

## 例外与边界

- 源 scrollbars=none 或运行时禁用对应滚动条，目标该轴用 BarState.Off；源 overScrollMode=never 时用 EdgeEffect.None。
- 源 IF_CONTENT_SCROLLS 且内容确实不超出视口时，保持没有可滚动条和越界反馈；源显式 ALWAYS 时保留短内容触边效果。

## 原因

滚动条可见窗口和越界效果来自不同的源状态，目标 Auto 和 Grid 无边缘效果不能覆盖首次显示与源系统的触边行为。

## 做法

1. 源 GridView／ListView 转 Grid／List 时先以参照行高、行数和实际视口确认滚动范围，再写滚动条初显、滚动时显示与越界三项；先恢复真实行高和滚动承载，再为会滚动的内容设置指示。
2. 源首次显示时会暂亮且平时按需显示，目标以状态绑定 scrollBar，页面可见时设 BarState.On，到源时间切 Auto，离页取消计时。对默认 Holo 且参照机同样首亮约 1.2 秒时以此为延时；若要求复刻后续淡出曲线，单独绘制按源时序淡出的指示条。
3. 按实际主题滚动条 drawable 的可见部分取颜色和宽度，显式设置 scrollBarWidth 与 scrollBarColor；深浅随源主题资源切换。校对深色参照机实测约 4vp、#7B808080 时才用这组取样值，其他配置取本机对应 drawable 或对照片段量得的尺寸和色值。
4. 源有越界时，Android 12+ 对照确有拉伸回弹则用 EdgeEffect.Spring 复现回弹，要求形变曲线也相同时按拉伸实测绘制；Android 11 及以下对照发光时用 EdgeEffect.Fade 承接边缘着色。源只在有滚动范围时生效的分支设 alwaysEnabled: false；源确认常开则设 true。

## 可选检查

- 截取进页、稳定后、一次滚动和拖过边界四个时段；同样核对短列表。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台资源 android-30、34、35、36（Holo 滚动条）；源码 android-36.1；Android 12 系统行为说明。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1、2 步〕Android View 配置了可见轴和 fading scrollbars 时，在初始唤醒用 scrollBarDefaultDelayBeforeFade 的四倍，普通滚动用单倍，Off 状态唤醒有 750ms 下限。无覆写的 Holo 暗、浅主题的框架延时为 300ms，初次对应 1200ms，主题淡出持续 250ms。
- 〔做法第 3 步〕无覆写的 Holo 暗、浅主题滚动条外框尺寸 scrollbarSize 均为 10dp，垂直 thumb 分别走 scrollbar_handle_holo_dark/light 九宫格；android-36 的 mdpi、hdpi、xhdpi、xxhdpi 可见中部深色为 #80808080、浅色为 #99808080，含透明边距的资源大小不等于实绘色带宽。
- 〔做法第 2、3、4 步〕一台 Android 12 对照机的 Holo 暗色可滚动网格，录屏首显细灰滚动条约 1.2 秒后淡出，拖动重现，触边呈拉伸回弹。
- 〔做法第 4 步 / 例外与边界〕Android View 未设 overScrollMode 时默认为 IF_CONTENT_SCROLLS，AbsListView 在可滚时才触边；NEVER 关闭效果。Android 11 及以下默认发光，Android 12 起默认拉伸回弹；当前 EdgeEffect 源码禁用动画时跳过效果，拉伸绘制需 RecordingCanvas。
- 〔做法第 2 步 / 例外与边界〕GridAttribute.scrollBar(value: BarState): GridAttribute 与 ListAttribute.scrollBar(value: BarState): ListAttribute 自 API 7 起可控制 Off、Auto、On；无设置时两组件 API 9 及以下为 Off、API 10 起为 Auto，Auto 按需显示，On 常驻。@Entry 页可用 onPageShow(): void 接收显示回调。
- 〔做法第 3 步〕GridAttribute.scrollBarWidth(value: number | string): GridAttribute 和 scrollBarColor(value: Color | number | string): GridAttribute 自 API 7 起，Grid 颜色重载自 API 22 起可传 Resource；List 继承的同类通用方法自 API 11 起，手机未另设时通常为 4vp、#182431 的 40% 不透明度，儿童智能表有不同默认色。
- 〔做法第 4 步 / 例外与边界〕GridAttribute.edgeEffect(value: EdgeEffect, options?: EdgeEffectOptions): GridAttribute 自 API 10、ListAttribute 的对应接口自 API 7 起。Grid 未设置时为 None，List 默认为 Spring；Spring 为弹性、Fade 为边缘着色，options 自 API 11 起可设 alwaysEnabled，Grid 和 List 未指定时均为 false。
