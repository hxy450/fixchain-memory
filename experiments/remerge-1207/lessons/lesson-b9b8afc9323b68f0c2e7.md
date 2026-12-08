<!-- lesson-b9b8afc9323b68f0c2e7 · 由 lesson-605038b091e03c26c005 那组卡重新归并 · 新建 -->

# Compose clickable、combinedClickable 或可点击 Material3 Card 有按压指示时，ArkUI 自绘点击容器配 pressed 与 normal

## 何时使用

把 Compose 的自定义可点击行、卡片迁成 ArkUI 的 Row、Column、Stack 等自绘点击节点时。

## 适用情境

源 clickable 或 combinedClickable 有生效的 Indication，或用了带 onClick 的 Material3 Card，目标只在普通布局节点上挂 onClick，按住时没有源反馈。

## 例外与边界

- 显式 indication = null、源关闭 ripple 配置，或目标控件已提供一致的反馈时，保持该配置。
- 源反馈要求从触点扩散或绘制出目标节点边界时，按源明示的几何和时序实现，整面色层只能覆盖固定边界的按压反馈。

## 原因

Compose 的点击修饰符有按压事件和指示器两层行为，目标普通容器的点击事件绑定只完成回调。

## 做法

1. 源有按压指示而目标普通点击节点只写 onClick 时，把按压态加到同一个实际点击且有边界的行或卡上。源的内层可独立点击时，按源命中区让各节点独立呈现。
2. 固定边界的反馈在自定义组件里的目标容器写成对的 stateStyles，normal 恢复原底色，pressed 写源按压色层合成后的背景。用点号开头的内联属性调用或 @Styles 引用，并保持原文字和图标不整体降透明。
3. 把色层的颜色、透明度与边界取自生效源 Indication 或项目明确的按压样式，浅色和深色各用自己的生效主题资源。需要触点扩散时用源触点和裁切边界绘制。

## 可选检查

- 验证按住、移出或取消、松手的颜色恢复，以及行内独立按钮的按压范围。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Compose Foundation 1.0.0、1.8.1、1.13.1，Material3 1.0.0、1.4.0-alpha17、1.5.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 例外与边界 / 做法第 1 步〕Foundation clickable 和 combinedClickable 的简式重载使用 LocalIndication.current，显式指示器重载传 indication = null 时不画按压指示。Material3 MaterialTheme 未另设环境指示器时提供 ripple。
- 〔标题 / 适用情境 / 原因 / 做法第 1、3 步〕Material3 Card、ElevatedCard 与 OutlinedCard 的 onClick 重载使用可点击 Surface，Surface 设置 ripple 指示并按自身形状裁切。只有内容的 Card 重载不创建同一点击绑定，自定义 ripple 配置可以禁用或覆盖指示。
- 〔原因 / 做法第 1 步〕普通 ArkUI 容器的 CommonMethod.onClick(event: (event: ClickEvent) => void): T 自 API 7 绑定点击回调。API 12 的重载 onClick(event: Callback<ClickEvent>, distanceThreshold: number): T 额外接收点击移动阈值，按压外观由独立样式控制。
- 〔做法第 2 步〕CommonMethod.stateStyles(value: StateStyles): T 自 API 8 支持 normal 和 pressed 等通用属性状态，支持内联属性块和 @Styles 方法引用。直接写在没有独立刷新父节点的 Builder 中时，多态样式应由 Builder 中的独立自定义组件承载。
