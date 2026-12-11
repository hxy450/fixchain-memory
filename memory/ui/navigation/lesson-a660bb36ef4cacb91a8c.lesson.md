# 源工具栏标题占整栏中心且末端动作独立时，在实际页面壳里分层绘制标题、动作和返回

ID：`lesson-a660bb36ef4cacb91a8c` · 版本：1

[本主题](index.md)

## 何时使用

源自绘工具栏没有返回按钮，标题或图文组相对整栏居中，末端另有动作。目标 NavDestination 的 title 或 menus 自定义槽空白、额外显示返回键，或页内头部用 Row 剩余宽度把中心推偏时使用。

## 适用情境

用于 Navigation 的 NavDestination 和独立模态已有的头部。源普通 Ionic iOS IonTitle 配 slot=end 时，整栏中心和末端动作分属两层。按原控件和已定交互决定返回与折叠。

## 例外与边界

- 原生栏已呈现源标题、返回与菜单布局时沿用。源确有大标题折叠或工具栏有随滚动的行为时，按实际滚动触发保留。
- 源没有视觉返回按钮且系统返回仍工作时，继续保留原系统返回路径。

## 原因

系统标题、菜单和返回各占自己的槽。只在扣过末端动作的剩余宽里居中也会偏离整栏。标题和菜单没有显示及命中区域时，栏里可能只剩一个源端没有的返回键。

## 做法

1. 源常规标题相对整栏居中且末端动作独立时，如果系统槽使标题偏移、多出返回或运行期槽内容为空，在 NavDestination 用 hideTitleBar(true)，将头部移到页内。模态已有自绘头部时直接在其内容壳改。仅需隐藏返回按钮且其余系统栏等效时，API 15 起用 hideBackButton(true)。
2. 头部用满宽 Stack，让图文标题组居中，末端独立 Row 按源逻辑末端对齐。动作保留原图标、顺序、触点和回调，标题约束在源预留的对称区间。源实际有栏内返回时增加对应按钮。
3. 固定常显头部时，正文滚动容器在栏下独立占余高。已铺进状态栏且祖先未消费顶部余量时，把实时剩余避让加到栏外容器，保持原栏高和源安全区内距。

## 可选检查

- 对自定义 title/menus 或迁入页内的同一组内容，核标题、动作节点的实际尺寸和相对位置，再逐个触发动作并核系统返回。

来源支持：3 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-4de74b9529eed506c432](../../../store/cases/case-4de74b9529eed506c432/4b48fe662c5ea09224200cf9e6de7d2d550e51354bbc9f23c780929846715677.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`4b48fe662c5ea09224200cf9e6de7d2d550e51354bbc9f23c780929846715677`
- [case-5955d25895cbd250bbde](../../../store/cases/case-5955d25895cbd250bbde/25acd8060255f5f297783bb9533b93b6427af9d5ed8aa1e607b591fd47e48bb2.json) · 结论：diagnosis
  卡片版本：`25acd8060255f5f297783bb9533b93b6427af9d5ed8aa1e607b591fd47e48bb2`
- [case-acd91ce1ab3d2798a4fa](../../../store/cases/case-acd91ce1ab3d2798a4fa/3260a2a153413f9044fb46e46dc9655752f2b6079ba163f506ea83ac5a70677a.json) · 结论：diagnosis, recommendation:4
  卡片版本：`3260a2a153413f9044fb46e46dc9655752f2b6079ba163f506ea83ac5a70677a`
