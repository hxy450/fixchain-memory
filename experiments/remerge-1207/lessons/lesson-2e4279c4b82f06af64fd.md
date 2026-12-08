<!-- lesson-2e4279c4b82f06af64fd · 由 lesson-67ab02abe6ec76f4129e 那组卡重新归并 · 改写库里的 lesson-2e4279c4b82f06af64fd -->

# 源颜色跟随主题时，直设颜色用资源或色板令牌，插值端点读取当前深浅色与应用配色

## 何时使用

规格提取或界面实现解读「页面零硬编码色值」时，或源端从 MaterialTheme.colorScheme 取颜色做插值、混合及状态过渡、目标要取得数值端点时。

## 适用情境

源端用系统深浅切换或应用内 MaterialTheme(colorScheme = …) 下发颜色；目标直设颜色时漏掉引用而显示组件默认色，或因插值要用数值而把主题端点抄成页面内浅色常量。

## 例外与边界

- 源在应用内切换多套色板，或深浅档只存在主题对象中且未用 ApplicationContext.setColorMode 统一应用时，主题色从可观察色板读取；与色板无关的遮罩、启动窗等仍可用资源。
- 源明确使用单套固定端点、目标已保留该约定，或目标已用当前主题的数值端点时，沿用现值或现有实现。

## 原因

颜色引用决定最终渲染的颜色，数值表示决定如何计算。省略属性会暴露目标默认样式，缓存单一浅色端点会丢掉源端的主题选择。

## 做法

1. 从源码定位语义色及主题切换来源，目标漏写颜色属性或插值端点是单套字面色时接回语义色。规格把「零硬编码」落实到控件行的具体资源键或色板令牌。单套色板随系统或应用统一深浅色时用 base/dark 对应资源，应用内独立切换色板时由可观察主题对象提供当前值。
2. 直接着色的 backgroundColor、fontColor 等消费 $r('app.color.<语义名>') 或本页当前色板令牌。用系统或应用统一色彩模式管理资源时，浅、深两套都按源值配同名键。仅在 Material3 1.4.0-alpha17 或 1.4.0 采用未覆写的内置浅深色板时，surface／surfaceContainer 分别用浅色 #FEF7FF／#F3EDF7、深色 #141218／#211F26，显式或动态色板用各自实际的端点。
3. 需要数值插值时从当前主题对象读两个值。若端点由本模块颜色资源承载，API 10 起用 resourceManager.getColorSync($r('app.color.<语义名>').id) 解析，在 Ability.onConfigurationUpdate 通知有效颜色模式变化时更新可观察主题状态，重算端点与当前画面。支持 API 9 或更低且要数值运算时从按源端浅深值建立的可观察色板取值。中间码或字节码 HAR 在 API 22 及之前也从色板取数。
4. 用源端的分数、曲线和颜色空间计算，Compose ui.graphics.lerp 的两端转到 Oklab 后以钳在 [0, 1] 的比例对三分量和 alpha 插值再转回终点色空间。自写 ARGB 混色的源端才按它的通道算法迁移。源用 FastOutLinearInEasing 时在 API 9 起可用 curves.cubicBezierCurve(0.4, 0, 1, 1).interpolate(fraction)。源只切换目标色再播放动画时传当前主题端点给同一过渡。
5. 页面已有匹配源行为的共享顶栏或主题对象时直接接入。配色接口还未交付时登记消费位置、源端浅深语义键、具写权的负责切片与闭合条件，让应用内主题切换也能刷新停在任意进度的页面。

来源支持：3 张卡 · 3 次迁移 · 3 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 未使用平台资源或框架源码。Compose material3-android 1.4.0-alpha17／1.4.0／1.5.0，ui-graphics 1.2.1、ui-graphics-android 1.8.2／1.9.0／1.12.0，animation-core-android 1.8.1／1.9.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1、2 步〕ArkUI Button 在 API 11 起的 ButtonAttribute.buttonStyle(value: ButtonStyleMode): ButtonAttribute 未显式设置时为 ButtonStyleMode.EMPHASIZED，系统按该样式确定颜色；backgroundColor 或 fontColor 可以显式覆写对应属性。
- 〔何时使用 / 适用情境 / 例外与边界 / 做法第 1、2、3 步〕ArkUI 全局 $r(value: string, ...params: any[]): Resource 自 API 7 起生成资源引用，$r('app.color.<名字>') 按有效颜色模式解析，dark 限定目录在深色下参与匹配，light 对应浅色，匹配不到同名键回到 base；ApplicationContext.setColorMode(colorMode: ConfigurationConstant.ColorMode): void 自 API 11 起可以显式选应用颜色模式，默认设置下随系统，资源匹配不读取应用自己保存的色板索引。
- 〔适用情境 / 做法第 1、2 步〕Compose Material3 1.4.0-alpha17 与 1.4.0 在 lightColorScheme()／darkColorScheme() 未覆写这两个参数时，surface → ColorLightTokens.Surface → Neutral98 = #FEF7FF，surfaceContainer → Neutral94 = #F3EDF7，深色对应 ColorDarkTokens 的 Neutral6 = #141218、Neutral12 = #211F26；显式传参或提供其他 ColorScheme 时 MaterialTheme.colorScheme 取当前组合范围内实际提供的配色。
- 〔做法第 3 步〕ResourceManager 的 getColorSync(resId: number): number 与 getColorSync(resource: Resource): number 都自 API 10 起返回对应资源的数值色，Resource 入参版自 API 20 起废弃；使用资源 ID 时应属于该 ResourceManager 的模块，中间码或字节码 HAR 在 API 22 及之前调用资源 ID 接口会抛异常、API 23 起可用，资源无效、不存在或循环引用时抛出错误。
- 〔做法第 3、5 步〕API 9 起 @kit.AbilityKit 的 Ability.onConfigurationUpdate(newConfig: Configuration): void 在系统配置改变时接收新配置，其中包含颜色模式；UIAbility 继承该回调。
- 〔做法第 4 步〕Compose ui-graphics 的 lerp(start: Color, stop: Color, fraction: Float): Color 将两端转换到 Oklab，对三分量及 alpha 插值，再转换到 stop.colorSpace，核对的 1.8.2、1.9.0、1.12.0 源码对输入分数钳在 [0, 1]。
- 〔做法第 4 步〕Compose animation-core 的 FastOutLinearInEasing 在 1.8.1 和 1.9.0 用 CubicBezierEasing(0.4f, 0.0f, 1.0f, 1.0f) 将输入进度映射到加速曲线上的进度。
- 〔做法第 4 步〕API 9 起 @kit.ArkUI 的 curves.cubicBezierCurve(x1: number, y1: number, x2: number, y2: number): ICurve 返回三次贝塞尔曲线，ICurve.interpolate(fraction: number): number 返回归一化输入对应的曲线插值，输入超出 [0, 1] 时钳到相应端点。
