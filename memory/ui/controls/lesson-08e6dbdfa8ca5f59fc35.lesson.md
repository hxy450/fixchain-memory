# 源矢量由 atEnd 或状态转场驱动时，用实际首末帧与源时序保留路径形变

ID：`lesson-08e6dbdfa8ca5f59fc35` · 版本：2

[本主题](index.md)

## 何时使用

源 AnimatedImageVector/rememberAnimatedVectorPainter 按 atEnd 播放，或 animated-selector 依状态切 transition。目标同名 SVG 只有首帧、静态图共用、SymbolGlyph 仅切换，或规格把端点切换作为全部验收。

## 适用情境

用于有状态的矢量图标。可以复用等效矢量资源、预生成具有相同表现的动画，或在兼容路径上自绘。

## 例外与边界

- 源调用确实只展示固定时刻的图形时，沿用经过核对的那一帧。已有目标资产或动画具备相同状态图和所需过渡时，复用其接线。

## 原因

底图、动画目标、时间轴与状态共同决定画面。仅切换图标会让已有两态之间的形变消失，甚至仍画错状态。

## 做法

1. 发现 SVG 只有首帧、符号只切两态或验收只覆盖终态时，沿 atEnd 或 transition 打开 animated-vector、target 和引用的 animator。记录图标分支及路径初末值或关键帧、持续时间、延迟、曲线、方向和可逆规则。
2. 按状态选择等价起点及终点图形，保留源另行选择非动画图标的分支。静态端点可用各自的路径资源，或在 API 11 起用相符的 SymbolGlyph，条件是图形和可见动作一致。
3. atEnd 为 false 时画源首帧，为 true 时画源末帧。状态改变且源要求形变时，同一状态驱动源时序和插值器。起止 pathData 命令与参数数量兼容时，逐段插值数字参数并用 Canvas Path2D 描画当前帧，正在播放又翻转时从当前播放位置向目标推进。
4. 源经过变换、颜色、剪裁或多目标关键帧时复用等效动画资源，或在对应时间轴上执行实际属性动画。源允许只显示端点时走状态分支。把静态资源覆盖帧和待补动画资产写清，已有相同状态与过渡的资产直接复用。

## 可选检查

- 分别进入初态、终态和返回初态，也触发源中不用这一动画图标的分支。确认完成态、运行态和可点击动作的含义都对。
- 核初始即处于末态、进行中改变 atEnd 的中间画面，以及从两端逆向后各自到达正确端点。

来源支持：2 张卡 · 2 次迁移 · 1 个应用

## 来源（按需复核）

- [case-730269321014e7e1d765](../../../store/cases/case-730269321014e7e1d765/d62d1ca408ead4c6087ee8493ffc6be944e20a88c5230ed7af8f16298d439621.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`d62d1ca408ead4c6087ee8493ffc6be944e20a88c5230ed7af8f16298d439621`
- [case-753b41488ff67ec1d068](../../../store/cases/case-753b41488ff67ec1d068/24570f598b1c5b1bdb181efddaac5a79a2aac2ad6e83f5f171a7107944d77842.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`24570f598b1c5b1bdb181efddaac5a79a2aac2ad6e83f5f171a7107944d77842`
