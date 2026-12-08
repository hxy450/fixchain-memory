<!-- lesson-b7bcbdc0da15d915703b · 由 lesson-605038b091e03c26c005 那组卡重新归并 · 新建 -->

# Compose Material3 Switch 的 thumbContent 明确提供滑块内容时，自绘同一滑块内的状态内容并保留开关交互

## 何时使用

迁移 M3 Switch 的 checked、enabled、onCheckedChange 与 thumbContent 时。

## 适用情境

源在 thumbContent 明确传入图标或其他内容，内容可能只在某态出现。目标用 Toggle({ type: ToggleType.Switch, isOn }) 和 switchStyle，依赖原生滑块自动绘制该内容。

## 例外与边界

- 源 thumbContent = null，或现有目标滑块已按所有源状态正确绘制内容时，保留现有承载。
- 源 onCheckedChange 为 null 时，由源已有的外层处理输入。没有外层输入时，自绘滑块只呈现状态。

## 原因

源内容槽主动把调用者提供的内容放在滑块中心并传入该态内容色，而原生 Toggle.Switch 的滑块外观属性面向几何和颜色。

## 做法

1. 看到源 Switch 的 thumbContent 实际传入内容、目标只写原生 Toggle.Switch 时，把该内容做成自绘滑块内部的节点，按 checked、enabled 及源侧条件控制资源和可见性。源仅在 checked 时画勾，就只在选中滑块里显示原勾选资源。
2. 使用同一 checked 值驱动滑块位置、轨道外观和内容，保留源的尺寸、可点击范围与禁用分支，图标尺寸按源传值，源使用 SwitchDefaults.IconSize 时写 16vp。颜色按选中、未选和禁用分支取源活动色板，在浅色和深色资源里各取对应值。
3. 只有源由开关自身接收输入且 enabled 时，自绘开关发出一次状态切换意图，由原状态所有者更新值。API 18 及以上给自绘交互容器设置 accessibilityRole(AccessibilityRoleType.SWITCH)，API 13 及以上将 accessibilityChecked 绑定到同一 checked。

## 可选检查

- 分别触发选中、取消与禁用，确认内容和滑块一起变化，且无双重状态通知。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Compose Material3 1.0.0、1.4.0-alpha17、1.5.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 例外与边界 / 做法第 1、2、3 步〕Material3 Switch(checked, onCheckedChange, modifier, thumbContent, enabled, colors, interactionSource) 在滑块中心渲染非空 thumbContent，传入由 enabled、checked 决定的内容色。SwitchDefaults.IconSize 为 16dp。onCheckedChange = null 时 Switch 自身不装 toggleable 输入，外层仍可驱动 checked。
- 〔标题 / 适用情境 / 原因 / 做法第 1 步〕Toggle(options: ToggleOptions): ToggleAttribute 自 API 8 支持 ToggleType.Switch。该类型无可挂载滑块子组件，API 12 的 ToggleAttribute.switchStyle(value: SwitchStyle): ToggleAttribute 仅设滑块和轨道的半径及颜色，contentModifier 定制的是整个 Toggle 内容区。
- 〔做法第 3 步〕CommonMethod.accessibilityChecked(isCheck: boolean): T 自 API 13 提供读屏的选中状态，CommonMethod.accessibilityRole(role: AccessibilityRoleType): T 自 API 18 可用 AccessibilityRoleType.SWITCH 指定开关角色。
