# Compose DropdownMenu、cascade 级联菜单与居中 Popup 菜单按源形态还原：锚定或居中、无变暗遮罩、子菜单在同一菜单内原地切层

## 何时使用

规格映射与界面实现阶段，为 Compose 下拉菜单、级联子菜单、居中操作菜单与偏好行的下拉菜单确定弹出形态时

## 适用情境

源端用 Material3 DropdownMenu、me.saket.cascade CascadeDropdownMenu、基于 Popup 的居中级联菜单或 compose-preference 的 DROPDOWN_MENU：菜单放在触发按钮所在 Box 内锚定弹出或屏幕居中弹出，不带变暗遮罩，点外与返回关闭，带 children 的项在同一菜单内切换到子层并有返回 Header；目标用 bindMenu 或自绘层。也包括菜单里有 enabled=false 的项（只展示当前状态，点了状态不变、菜单也不收起），可用项在点击处理里切换后显式收起菜单。

## 原因

把它们写成灰遮罩自绘浮层、固定 top/right 面板、并排多列或平铺列表，会同时改变锚点、遮罩、关闭方式与层级切换；“ArkUI 不支持级联”的未验证判断和“形态差异由视觉断言容忍”的规格条款会放行这些偏离，后写的页面再把首个浮层当作项目先例复制。

## 做法

1. 规格把弹出形态写成可验收契约：锚点（菜单顶接触发按钮底，起点或末端对齐）、无遮罩、点外与返回关闭、每项点击后菜单收不收起（enabled=false 的项点了不收起，可用项按源端处理收起）、children 原地切层并带返回 Header；居中级联写全屏透明层与宽度规则。不以“视觉断言容忍”放行锚点或遮罩差异；写“不支持级联/子菜单”前先查组件文档或做最小验证。
2. 实现优先用 bindMenu 锚定到触发按钮；必须自绘点外关闭层时保持透明，面板跟随各自锚点；偏好行的 DROPDOWN_MENU 锚在该行上弹出，不改成行内展开列表。
3. cascade 子菜单在同一容器内原地替换当前层（前进、返回与 Header），不并排多列，也不把 children 平铺成同级项。
4. 用 bindMenu 自定义内容时，轻点自定义内容会关闭菜单（来源修复期设备实测），源端点了不收起的位置都要拦住：级联的子菜单入口与 Header 上截断触摸冒泡（如 onTouch 中 stopPropagation），点击手势照常响应；菜单里有 enabled=false 的禁用项时，改用受显隐状态控制、锚在触发按钮上的页内透明覆盖层，禁用行用空点击处理消费触摸并保持灰显与当前勾选，可用项切换后显式收起，点外关闭照旧。
5. 复用工程已有菜单写法前，对照本页 Android 源的菜单组件类型与遮罩、锚点语义，与源码不一致的先例不复制。

来源支持：3 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 androidx.compose.material3:material3 1.0.0、androidx.compose.material3:material3-android 1.5.0-rc01 源码包（AndroidMenu、Menu、MenuDefaults），返工另读 material3-android 1.4.0、1.5.0-alpha20、1.5.0-alpha21、1.5.0 源码包（Menu、AndroidMenu）；androidx.compose.ui:ui-android 1.12.0 源码包（AndroidPopup：PopupProperties、PopupLayout）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1、2 步〕bindMenu 的菜单选项（ContextMenuOptions）没写 placement 时取 Placement.BottomLeft
- 〔做法第 1、2 步〕ContextMenuOptions.mask（API 20 起）没写时：有预览时为 true，否则为 false，即普通 bindMenu 菜单默认不带遮罩
- 〔做法第 1、3 步〕MenuItemOptions.builder 用于创建子菜单；Menu 的 subMenuExpandingMode 没写时为 SIDE_EXPAND（子菜单在同一平面侧边展开），EMBEDDED_EXPAND 嵌在主菜单内展开，STACK_EXPAND 浮在主菜单上方展开（API 12 起）
- 〔做法第 4 步〕bindMenu 以自定义 builder 作菜单内容时，轻点菜单里的自定义内容会关闭菜单
- 〔适用情境 / 做法第 4 步〕bindMenu（bindMenu(content, options?) 首段 @since 7，bindMenu(isShow, content, options?) 首段 @since 11）、bindContextMenu（bindContextMenu(content, responseType, options?) 首段 @since 8，bindContextMenu(isShown, content, options?) 首段 @since 12）弹出的菜单在窗口大小变化和点击菜单内容区时自动隐藏（文档「菜单控制」开头的说明）；这条说明没有区分 Array<MenuElement> 和 CustomBuilder 两种菜单内容，也没有区分由状态变量控制显隐的 bindMenu(isShow, …) 重载
- 〔做法第 4 步〕bindMenu(isShow: boolean, content: Array<MenuElement> | CustomBuilder, options?: MenuOptions): T（首段 @since 11）由状态变量控制显隐：true 弹出、false 关闭，默认 false；菜单要等页面全部构建完才能展示，不能在页面构建中设为 true，否则显示位置和形状出错；API 18 起 isShow 支持 !! 双向绑定
- 〔做法第 4 步〕enabled(value: boolean): T（首段 @since 7）设为 false 的组件不可交互、不响应交互操作；它和它的子组件不发起触摸测试，按下时直接回到父组件继续触摸测试；enabled 只在按下时生效，交互过程中再改不生效
- 〔做法第 4 步〕onTouch(event: (event: TouchEvent) => void): T（首段 @since 7）的触摸事件默认冒泡，会被多个组件消费；TouchEvent 的 stopPropagation: () => void（首段 @since 7）阻塞事件冒泡
- 〔适用情境 / 做法第 4 步〕bindMenu 以自定义 builder 作菜单内容、某一行里的 Checkbox 设了 enabled(false) 并给行降了透明度时，在设备上轻点这一行，菜单关闭：点之前布局转储可见全部菜单项，点之后菜单项归零，重新打开后这一行仍灰显、勾选不变
- 〔适用情境〕Material3 的 DropdownMenu(expanded, onDismissRequest, …) 只在 expanded 为 true 或退场动画还没走完时显示 Popup，显隐由调用方的 expanded 决定（material3 1.0.0、material3-android 1.5.0-rc01 相同）；返回键和菜单外按下只调用传进来的 onDismissRequest，组件自己不改 expanded；调用处不传 properties 时用 PopupProperties(focusable = true)，compose ui 1.12.0 的 PopupProperties 构造时不传 dismissOnBackPress、dismissOnClickOutside 的，两者都是 true
- 〔适用情境〕Material3 的 DropdownMenuItem 被点时只调用调用方传入的 onClick，组件自己不收起菜单：material3 1.0.0 与 material3-android 1.4.0、1.5.0-rc01、1.5.0 的 DropdownMenuItem(text, onClick, …) 内容行都只挂 clickable(enabled = enabled, onClick = onClick, …)；1.5.0-rc01、1.5.0 另有 Material3 Expressive 的 DropdownMenuItem(onClick, text, shape, …)、CheckableDropdownMenuItem(checked, onCheckedChange, …)、SelectableDropdownMenuItem(selected, onClick, …)（1.4.0 没有这几种；同名带 checked、selected 参数的 DropdownMenuItem 在这两版里已隐藏废弃、由 Checkable、Selectable 两种替代，1.5.0-alpha20 里还能直接调用），都交给 Surface(selected, onClick)，同样只回调（Checkable 的回调传 !checked）；enabled = false 时不调用 onClick
