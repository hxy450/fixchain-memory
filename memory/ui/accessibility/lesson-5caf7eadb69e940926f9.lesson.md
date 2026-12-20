# 转写 Compose 可点击行与卡片时一并落实无障碍语义：role 写 accessibilityRole、enabled 写 .enabled()，整卡合并朗读、卡内独立按钮单独成节点

ID：`lesson-5caf7eadb69e940926f9` · 版本：4

[本主题](index.md)

## 何时使用

界面实现阶段，把 Compose 可点击行、卡片与图标按钮的 clickable/combinedClickable 修饰转写为 ArkUI 点击、长按与无障碍属性时；规格提取阶段为这类组件写验收条目时

## 适用情境

源端用 clickable 或 combinedClickable(enabled = 条件, role = Role.Button, onLongClick = …) 让整行或整卡可点（常经共享的行背景组件），卡内另有 IconButton 等独立关闭或动作按钮；目标准备用 onClick、LongPressGesture 实现，规格或验收条目只写了结构、样式与回调。 只转写源修饰实际给出的语义参数：源端 clickable 没写 role（role 默认为空）时不补 BUTTON 角色（Material3 IconButton 在组件内部带 Role.Button，不属此列），没写 enabled 条件时不臆造可用条件。

## 原因

ArkUI 的 onClick 与手势只承载事件，不会像 Compose clickable 那样带出按钮角色、禁用态与子内容合并；只转写回调时，读屏听不到“按钮”，不可操作时仍报可激活，整卡被拆成多段文字，卡内关闭键也没有角色。规格未写这些语义时，源 Modifier 仍足以推出。

## 做法

1. 逐项转写源修饰的语义参数：role = Role.Button 写 .accessibilityRole(AccessibilityRoleType.BUTTON)（Material3 IconButton 的 Role.Button 写在组件内部，调用处看不到；用通用容器替换 IconButton 时同样在承载点击的容器上写 BUTTON，与它的 accessibilityText 并列）；源端在可点击整行的合并语义里声明 Role.Switch、按 checked 给出 stateDescription（尾部开关常清空自身语义）时，在这一行写 .accessibilityRole(AccessibilityRoleType.SWITCH) 和 .accessibilityChecked(驱动可见开关的同一个布尔值)（accessibilityRole 自 API 18 起，accessibilityChecked 自 API 13 起；目标 API 低于 18 时没有 accessibilityRole，这一行写不出开关角色，只写 accessibilityChecked，并在报告里写明缺这一项；目标 API 低于 13 时 accessibilityChecked 也没有，两项都写不出，在报告里写明缺这两项）；源端的 stateDescription 是按 checked 取的自定义开、关文案时，目标 API 23 起在这一行再写 .accessibilityStateDescription(按同一个布尔值取的同一对文案)（屏幕朗读优先播报这段状态文本；目标 API 低于 23 时没有这个接口，不写）；enabled 条件原样写 .enabled(条件)，点击与长按共用这一可用态（源端常写成“onClick 或 onLongClick 存在即可用”）。
2. 整卡可点、子文本在源端合并为一个朗读节点时，让容器成为单一节点：容器内没有独立动作时可用 .accessibilityGroup(true)；容器内还有关闭等独立按钮时，accessibilityGroup(true) 会把子组件一并并入，改为给容器设由同一资源文本组成的合并 accessibilityText，子 Text 设 .accessibilityLevel('no')，独立按钮保留自身节点、BUTTON 角色与源端的无障碍文本。
3. 规格提取写组件验收条目时，把源端的角色、可用条件、合并与独立朗读关系写进条目，不只写结构、样式与回调。

来源支持：6 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-237e07d56a0796a1a8ba](../../../store/cases/case-237e07d56a0796a1a8ba/bc36ce473fb286d9fca63daf36f85c0273c0dce0e6b2c1ff1d61a2110a69b791.json) · 结论：diagnosis, recommendation:1
  卡片版本：`bc36ce473fb286d9fca63daf36f85c0273c0dce0e6b2c1ff1d61a2110a69b791`
- [case-387b709e639f4dea8dce](../../../store/cases/case-387b709e639f4dea8dce/4a8c8d982bb7df159ffbe9087a8b9ba6d878a1f3f59e5361074a7de782f90472.json) · 结论：diagnosis, recommendation:1
  卡片版本：`4a8c8d982bb7df159ffbe9087a8b9ba6d878a1f3f59e5361074a7de782f90472`
- [case-66fa9addee50323298be](../../../store/cases/case-66fa9addee50323298be/bb3a4a84a7709e49541dd96ba34f0288f30ba360215a133537583d64c6c61035.json) · 结论：diagnosis, recommendation:1
  卡片版本：`bb3a4a84a7709e49541dd96ba34f0288f30ba360215a133537583d64c6c61035`
- [case-8dd5c1f1f269d142cc22](../../../store/cases/case-8dd5c1f1f269d142cc22/2b14510cd580c3dae491f2c27cf06ea340632680c0f93d1e7d81091e868e8352.json) · 结论：diagnosis, recommendation:1, recommendation:5
  卡片版本：`2b14510cd580c3dae491f2c27cf06ea340632680c0f93d1e7d81091e868e8352`
- [case-d5e7291ea6504510cad6](../../../store/cases/case-d5e7291ea6504510cad6/66e165f1fdf6a99ff410f199c271357e0dbf89ebfa50e36b02c3c75ec7d647e8.json) · 结论：diagnosis, recommendation:1
  卡片版本：`66e165f1fdf6a99ff410f199c271357e0dbf89ebfa50e36b02c3c75ec7d647e8`
- [case-dd0c43a94869547a6a7d](../../../store/cases/case-dd0c43a94869547a6a7d/9b8757cdfbb680fe67c2cf4e184a16fada96df37db7afe68bff4ddf0af1c28f4.json) · 结论：diagnosis, recommendation:1
  卡片版本：`9b8757cdfbb680fe67c2cf4e184a16fada96df37db7afe68bff4ddf0af1c28f4`
