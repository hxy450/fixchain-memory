# 转写 Compose 可点击行与卡片时一并落实无障碍语义：role 写 accessibilityRole、enabled 写 .enabled()，整卡合并朗读、卡内独立按钮单独成节点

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 androidx.compose.material3:material3 1.0.0、1.0.1、1.1.0、1.1.2，androidx.compose.material3:material3-android 1.2.0、1.3.0、1.4.0、1.5.0-rc01、1.5.0 源码包（IconButton、Surface）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1 步〕enabled(false) 时组件不响应点击操作
- 〔做法第 2 步〕accessibilityGroup 默认 false；设为 true 时组件和它的全部子组件被当成一个可选单元，读屏不再分别聚焦其中的子组件（含子组件里的按钮）
- 〔做法第 2 步〕accessibilityLevel 默认 "auto"（由无障碍分组服务和 ArkUI 决定能否被识别）；"no" 让该组件不被无障碍服务识别，"no-hide-descendants" 让组件和子组件都不被识别
- 〔做法第 2 步〕组件同时有文本内容和 accessibilityText 时，读屏只读 accessibilityText
- 〔适用情境 / 做法第 1 步〕Material3 的 IconButton 在 material3 1.0.0 到 1.5.0 都把按钮角色写死在组件内部：内部 Box 的 clickable 带 role = Role.Button（1.0.0、1.0.1、1.1.0、1.1.2、1.2.0、1.3.0、1.4.0、1.5.0-rc01、1.5.0 的源码相同），IconButton 没有 role 参数，调用处看不到这个角色；IconToggleButton 同样在内部的 toggleable 上写死 role = Role.Checkbox
- 〔适用情境 / 做法第 1 步〕Material3 的 FilledIconButton、FilledTonalIconButton、OutlinedIconButton 也在组件内部带按钮角色：material3 1.1.0 起（1.1.0 到 1.5.0 核过）由各自交给 Surface(onClick) 的 modifier.semantics { role = Role.Button } 带上；1.0.0、1.0.1 没有这个 semantics，角色来自当时 Surface(onClick) 内 clickable 自带的 role = Role.Button（1.1.0 起 Surface(onClick) 自己不设角色）。FilledIconToggleButton、FilledTonalIconToggleButton、OutlinedIconToggleButton 在 1.0.0 到 1.5.0 都用 modifier.semantics { role = Role.Checkbox }，1.0.0、1.0.1 里它们所用的 Surface(checked) 的 toggleable 另外还带 role = Role.Switch
- 〔做法第 1 步〕accessibilityRole(role: AccessibilityRoleType): T（首段 @since 18）设置屏幕朗读播报的组件类型，用来控制无障碍模式下组件的朗读方式和朗读内容；AccessibilityRoleType 是声明在 component/common.d.ts 里的枚举（首段 @since 18，文档示例不导入直接用），BUTTON = 5（按钮）、SWITCH = 103（开关）、TOGGLER = 118（状态组件）
- 〔做法第 1 步〕accessibilityChecked(isCheck: boolean): T（首段 @since 13）维护无障碍节点的勾选状态（多选模式），只影响屏幕朗读场景下的状态播报；不设时为 undefined，由组件自行确定（如 Toggle 取自己的 isOn）；设成 true 或 false 后组件的 checkable 被置为 true；同一组件不能再用 accessibilitySelected（单选模式，首段 @since 13）设 true 或 false，两种模式并存时屏幕朗读无法正确识别选中状态；文档把开关、复选框这类二态组件归到 accessibilityChecked
- 〔做法第 1 步〕accessibilityStateDescription(description: string | Resource | undefined): T（首段 @since 23）设置组件的状态播报文本，屏幕朗读时优先播报它；文本超过 1000 字符时只播报前 1000 字符；传 undefined 时按空串处理
- 〔做法第 1、2 步〕accessibilityGroup(isGroup: boolean, accessibilityOptions: AccessibilityOptions): T（首段 @since 14；只传一个布尔值的重载 accessibilityGroup(value: boolean): T 首段 @since 10）：AccessibilityOptions 的 stateControllerRoleType、stateControllerId（首段 @since 23）让分组内第一个该类型或该 id 的子组件接管整组的无障碍状态和状态播报，actionControllerRoleType、actionControllerId（首段 @since 23）让它接管整组的无障碍操作（文档写的是用它的点击事件）；文档示例把 Text 加 Toggle(ToggleType.Switch) 的整行设为 accessibilityGroup(true, { stateControllerRoleType: AccessibilityRoleType.TOGGLER, actionControllerRoleType: AccessibilityRoleType.TOGGLER })。分组里的子组件 accessibilityLevel 设为 "yes" 时不受分组约束，满足屏幕朗读其他规则时仍可聚焦
