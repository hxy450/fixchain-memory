<!-- lesson-e5f0b5fba3ad24fa8012 · 由 lesson-a2f6a4ae9a72be740de6 那组卡重新归并 · 新建 -->

# Compose 显隐、内容尺寸与列表换位显式带动画时，分别驱动容器尺寸、内容过渡和条目位置

## 何时使用

实现 AnimatedVisibility、AnimatedContent、animateContentSize 或 Lazy 列表 animateItem 对应的 ArkUI 节点时

## 适用情境

源端展开和收起会改变实际占位，有时同时滑动、裁切或更换内容。目标直接切字符串、只写 Opacity，或虽然有稳定的列表键却没有换位动画。

## 例外与边界

- 源只要求 alpha 时直接保留淡入淡出。源明确关闭某个子效果时只实现剩余效果。源直接切换状态且无动画时沿用同步更新。

## 原因

透明度、位置变化和布局占位是不同的驱动量。组件直接梳理成 if/else 或只加透明度时，旧内容、布局恢复与列表重排会瞬间结束。

## 做法

1. 看到源端显式 expand/shrink、SizeTransform、animateContentSize 或 animateItem，先按调用点拆出可见过渡、实际尺寸与位移。取相应的目标高度或宽度、方向、曲线及裁剪属性，分支按源组合。
2. AnimatedVisibility 的 expand/shrink 保持内容挂载到退出动画结束，用 animateTo 驱动包裹容器从旧尺寸到新尺寸，只将源 lambda 的内容放入，按源端 clip 决定包裹裁切。先用与最终布局同宽的未钳制子内容取得目标尺寸。
3. AnimatedContent 滑动替换时按源 content key 分开旧新内容，旧内容退场完成才释放，绑定各自的 translate 与透明度，按需使用 TransitionEffect.asymmetric。SizeTransform 或独立 animateContentSize 对外层尺寸另做动画。SizeTransform(clip=false) 保留动画中的溢出，外层另有裁切时按其自身契约。
4. animateItem 的换位使用稳定键与变更前后的坐标。更新目标列表后把存活项从旧位置相对新位置的位移补偿动画到零。源启用新增淡入、删除淡出时各自接到对应节点。保留验收实际消费点，避免只定义参数。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Compose animation-android 1.5.0、1.10.3、1.12.0、1.13.1 及 foundation-android 1.5.0、1.10.3、1.13.1（Google Maven 源码包）。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 2 步〕Compose expandVertically、shrinkVertically 分别从指定初始高度、向指定目标高度改变可见边界，clip 参数控制是否裁剪超出该边界的内容。
- 〔适用情境 / 做法第 3 步〕Compose AnimatedContent 的 ContentTransform 分别描述新内容进入、旧内容退出与 SizeTransform。SizeTransform 的 clip=false 允许内容越出正在动画的尺寸。独立 Modifier.animateContentSize 先 clipToBounds，并在子内容测得尺寸变化时动画其占位。
- 〔做法第 4 步〕在带 animateItem 的 Compose LazyItemScope 版本中，animateItem 分开接收 fadeInSpec、placementSpec 和 fadeOutSpec。稳定的 item key 标识换位前后同一项，任意动画参数为 null 时关闭对应子效果。核过有 1.10.3 和 1.13.1，1.5.0 中对应接口是 animateItemPlacement。
- 〔做法第 2、3、4 步〕UIContext.animateTo 自 API 10 起按闭包改变的状态形成动画，布局位置和大小可作为属性动画。TransitionEffect.asymmetric 自 API 10 起允许对入场和退场分别指定效果。
