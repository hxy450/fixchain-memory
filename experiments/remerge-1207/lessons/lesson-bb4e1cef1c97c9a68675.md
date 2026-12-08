<!-- lesson-bb4e1cef1c97c9a68675 · 由 lesson-7b19b801e0f21481d1d6 那组卡重新归并 · 新建 -->

# Compose 从当前主题读色或排版时，ArkUI 页面与公共组件在渲染期读同一可观察主题

## 何时使用

迁移以 Compose 主题提供当前外观的页面、公共组件或弹层，或为它们实现共享主题和宿主接线时。

## 适用情境

源端用 isSystemInDarkTheme() 或应用设置选择色板和字号，经 CompositionLocal 或 MaterialTheme 下发。目标用亮色常量、单套 $r 色板或字号、构造期快照，或把主题结果发布给没有 UI 订阅的对象。

## 例外与边界

- 只表示一套色板的系统深浅两态，且声明式属性已有有效的 base/dark 同名资源、无需读取数值或响应应用独立设置时，保留成对资源引用。
- 源端本来固定外观的消费范围（例如规格独立规定固定浅色的小组件）保留固定外观。与可选色板无关的遮罩和启动窗底色可继续使用资源，并保留源端所需的深浅值。

## 原因

Compose 的颜色和排版由当前组合位置的提供者决定。静态资源只按资源配置匹配，字段初始化只求值一次，未被 ArkUI 观察的模块变量或发布值也无法触发已有界面更新。

## 做法

1. 看到源端渲染期读 CompositionLocal 或 MaterialTheme，而目标使用固定色板、静态字号或字段快照时，把对应值改绑同一可观察主题的渲染期读取点。应用内选色板、独立深浅档或排版时，普通颜色属性也走当前主题。只有一套色板且声明式资源随生效深浅配置解析时，可保留 base/dark 同名键。
2. 为 API 12 起的 ArkUI V2 定义共享 @ObservedV2 主题类，用 @Trace 跟踪实际变化的深浅档、色板和排版状态。跨页共享时用 AppStorageV2.connect 以同一类型、标识和默认构造器连同一个实例，按设置一次更新当前主题组合。
3. 跟随系统时在宿主 UIAbility.onCreate 读取 context.config.colorMode 初始化主题，并在 onConfigurationUpdate 接收有效变化。应用有 Light/Dark/System 档时，显式档取该档，System 档取有效系统配置，设置动作直接更新主题状态。若也调用 setColorMode，切回 System 时用 COLOR_MODE_NOT_SET 解除覆盖后再消费系统配置，应用设置入口去重并防重入，配置回调只更新主题状态。
4. 在 build() 的属性表达式或它调用的 getter 中读取当前色板和排版。可选颜色参数用 @Param 默认 undefined，getter 优先用传入的颜色，否则读主题。插值、透明度和混色取当前两端颜色再计算，Canvas 等命令式绘制先初始化颜色，再以 @Monitor 监听所读的可观察主题字段，更新缓存并重绘。
5. 源用 Material 3 的 ColorScheme/Typography 时，按源依赖版本和显式参数保留实际生效的 surfaceContainer 系列及排版的字族、字号、行高、字重、字距。在 Text 中把对应值绑定到渲染期的排版属性，有应用内字号缩放时只在一个位置应用这层缩放。
6. 源控件配色来自当前主题时，把其实际消费的颜色角色绑定到控件属性。对未覆写颜色的 Material 3 Switch，开态轨道取 primary、滑块取 onPrimary，关态滑块取 outline，关态轨道在已核正式版 1.0.0–1.2.1 取 surfaceVariant、1.3.0–1.5.0 取 surfaceContainerHighest。目标 API 12 起的 Stage Toggle Switch 可绑定 selectedColor、switchStyle 的 unselectedColor 和按开关态求值的 switchPointColor。源还要求独立描边或禁用态派生色时，保留各分支的令牌映射，必要时自定义 Toggle 内容。
7. 写跨功能契约时指定主题状态、入口和各消费文件的负责方与写权。共享主题未就绪时先走单一读取入口，逐文件登记待改绑的属性及验收方式。交付前自己写脚本列出仍命中的固定色板、主题角色 $r、静态排版资源及 getColorSync 调用，只复核命中项，并把尚未接上的消费点交给有写权的任务。主题接线待完成时保留验收项为未通过，验证逐项对应状态写入、宿主调用和消费点。

来源支持：5 张卡 · 5 次迁移 · 5 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Google Maven 源码包 Compose Material 3 1.0.0、1.1.2、1.2.0、1.2.1、1.3.0、1.3.2、1.4.0、1.5.0，Foundation 1.0.0、1.12.0、1.13.1。BOM 2026.05.00、2026.08.00、2026.09.00 均映射 Material 3 1.4.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 做法第 1、5 步〕Compose Material 3 的 MaterialTheme 在组合子树中提供当前 ColorScheme 和 Typography，MaterialTheme.colorScheme 与 MaterialTheme.typography 读取当前位置的 CompositionLocal。应用显式传入色板或排版时，子树读到该提供值。
- 〔做法第 3 步〕Android 上的 Compose Foundation isSystemInDarkTheme() 从 LocalConfiguration.current.uiMode 读取夜间位，仅当 UI_MODE_NIGHT_MASK 结果为 UI_MODE_NIGHT_YES 时返回 true。
- 〔适用情境 / 原因〕颜色资源按生效配置选择匹配的限定词目录，当没有匹配目录或匹配目录缺该键时回落到 base。dark 和 light 是颜色模式限定词，资源匹配没有应用自选色板编号这一维。
- 〔例外与边界 / 做法第 1 步〕在声明式组件属性中，$r('app.color.<语义名>') 和 $r('app.float.<名称>') 用类型和名字指向已打包的资源定义。颜色模式相同而应用状态改选另一套色板或字号时，同一个资源标识仍指向原资源定义。
- 〔适用情境 / 原因 / 做法第 1、7 步〕生效色板保存在应用运行时状态，而设置页与主页面的声明式颜色继续读取一套固定的同名资源时，应用内换板仍显示原色板，未绑定主题的开关保留平台色。
- 〔原因 / 做法第 2、4 步〕API 12 起的 ArkUI V2 中，@ObservedV2 类被 @Trace 修饰的属性发生可观察变化时，读取并绑定该属性的 UI 刷新。只在初始化时求得的普通颜色值不会形成该 UI 绑定。
- 〔做法第 2 步〕API 12 起从 @kit.ArkUI 导入的 `AppStorageV2.connect<T extends object>(type: TypeConstructorWithArgs<T>, keyOrDefaultCreator?: string | StorageDefaultCreator<T>, defaultCreator?: StorageDefaultCreator<T>): T | undefined` 按同一个标识共享应用内存中的实例。首次连接不存在的标识时使用默认构造器，同一标识混用类型会导致异常。
- 〔做法第 3 步〕从 @kit.AbilityKit 导入 UIAbility、Want、AbilityConstant、Configuration 和 ConfigurationConstant 时，Stage UIAbility 自 API 9 提供同步冷启动回调 onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void，并继承 onConfigurationUpdate(newConfig: Configuration): void。UIAbilityContext.config: Configuration 从 API 9 提供启动时可读的配置。
- 〔做法第 3 步〕API 9 起 Configuration.colorMode?: ConfigurationConstant.ColorMode，深色为 COLOR_MODE_DARK (0)，浅色为 COLOR_MODE_LIGHT (1)，未设置为 COLOR_MODE_NOT_SET (-1)。未设置应用与 Ability 的显式深浅色时跟随系统。颜色优先级为 Ability、应用、系统。
- 〔做法第 3 步〕Stage 模型 API 11 起的 ApplicationContext.setColorMode(colorMode: ConfigurationConstant.ColorMode): void 在主线程设置应用深、浅或跟随系统，显式设定期间应用不接收对应的系统深浅变化。接口参考要求窗口建好、页面 loadContent 完成后调用，适配指南另有 onCreate 示例。
- 〔做法第 3 步〕在已接入 onConfigurationUpdate 且该回调重新调用 setColorMode 的冷启动路径中，观察到同步回灌形成递归，最后栈溢出。
- 〔做法第 4 步〕API 12 起 @ComponentV2 的 @Param 是父到子的单向输入，支持 undefined 和联合类型并允许本地初始化。ArkUI ResourceColor = Color | number | string | Resource，颜色属性可接适用的色值或资源。
- 〔做法第 4 步〕API 12 起 V2 的 @Monitor('path') 方法装饰器可用 onValueChange(monitor: IMonitor) 监听指定路径的可观察变化。普通字段的缓存数值没有自身的主题依赖。
- 〔做法第 5 步〕Compose Material 3 正式版 1.2.0–1.2.1 的 lightColorScheme()/darkColorScheme() 未覆写参数时，按 surfaceContainerLowest、Low、Container、High、Highest 的顺序使用浅色 #FFFFFF / #F7F2F7 / #F1ECF1 / #ECE7EC / #E6E1E5 与深色 #0E0E11 / #1C1B1F / #201F23 / #2B292D / #313033。1.0.0 与 1.1.2 的工厂没有这五个参数。显式传入的值优先。
- 〔做法第 5 步〕Compose Material 3 正式版 1.3.0、1.3.2、1.4.0 与 1.5.0 的 lightColorScheme()/darkColorScheme() 未覆写参数时，按 surfaceContainerLowest、Low、Container、High、Highest 的顺序使用浅色 #FFFFFF / #F7F2FA / #F3EDF7 / #ECE6F0 / #E6E0E9 与深色 #0F0D13 / #1D1B20 / #211F26 / #2B2930 / #36343B。显式参数与动态配色使用其自身的值。
- 〔做法第 5 步〕在已核的 Compose Material 3 1.0.0、1.2.1、1.3.0、1.4.0、1.5.0 中，应用未另设相应样式时，Typography() 在默认浅色和深色主题均使用 bodyLarge 16sp、24sp 行高、常规字重、0.5sp 字距，以及普通 titleMedium 16sp、24sp 行高、中等字重、0.2sp 字距。显式样式取其传入的 TextStyle。
- 〔做法第 5 步〕普通 Text 的数值字号、行高、字距按 fp 解释。有效的 lineHeightMultiple 自 API 22 起覆盖 lineHeight，letterSpacing 在 API 20 起额外可接 Resource。
- 〔做法第 6 步〕可用且未另传颜色的 Compose Material 3 Switch，开启时轨道和滑块分别使用当前色板的 primary 与 onPrimary，关闭时滑块用 outline。关闭轨道在已核正式版 1.0.0–1.2.1 使用 surfaceVariant，1.3.0–1.5.0 使用 surfaceContainerHighest。禁用时库改选各自的禁用轨道、滑块和边框分支。
- 〔做法第 6 步〕对普通 ToggleType.Switch，selectedColor(value: ResourceColor): ToggleAttribute 与 switchPointColor(color: ResourceColor): ToggleAttribute 自 API 8 分别设置打开轨道与圆形滑块，Stage API 12 的 switchStyle(value: SwitchStyle): ToggleAttribute 可通过 unselectedColor?: ResourceColor 设置关闭轨道。
- 〔做法第 6 步〕在 Stage API 12 起，`ToggleAttribute.contentModifier(modifier: ContentModifier<ToggleConfiguration>): ToggleAttribute` 可自定义 Toggle 内容区，ToggleConfiguration 提供 isOn、enabled 和 `triggerChange: Callback<boolean>`。
