<!-- lesson-e1dc2da89cb1f6e62b92 · 由 lesson-a4e6bcfb28597691c028 那组卡重新归并 · 新建 -->

# Lazy 列表项有 animateItem 时，按稳定键兑现进退场和位置动画，在实际数据提交时执行 animateTo

## 何时使用

规格提取或界面实现时，源 Lazy 行、列或网格项目带 Modifier.animateItem()，目标用 ArkUI List/ListItem，增删或换位直接提交状态，或只给新增项加淡入。

## 适用情境

源动画分别管同一项从旧位置到新位置、项目出现及消失。前导块移除可改变其后各项的位置，持久化回推和本地提交都可能触发这次布局变化。

## 例外与边界

- 源端某个 spec 显式为 null 时，该出现、消失或位置分支直接变化，未挂 animateItem 的项目照它自身的源动画契约。
- 离开渲染区的惰性项目沿用虚拟列表的生命周期，本条按实际在场的节点和相邻条目验收。

## 原因

直接写状态会跳到新布局，若把关联键写成索引或拆成会重组的手工行数组，同一个逻辑项可能被复用给别项或重建，位置过渡失去前后对应关系。

## 做法

1. 源端有 Modifier.animateItem()，而目标项目提交跳变或只有进场时，把出现、消失、位置三个 spec 与源 item key 一起写入规格，并给 ArkUI 项绑定同一稳定实体键。
2. 在场项都启用了同一位置曲线时，把增删、重排或前导块显隐放进同一次 UIContext.animateTo 的状态提交。源先写持久化再回推时，等待成功，在回推真正改变界面的那次提交上启动过渡。
3. 位置 spec 混有 null 或曲线不同时，先按实体键保留旧坐标，提交新布局时按旧坐标减新坐标设置需要动画的项的 translate 初值，再用各自的 placementSpec 将 translate 动画到 0。placementSpec 为 null 的项直接用新坐标。
4. ListItem 的进退场分别按源 fadeInSpec 和 fadeOutSpec 配置，单边为 null 时由 asymmetric 给这一侧传 TransitionEffect.IDENTITY，两侧均为 null 时直接用 IDENTITY。Compose foundation 1.7.0、1.13.1 的 spec 省略时用 curves.springMotion(2 * Math.PI / Math.sqrt(400), 1)。
5. 目标以同一列表在单列和等宽多列间切换时，用 List.lanes(源列数)，各条目仍独立键控，原来有跨列布局的条目保持源跨列承载结构。

## 可选检查

- 用插入、移除前导块和同键换位分别核对实际数据提交及仍在场的项，写入失败分支验证前导块保持源状态。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Compose foundation 1.0.0、1.7.0、1.8.0、1.13.1；animation-core 1.0.0、1.8.1、1.13.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 例外与边界 / 做法第 1 步〕LazyItemScope 和 LazyGridItemScope 的 animateItem 使用项键关联出现淡入、消失淡出与位置变化；任一 spec 为 null 时关闭对应动画，位置变化也包括同一项因排列或对齐变化而移动。
- 〔原因 / 例外与边界 / 做法第 1 步〕ForEach 的唯一键标识组件，数据变化后新旧键相同的节点沿用，键消失的节点删除，新键才创建节点；用位置当键无法标识发生换位的实体。
- 〔原因 / 做法第 2、3 步〕UIContext.animateTo(value, event) 自 API 10 起给闭包内发生的状态更新添加过渡；布局的位置和尺寸是系统可动画属性，异步提交发生在闭包之外时并不属于这次更新。
- 〔做法第 4 步〕TransitionEffect.opacity 指定组件出现或消失端的透明度，asymmetric 可为两个方向各设一个效果；自 API 12 起 transition(effect) 可挂在项目组件，未另设 effect 动画参数时承接触发状态更新的 animateTo 参数；动画范围内增删节点而没配 transition 时默认淡入淡出，TransitionEffect.IDENTITY 可关闭默认效果。
- 〔做法第 3、4 步〕Compose foundation 1.7.0 与 1.13.1 的 Lazy 行列、网格项目在三个 animateItem spec 省略时均使用 stiffness=400、阻尼比=1 的默认弹簧，位置动画另带 IntOffset 的可见阈值。
- 〔做法第 3、4 步〕curves.springMotion 自 API 9 起用自然振动周期（秒）和无量纲阻尼比例定义曲线，连续改同一属性可继承速度；显式动画的 duration 不决定这种弹簧的时长。
- 〔做法第 5 步〕List.lanes 自 API 9 起接受数值列数或尺寸约束；轴为垂直时数值决定列数，轴为水平时决定行数，省略时为 1。
- 〔做法第 3 步〕translate 按给定的 x、y 位移改变组件绘制位置，组件原布局占位维持，平移量可以由动画从旧位置差过渡到 0。
