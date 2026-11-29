# 把系统上下文菜单加二级确认改成自绘浮层时，菜单可见状态与待确认实体 ID 分开存，打开确认前收起菜单，各退出路径复位同一组状态

## 何时使用

界面实现阶段，把 Android 系统上下文菜单（registerForContextMenu/openContextMenu）及其二级确认对话框改写为 ArkUI 自绘菜单与确认浮层，并设计浮层状态与退出路径时

## 适用情境

源端点选系统菜单项后菜单自动关闭，删除等危险项再弹 AlertDialog 确认，所选实体 ID 另存字段；目标用一个可空状态同时决定菜单浮层可见并携带所选 ID，确认面板以另一状态叠在菜单之上。

## 原因

可见性与所选 ID 合成一个状态时，为了确认时还取得到 ID，打开确认就不能清它，菜单只好留在确认面板下面；只在取消路径清它、确认路径漏清时，确认删除后被删实体的菜单与半透明遮罩仍盖在页面上，挡住下一次操作。

## 做法

1. 菜单可见性与待确认实体 ID 分成两个状态：打开二级确认前把 ID 转存到确认状态并关闭菜单，对齐源端点选即收起菜单的语义。
2. 逐条列出浮层的全部退出路径（菜单项直接执行、确认、取消、点遮罩、返回键），每条路径复位同一组状态；取消清掉的状态，确认也要清。

## 可选检查

- 删除类确认后走一遍：打开实体菜单 → 删除 → 确认 → 立即点其他入口，界面不残留以被删实体为参数的菜单或遮罩

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 源码 android-36.1；平台资源 android-30、android-37.0；androidx.appcompat:appcompat 1.1.0、1.8.0，com.google.android.material:material 1.4.0、1.14.0。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕安卓上下文菜单（registerForContextMenu 注册后长按，或 openContextMenu 弹出）点选可用的普通菜单项时，MenuBuilder.performItemAction 先调用该项（MenuItemImpl.invoke：先交给菜单项自己的 OnMenuItemClickListener，它没返回 true 才经窗口回调到 Activity.onMenuItemSelected，由它调 onContextItemSelected，返回 false 时分发给 Fragment），再 close(true) 关闭整个菜单，不论回调返回什么；带子菜单的项改为打开子菜单（没打开成时关闭），带可折叠 action view 的项展开成功才关闭，不可用（disabled）的项不执行也不关；只有调用方传 FLAG_PERFORM_NO_CLOSE 时普通项才不关，列表式（MenuDialogHelper）和弹出式（MenuPopup）上下文菜单的点击都传 0
- 〔适用情境 / 做法第 2 步〕安卓框架 android.app.AlertDialog 的确认、取消、中立按钮被点时，AlertController 的按钮点击监听先发出该按钮的回调消息（按钮没设监听时不发），再发一条 dismiss 对话框的消息，两条消息在同一 Handler 上按序执行：按钮回调执行完对话框就关闭，没设监听的按钮点了也关；应用在 show() 之后用 getButton(…).setOnClickListener 换掉这个监听时，点按钮不再自动关闭
- 〔适用情境 / 做法第 2 步〕MaterialAlertDialogBuilder 继承 androidx.appcompat.app.AlertDialog.Builder（material 1.4.0、1.14.0 相同）；appcompat 的 AlertController 按钮点击监听同样先发按钮回调消息、再发 dismiss 消息（appcompat 1.1.0、1.8.0 相同），没设监听的按钮点了也关；应用在 show() 之后用 getButton(…).setOnClickListener 换掉这个监听时同样不再自动关闭
- 〔做法第 2 步〕安卓 android.app.Dialog 在代码未调用 setCancelable(false) 时可取消（mCancelable 初值 true）：可取消时按返回键调用 onBackPressed() → cancel()；可取消且窗口 closeOnTouchOutside 为 true 时，触摸落在窗口外（ACTION_UP 越界或 ACTION_OUTSIDE）也调用 cancel()；cancel() 在设了 OnCancelListener 时先发它的回调消息，然后不论有没有监听都 dismiss()
- 〔做法第 2 步〕安卓对话框窗口的 closeOnTouchOutside：代码调用过 setCanceledOnTouchOutside 时以代码为准（传 true 还会把对话框设回可取消）；未调用过时取主题的 windowCloseOnTouchOutside（AlertDialog 总是读，其他 Dialog 在 targetSdk ≥ 11 时读）。框架 android.app.AlertDialog.Builder.create() 在可取消（Builder 默认，没调 setCancelable(false)）时自己调用 setCanceledOnTouchOutside(true)，经 Builder 建的对话框点外面就关、主题值不起作用；调了 setCancelable(false) 时对话框不可取消，点外面也不关。主题值：框架 AlertDialog 用的 alertDialogTheme 在 Theme.Material、Theme.Material.Light 下为 ThemeOverlay.Material.Dialog.Alert（经 ThemeOverlay.Material.BaseDialog），在 Theme.DeviceDefault 系下为 Theme.DeviceDefault.Dialog.Alert 或 Theme.DeviceDefault.Light.Dialog.Alert（经 Theme.Material.BaseDialog 或 Theme.Material.Light.BaseDialog）；Theme.Material.Dialog 与 Theme.Material.Light.Dialog 系列（含 .Alert）也经这两个 BaseDialog；这些都取 @bool/config_closeDialogWhenTouchOutside，平台资源 values/config.xml 为 true（android-30、android-37.0 相同，没有限定目录变体，手机竖屏、横屏、平板都命中这一份；config 资源允许按设备构建另行定制）；基础 Theme 里为 false；不经 Builder 建的对话框，应用的对话框主题另设 windowCloseOnTouchOutside 时以应用的为准
- 〔做法第 2 步〕MaterialAlertDialogBuilder 用主题属性 materialAlertDialogTheme 取对话框覆盖层（应用主题另设 materialAlertDialogTheme、或构造时传了非 0 的主题 id 时，以应用的为准）：Theme.MaterialComponents 系（日间、夜间相同）为 ThemeOverlay.MaterialComponents.MaterialAlertDialog（material 1.4.0、1.14.0），Theme.Material3 系（Light、Dark 相同）为 ThemeOverlay.Material3.MaterialAlertDialog（material 1.14.0 核过；1.4.0 没有 Material3 主题）；两者都经 ThemeOverlay.AppCompat.Dialog.Alert 继承到 Base.V7.ThemeOverlay.AppCompat.Dialog，其中 android:windowCloseOnTouchOutside 为 true（appcompat 1.1.0、1.8.0 相同；API 21 起经 values-v21 的 Base.V21.ThemeOverlay.AppCompat.Dialog 仍继承这一份，手机竖屏、横屏、平板都是 true）。这一项对 Builder 建的对话框不起作用：create() 先走 appcompat 的 AlertDialog.Builder.create()，没调 setCancelable(false) 时它调用 setCanceledOnTouchOutside(true)，点外面就关；调了 setCancelable(false) 时点外面不关。material 的 create() 另给窗口装 InsetDialogOnTouchListener（material 1.4.0、1.14.0 相同）：落在背景内缩边距里（卡片外、窗口内）的触摸也当作点到外面交给对话框，可取消时同样关闭
- 〔原因〕ArkUI 组件不设 hitTestBehavior 时触摸测试类型为 HitTestMode.Default：自身及子节点响应触摸测试，阻塞兄弟节点的触摸测试，不影响祖先节点；Stack 中多个节点触摸区重叠、最上层节点的子组件命中时，默认只对最上层节点做触摸测试，只有给最上层节点设 HitTestMode.Transparent，下层节点才参与触摸测试；设 HitTestMode.None 时自身不响应，也不阻塞子节点、兄弟节点和祖先节点
- 〔做法第 2 步〕ArkUI 返回键：自定义组件的 onBackPress?(): void | boolean 只在 @Entry 装饰的组件（router 页面）生效，用户点返回按钮时触发，返回 true 由页面自己处理、不做页面路由，返回 false 或不返回值走默认路由返回（首段 @since 7）；Navigation 的子页用 NavDestination 的 onBackPressed(callback: () => boolean)（首段 @since 10），与 Navigation 绑定的导航控制器里有内容时生效，回调返回 true 重写返回键逻辑，返回 false 回退到上一页
