# 菜单或下拉行的图标要按主题色着色时，用自定义行里的 Image.fillColor，不把 SVG 直传给菜单项

## 何时使用

界面实现阶段，为带图标的下拉或菜单行选定承载组件时

## 适用情境

源端菜单或下拉行的图标（drawableStart 或 item 图标）在矢量自身或布局上引用主题色，转换后的 SVG 只有占位色；目标准备用 bindMenu 的 MenuElement 数组或 MenuItem 的 startIcon。

## 例外与边界

- 图标资源自带的颜色就是源端显示色（没有主题着色）时，可直接传给系统菜单

## 原因

MenuElement 的 icon 与 MenuItem 的 startIcon 参数只收资源、没有填充色设置，占位色原样显示，深色下可能看不见。

## 做法

1. 改用 CustomBuilder 菜单或弹层的自定义行，行内 Image 设 .fillColor(对应的主题色资源)。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 框架源码 AOSP android-16.0.0_r1（VectorDrawable）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕安卓 vector 里的 android:fillColor="?attr/…"、根节点的 android:tint 按加载它的主题解析：布局上没写 tint 或 drawableTint 时图标照样是主题色，并随主题和深浅色变化。
- 〔原因〕MenuElement（bindMenu 的数组项）的图标字段是 icon?: ResourceStr 与 symbolIcon?: SymbolGlyphModifier（首段 @since 12），没有给 icon 设填充色的字段；两者同时配置时 icon 不显示。
- 〔原因〕MenuItemOptions.startIcon、endIcon 是 ResourceStr（不支持 Symbol 图标）；MenuItem 的专有属性 selected、selectIcon、contentFont、contentFontColor、labelFont、labelFontColor 里没有设起始图标填充色的。
- 〔做法第 1 步〕系统 Symbol 图标可以在系统菜单里着色：MenuElement.symbolIcon、MenuItemOptions.symbolStartIcon / symbolEndIcon（API 12 起，配置后对应的图片图标不显示）收 SymbolGlyphModifier，写法 new SymbolGlyphModifier($r('sys.symbol.ohos_photo')).fontColor([颜色资源]).fontSize('24vp')，import { SymbolGlyphModifier } from '@kit.ArkUI'。
- 〔做法第 1 步〕SymbolGlyph 的资源只能是系统预置的 symbol（$r('sys.symbol.…')），应用自己的 SVG 或图片不能当 symbol 用。
- 〔做法第 1 步〕Image.fillColor(color: ResourceColor) 只对 SVG 图源生效，替换 SVG 里所有可绘制元素的填充色；默认不填充。PNG 改色用 colorFilter。自 API 21 起设 supportSvg2(true) 时，fill 为 'none' 的部分不受 fillColor 影响。
- 〔做法第 1 步〕bindMenu 的 content 也可传 CustomBuilder（自定义菜单内容）；bindMenu(isShow: boolean, content, options?)（首段 @since 11）用绑定变量控制菜单显隐。
- 〔做法第 1 步〕Menu 里的单项也可用 MenuItem(value: CustomBuilder) 自定义整行的内容和布局。
- 〔原因〕bindMenu 的 MenuElement.icon 传 fill 为 #000000 的 SVG 时，设备上图标按黑色显示、不跟主题色，深色下几乎看不见。
