<!-- lesson-6e11c6b798ade201aee4 · 由 lesson-605038b091e03c26c005 那组卡重新归并 · 新建 -->

# Compose 惰性列表项显式调用 animateItem 时，按稳定键保留插入、移除和位置动画，持久化回推时在回推处过渡

## 何时使用

规格或界面实现阶段，把有条目动画与稳定身份的 Compose 惰性列表转成 ArkUI 条目与可观察数据源。

## 适用情境

源 LazyRow 或 LazyColumn 的单项写 Modifier.animateItem，数据变化会增删或挪动项。目标静态增删、按位置编号重建或用整行分块模拟多列，导致单项的进入、退出或兄弟位移消失。

## 例外与边界

- 源端相应 spec 明确为 null 时，只关闭相应的出现、位置或消失动画，另外分支照源保留。
- 源端没有稳定的业务项标识时先按源身份确定条目对应关系，避免以变化后的下标把不同实体认成同一项。

## 原因

源动画绑定的是条目身份和各次布局的位置变化。无转场的直接渲染只呈现终态，提前隐藏会把真实条目变化移出动画事务。

## 做法

1. 源 LazyRow 或 LazyColumn 的条目使用 animateItem 且目标仅直接赋值增删或换序时，用源稳定键绑定 ForEach 的 ListItem，并把出现、消失和位置变化分别接上。
2. 进出淡化参数相同时给 ListItem 配 TransitionEffect.OPACITY，并沿用源动画参数。只有一端淡化或两端参数不同时，用 TransitionEffect.asymmetric 分别配置，禁用的一端用 TransitionEffect.opacity(1)。
3. 启用 placement 时，用页面 UIContext.animateTo 包住同步可观察数据增删或重排，保留存续条目的键。组件在 API 11 起可用 getUIContext() 取得上下文。
4. 源点击先持久化再等状态回推移除时，先完成同一写入，再在收到回推后把更新列表或移除条件的同步赋值放进 animateTo，采用源端启用的转场参数。
5. 源是等宽列数分支且每条独立动画时，垂直 List 用 lanes(当前列数) 布局，ForEach 仍以单条业务项为 ListItem，使列数切换和删除前后按同一身份复用。

## 可选检查

- 核对增、删、重排各一次，确认被移除的项退出，兄弟位置过渡，并确认持久化尚未完成时提示项仍在。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Compose Foundation 1.0.0、1.8.1、1.13.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 例外与边界 / 做法第 1、2 步〕LazyItemScope 的 Modifier.animateItem(fadeInSpec, placementSpec, fadeOutSpec) 分别控制出现、布局位置变化、消失。未设三项时为 Spring.StiffnessMediumLow 弹簧，显式传 null 关闭对应一项，列表 item 的稳定 key 用于跨布局匹配条目。
- 〔做法第 1、5 步〕ArkUI ForEach 在键值不变时按键保留实例，键改变时创建新组件。垂直 List 的 ListAttribute.lanes(value: number | LengthConstrain, gutter?: Dimension): ListAttribute 自 API 9 可配置列数，gutter 自 API 10 生效，API 22 重载还接收 ItemFillPolicy。
- 〔做法第 2 步〕CommonMethod.transition(value: TransitionOptions | TransitionEffect): T 自 API 7 提供组件转场，TransitionEffect 自 API 10 可用。TransitionEffect.OPACITY 对应从透明出现及消失至透明，static asymmetric(appear: TransitionEffect, disappear: TransitionEffect): TransitionEffect<"asymmetric"> 分别指定两端。TransitionEffect.opacity(alpha: number): TransitionEffect<"opacity"> 自 API 10 可用，alpha 为 1 时无透明度转场。if 与 ForEach 的插入、删除可以触发这些转场。
- 〔做法第 3、4 步〕ArkUI Stage 的 UIContext.animateTo(value: AnimateParam, event: () => void): void 自 API 10 生效，组件的 BaseCustomComponent.getUIContext(): UIContext 自 API 11 可取当前上下文。该接口为同步闭包里的状态变化插入动画。在未创建组件的 aboutToAppear 或即将销毁的 aboutToDisappear 中无法依赖现有组件布局，V2 局部状态场景另有文档限制。
