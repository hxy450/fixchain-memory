# 源 Compose 在运行时选择色板或排版时，让首屏、页面、公共组件和自绘读取同一有效主题

ID：`lesson-3f9064bedb86f59157ef` · 版本：8

[本主题](index.md)

## 何时使用

源用 `isSystemInDarkTheme()`、应用偏好或动态主色选主题，页面或复用组件读 `MaterialTheme.colorScheme` 或 `MaterialTheme.typography`。目标只有两套常量却直引浅色值，或只储存偏好、切 `setColorMode`、读一次字段初值、沿用固定 `$r` 或系统控件色，导致实际消费者不切换。源在 `super.onCreate` 或 `setContentView` 前应用偏好而目标先 `loadContent`，或目标把源动态取色无条件标成不支持、开关恒可用时也适用。

## 适用情境

用于 Stage 的代码派生主题和运行时字阶。覆盖应用壳、已打开和后开的页面及弹层、复用组件、按状态派生的颜色、要重取值的 Canvas 和本地 HTML。色彩模式决定选哪一档，壁纸主色是动态生成色板的一项输入。

## 例外与边界

- 源允许应用偏好覆盖系统时保留其优先级。源明确给某个消费者独立配色或固定浅色时按其单独约定，包括已明确固定的服务卡片、遮罩和启动窗。
- 同名限定资源或覆盖 ResourceManager 已能表达实际浅深，且消费者随配置重新取到有效值时沿用。代码在同一浅深档还要切多套色板时走共享主题。
- 壁纸取色不可调用、没有可用主色或偏好关闭时，按当前浅深使用固定资源。源要求完整动态角色时按已批准的等价方式、能力范围和设备条件落实。

## 原因

Compose 的主题消费者读自己所在子树的有效主题。目标若直接引用一套色板、缓存一次颜色或字号，系统切换只会改变配置，已打开的页面、共享控件和画布仍可能保持旧样式。

## 做法

1. 源 `MaterialTheme.colorScheme` 或 `MaterialTheme.typography` 会随系统、应用设置或动态配色变化，而目标写了浅色直引、本地派生的浅色值、固定字阶或初始化缓存时，按第 2、3、6、8 步接通实际消费者。源有壁纸动态色时先按目标兼容版本核 SDK 的 `openharmony`、`hms` 和 Kit 导出，按 `@since`、`@deprecated`、`@systemapi`、`@permission` 和设备实测判定能力，兼容性或取舍待批的规格保留 `proposed` 与具体原因。
2. ArkUI V2 将系统模式、用户选择、动态偏好及有效色板和字阶接到共享 `@ObservedV2` 对象的 `@Trace` 状态，显式选择与系统模式分开存，获批采用品牌固定色板时按有效模式在实际浅深两套角色间选值。API 12 起在壳、页面和公共组件用 `@kit.ArkUI` 的 `AppStorageV2.connect` 取得同一类型和标识的实例，首次提供构造器。共享实现未到位时用一个临时取值入口，登记实际文件、主题角色、提供方、消费者、写者及切换验收。
3. 需要跟随系统时保留应用与 Ability 的跟随设置，在 `UIAbility.onCreate` 读取 `this.context.config.colorMode`，在 `onConfigurationUpdate(newConfig)` 将 `newConfig.colorMode` 交同一更新函数，`COLOR_MODE_DARK` 与 `COLOR_MODE_LIGHT` 分别选源深、浅色板，未明确时沿用已知配置或资源默认。如果由实际渲染壳独占这项同步，首次显示前读宿主配置，API 10 起可在该壳建好 UI 上下文后用 `this.getUIContext().getMediaQuery().matchMediaSync('(dark-mode: true)')` 监听 `change`、以 `matches` 更新同一状态，壳销毁时用同一回调 `off`。源要求恢复先于首帧时，API 10 起在 `onCreate` 用 `preferences.getPreferencesSync(context, options).getSync` 恢复同一存储并在 `loadContent` 前准备有效主题，只有异步读时等读取与提交完成再显示业务页。
4. 仅在源确有全局固定模式时，API 11 起以首屏已恢复的偏好选浅深，窗口创建且 `loadContent` 完成后在主线程调用 `ApplicationContext.setColorMode`。恢复跟随用 `COLOR_MODE_NOT_SET`，让配置回调同步观察状态并避开重复设置。交付系统和装载上下文已实测 `onCreate` 同步设置可正确覆盖首帧时沿用该入口。
5. 源支持动态色且批准采用可调用的公开兼容路径时，用 `@kit.BasicServicesKit` 的 `wallpaper.getColors(wallpaper.WallpaperType.WALLPAPER_SYSTEM)` 探测主屏主色并生成所需浅深角色，该公开入口自 API 7 提供、自 API 9 废弃，系统版同步入口限系统调用。偏好关闭时仍可探测，设置项是否可用取决于探测，偏好开启且有主色才渲染动态配色，失败或空结果走当前浅深固定资源。
6. 在 `build()` 或渲染时调用的 getter 读取有效色板和字阶，覆盖普通控件、复用组件、弹层和动画端点，按有效角色派生透明度、混色和状态色。保留显式颜色优先级时 `@Param` 可默认 `undefined`。按源角色、覆盖与缩放绑定字号、行高、字重、字距和实际用到的 `surfaceContainer` 等缺省角色。源指定 Switch 开启轨道与滑块为 `primary`、`onPrimary`，关闭为 `surfaceContainerHighest`、`outline` 时，API 12 起用 `selectedColor`、`switchStyle` 的 `unselectedColor` 和按状态取色的 `switchPointColor`。
7. 支持动态色时订阅壁纸和偏好变化，壁纸 `colorChange` 只消费主屏类型并用同一回调 `off`，用户更改偏好时持久化并更新同一观察状态。应用选定模式与系统不同时，API 12 起用 `@kit.LocalizationKit` 的 `resourceManager`，从 `getOverrideConfiguration()` 取配置并设定 `colorMode`，用 `getOverrideResourceManager(config).getColorSync(资源ID)` 读取同名资源。跟随系统时用当前生效配置，低版本按共享状态选择实际浅深值，生成颜色字符串时按消费格式保留 alpha。
8. Canvas 或本地 HTML 在初始化把资源转成直接颜色时，用同一可重入取色函数在出现和有效主题变化时重取并重绘或重新生成加载，移除时注销订阅。主题项关闭前自己写脚本，只看本次应变的色彩槽、状态、弹层、画布与字阶中仍使用局部常量、固定资源、默认色或单次缓存的消费者，跨写域交实际写者，等渲染与重绘消费接通再闭合。

## 可选检查

- 分别核深色冷启动、已打开的页面和公共组件切换系统模式以及之后进入页面、打开弹层的表现，按批准范围保留独立固定配色。
- 保存与系统相反的模式后冷启动，核第一张业务界面、Canvas 和 HTML，再切回跟随。支持动态色时，分别切偏好和主屏壁纸，核可用、失败、空结果与关闭时的设置、浅深回落和显式覆盖。
- 在同一深浅档切换色板后再改变深浅，核普通组件、弹层、Switch 两态和自绘。调字号后核已打开及后开的消费者的字号、行高、字重、字距与浅深容器色。

来源支持：8 张卡 · 8 次迁移 · 7 个应用

## 来源（按需复核）

- [case-2c6857febfce92e5d5bc](../../../store/cases/case-2c6857febfce92e5d5bc/0de684fa8dfa58b7980ea4112552df78f4b747c3424b41d244d8715c38816ace.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`0de684fa8dfa58b7980ea4112552df78f4b747c3424b41d244d8715c38816ace`
- [case-33b4b9ce51ba471ee770](../../../store/cases/case-33b4b9ce51ba471ee770/871dbcf0ed85e10b3dc05afa0ae591d090cd53dc24ad85bc90d89cbb0d6affe5.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`871dbcf0ed85e10b3dc05afa0ae591d090cd53dc24ad85bc90d89cbb0d6affe5`
- [case-470d704a6ec794b4c3c9](../../../store/cases/case-470d704a6ec794b4c3c9/e7b22c984628feae31f593f0a2b3ecb03c60fc956620aa16dc545800bc3c3def.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`e7b22c984628feae31f593f0a2b3ecb03c60fc956620aa16dc545800bc3c3def`
- [case-4f288900adbe48a3c049](../../../store/cases/case-4f288900adbe48a3c049/0434e5347c274dc9fce97937df5f981efe9453e2ed5fde3f59c92d780c450085.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`0434e5347c274dc9fce97937df5f981efe9453e2ed5fde3f59c92d780c450085`
- [case-a45ab89c0b8c0037985c](../../../store/cases/case-a45ab89c0b8c0037985c/28cdc9abfe3236be86f2d872ee5848530d276c7ce78f4e7d91b4dd81477ff1ed.json) · 结论：diagnosis, recommendation:3
  卡片版本：`28cdc9abfe3236be86f2d872ee5848530d276c7ce78f4e7d91b4dd81477ff1ed`
- [case-cc22f6cc1041c8cc1129](../../../store/cases/case-cc22f6cc1041c8cc1129/ec6e60182fe19865967b7c173312ac2be6c4dbf45c87407c6da85b673b5778f3.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`ec6e60182fe19865967b7c173312ac2be6c4dbf45c87407c6da85b673b5778f3`
- [case-e1b1f9786e31a8d527cc](../../../store/cases/case-e1b1f9786e31a8d527cc/6698c0a41d8fb37c50b17d0fd1b124c9355c5b017e921353b28fbb208a63b460.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`6698c0a41d8fb37c50b17d0fd1b124c9355c5b017e921353b28fbb208a63b460`
- [case-e3c66b268d55aba1f3f6](../../../store/cases/case-e3c66b268d55aba1f3f6/41610101198ead0095cd963e02d83948c925b7512aa78004b6a36855eec2e4aa.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:6, recommendation:7, recommendation:9
  卡片版本：`41610101198ead0095cd963e02d83948c925b7512aa78004b6a36855eec2e4aa`
