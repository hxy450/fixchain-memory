# 源端用图标字体（如 FontAwesome 字形配 Typeface）画单色、随主题着色的图标时，目标保持单色并接当前主题色，不写成彩色 emoji

## 何时使用

界面实现阶段，为文字旁的小图标（频率、提醒等副标题图标）选择目标承载方式与颜色时

## 适用情境

源端 TextView 设置图标字体 Typeface，文本是字体里的字形码点（如日历、铃铛），颜色取当前主题的对比色属性；规格可能已写“映射为系统符号或 SVG”。目标写者在 Text 里放了 📅、🔔 一类 emoji 并设 fontColor。

## 原因

emoji 由系统彩色字体绘制，fontColor 改不了它的颜色：图标变成彩色，不随深浅主题变化，外形与粗细也和源字形不同。

## 做法

1. 先核源端图标的来源：字体文件、字形码点与着色所用的主题属性。
2. 目标把同一字体文件放进资源并注册后，Text 设 fontFamily 显示同一码点、fontColor 取当前主题色；规格选了系统符号或 SVG 时，用 SymbolGlyph 的 fontColor 或 SVG 的 fillColor 接当前主题色，图形选同类单色形状。不用 emoji 承载字体图标。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕ArkUI Text 的内容是 📅、🔔 这类 emoji、同时设了 fontColor 时，设备上这两个图标显示为彩色表情，fontColor 没有把它们着成单色
- 〔做法第 2 步〕注册自定义字体：用 UIContext 的 getFont() 取 Font 对象（Font 类型从 @kit.ArkUI 导入），调 registerFont(options: font.FontOptions): void（API 10 起）；FontOptions 的 familyName、familySrc 都是 string | Resource，familySrc 支持 Resource 引用、$rawfile 路径、相对路径和绝对路径（沙箱里的文件用 file:// 前缀）；注册过程是异步的、不支持并发调用，文档建议在 aboutToAppear 等页面初始化阶段提前调，应用全局使用时在 EntryAbility 的 onWindowStageCreate 里 windowStage.loadContent 的回调中注册；@ohos.font 的 font.registerFont 自 API 18 起废弃，替代接口是 UIContext 的 Font.registerFont；文档另推荐 @ohos.graphics.text 的 FontCollection.loadFontSync(name: string, path: string | Resource) 加载 ttf、otf 字体
- 〔做法第 2 步〕Text 的 fontFamily(value: string | Resource) 不设时为 HarmonyOS Sans；值写已注册的自定义字体名（registerFont 的 familyName，或 loadFontSync 的 name）时用该字体，多个字体用逗号分隔、按顺序优先；文档的图标字体示例把 Text 的内容写成字形的 Unicode 码点（或 String.fromCharCode(码点)），配 fontFamily 写注册的图标字体名来显示字形
- 〔做法第 2 步〕SymbolGlyph(value?: Resource)（API 11 起，仅 Stage 模型）只显示系统预置的 symbol 资源（$r('sys.symbol.名字')），引用非 symbol 资源显示异常，不传时不显示图标；颜色用 fontColor(value: Array<ResourceColor>)，值为 undefined 时用图标的默认颜色、跟随主题；渲染策略不设时为 SymbolRenderingStrategy.SINGLE（单色），这时设多个颜色只有第一个生效，文档在 SINGLE 处写默认为黑色；MULTIPLE_COLOR 最多三个颜色、按图层顺序对应；MULTIPLE_OPACITY 只取第一个颜色，三层默认透明度依次为 100%、50%、20%
- 〔做法第 2 步〕SymbolGlyph 的图标显示大小由 fontSize(value: number | string | Resource) 决定，单位 fp、不支持百分比，不设时为 16fp；设 width、height 只改组件的占位大小，不改图标大小
- 〔做法第 2 步〕系统 symbol 资源的名字列在鸿蒙 SDK 的 ets/build-tools/ets-loader/sysResource.js 的 symbol 段（API 23 的 SDK 里约 4000 个），其中有 calendar、bell，写成 $r('sys.symbol.calendar')、$r('sys.symbol.bell')
- 〔做法第 2 步〕Image 的 fillColor(value: ResourceColor) 只对 SVG 图源生效，设了就把 SVG 里所有可绘制元素的填充色换成这一个颜色；不设时不另外填充；传入异常值时用默认主题色：浅色模式黑色、深色模式白色；API 15、API 20 起另有接受 ColorContent、ColorMetrics 的重载；API 21 起给 Image 设 supportSvg2(true) 时 fillColor 依赖 SVG 里各元素的 fill 属性，fill 为 none 的元素不受 fillColor 影响，supportSvg2 不设时为 false，fillColor 照旧替换全部元素的填充
- 〔做法第 2 步〕$r 引用的应用颜色资源按设备当前状态匹配限定词目录：resources 下有颜色模式限定词为 dark 的目录（如 dark/element）且其中有同名资源时，深色模式下取它的值，限定词目录里找不到时才回落到 base 目录；rawfile、resfile 不按设备状态匹配
