<!-- lesson-05dc4eb9548bf3fef6ae · 由 lesson-a2f6a4ae9a72be740de6 那组卡重新归并 · 改写库里的 lesson-05dc4eb9548bf3fef6ae -->

# 源气泡整体着色或用比例定位箭头时，bindPopup 配置气泡外壳并按实际边长算箭头

## 何时使用

把带箭头的自定义气泡迁为 bindPopup，源端设置整个气泡色或按气泡边长计算箭头位置时

## 适用情境

源气泡的背景色包含箭头，同时可能用布局方向、按钮状态算箭头比例。目标已有 builder，但只给内容加背景，或直接把比例、锚点宽度、展开条件写进 arrowOffset。

## 例外与边界

- 气泡已使用实际边长的 vp 偏移且保留整泡外观时沿用。源端只更改内容底色时，把颜色留在内容。
- 要用具体方向定位而 arrowPointPosition 已设定时，先解除它与 arrowOffset 的互斥。目标 API 低于 9 或气泡避边重排使箭头必须精确指向另一处时，按实际边界自绘气泡几何。

## 原因

气泡外壳与 builder 是两层。源比例描述箭头在气泡边上的位置，目标消费从边起算的长度，布尔分支写反时箭头会指错入口。

## 做法

1. 源端整泡着色时，用 bindPopup 的 CustomPopupOptions.popupColor 承接同一主题色资源。API 11 起通过 radius 承接源圆角，源端实色无模糊时设 backgroundBlurStyle: BlurStyle.NONE，源有模糊时按源分支选样式。低版本需精确匹配整泡圆角时按气泡及箭头几何自绘。
2. 源端用气泡边长的比例定位且目标相同边可用时，保留源公式的括号，列出布局方向和状态的真值表。箭头在上下边时用实际气泡宽度乘比例，在左右边时用气泡高度乘比例。API 9 起将结果以 vp 写进 arrowOffset，并保持 arrowPointPosition 未设置。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 不涉及。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕CustomPopupOptions.popupColor 作用于气泡。应用未指定气泡色与背景模糊时，文档记 API 10 的默认色为 #4d4d4d，API 11 起为透明加 COMPONENT_ULTRA_THICK。API 11 起 backgroundBlurStyle 取 BlurStyle.NONE 时取消气泡模糊。
- 〔做法第 1 步〕API 11 起 CustomPopupOptions 可用 radius 指定气泡圆角，未设置时为 20vp。
- 〔例外与边界 / 做法第 2 步〕CustomPopupOptions 和 PopupOptions 的 arrowOffset 自 API 9 起接受 vp 长度，箭头在上下边时从左侧量起，在左右边时从上方量起。arrowPointPosition 有值时偏移项失效，屏缘会触发气泡自动偏移。
