<!-- lesson-a6121cc7eaf207b702f7 · 由 lesson-2e636699fa65aefd63f0 那组卡重新归并 · 改写库里的 lesson-a6121cc7eaf207b702f7 -->

# 工具栏 showAsAction 随窗口分配时用可观察尺寸和动作 ID，导航图标按实际控制者实现

## 何时使用

转换框架或 AppCompat 工具栏、选项菜单和复用菜单的 ActionMode 时，或给已有自绘标题栏接转屏与窗口尺寸变化时。

## 适用情境

源端工具栏有 showAsAction、withText、checkable、ActionMode，或者导航图标取自 DrawerToggle、窗口 ActionBar 的父页声明、自建 Toolbar。源菜单随 Activity 重建或 presenter 配置回调重新分配，目标自绘上栏和溢出面板可能只在普通函数里读一次尺寸或按下标渲染动作。

## 例外与边界

- 自建 Toolbar 未接入 setSupportActionBar 且已显式设导航图标时，跟随自己的图标与 setNavigationOnClickListener；同一 Toolbar 已被 DrawerToggle 接管时，走抽屉分支。
- 源菜单显式设过名额、宽度预算或分配策略时，保留其值与更新时机。

## 原因

上栏子集由源菜单标志、当前配置和测量宽度共同决定。读取非响应式尺寸不会驱动同一页面上重新分配，按下标复用还会把调整位置后的命令画成旧项。导航图标取决于实际控制它的 DrawerToggle、ActionBar 或 Toolbar。

## 做法

1. 源框架或 AppCompat 菜单在窗口配置变化时重算，而目标用普通函数读屏幕尺寸或把位置用作动作键时，把配置输入接成可观察状态，并用稳定命令 ID 绑定上栏和溢出项。已接实时输入和身份键的路径沿用。
2. 按生效的 showAsAction 分流，AppCompat 的 SupportMenuInflater 读 app:showAsAction，框架读 android:showAsAction。always 保证上栏，ifRoom 按名额、宽度和组规则分配，按条件为溢出钮扣名额与实测宽。未上栏的 ifRoom 与 never 按源菜单排序（含 orderInCategory）进溢出，checkable 项接勾选，collapseActionView 依附原位置标志且保留展开、收起。
3. 框架默认名额按当前配置 dp 计算。sw>600 或 (w>960 且 h>720) 或 (w>720 且 h>960) 取 5，下一档 w≥500 或两边分别大于 640、480 取 4，再按 w≥360 取 3，剩余取 2；已核 AppCompat 版本在 w>600 时也取 5。
4. V2 标题栏把当前可用宽高、最小配置宽及方向接入 @Local 或来自宿主的响应式输入，初始化时预填，承载窗口变更后同步写回并重算两组动作。用窗口尺寸事件处理旋转与缩放，源以屏幕方向判定、或避让区影响可用宽高时，同时接相应方向或避让变化，离开时注销同一回调。
5. 同一 Toolbar 由 DrawerToggle 同步时复用汉堡图标并接抽屉开合。其余自建栏按自身设置或 setSupportActionBar 后的页面逻辑，窗口 ActionBar 按显式 Up 设置及父页声明绘制，Up 走源 android.R.id.home 或回父页路径，未启用 Up 的页面保留系统返回。
6. 自绘框架 ActionBar 用共享标题栏接各页 manifest 图标、标题、Up 与动作项，按实际主题与配置给 Up、溢出图标、背景、高度和标题字号选资源，应用覆写优先。框架 withText 按屏幕宽高或横屏判定，Holo 文字使用对应菜单样式。
7. 同一菜单复用于自绘 CAB 时单独分配，选项菜单未声明 showAsAction 的项取 never，AppCompat CAB 对应项取 ifRoom。按版本让 CAB 覆盖工具栏，保留源顶部避让、背景与投影叠层，源路径有状态栏遮层时保留该遮层。
8. DrawerToggle 管理图标时用同一绘制按抽屉进度插值，syncState() 随开合更新图标；关闭滑动动画、覆写 onDrawerSlide 或禁用抽屉指示器时，逐项接源端进度、Up 图标和导航回调。

来源支持：9 张卡 · 已知 5 次迁移（部分未记录） · 已知 5 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 框架源码 android-36.1；平台资源 android-34、android-36；androidx.appcompat:appcompat 1.0.0、1.1.0、1.7.1、1.8.0（Google Maven）。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 做法第 1、3、4 步〕框架 ActionMenuPresenter.initForMenu 在未显式设上限时由当前配置计算名额；onConfigurationChanged 在未显式设上限时重取名额，有已绑定菜单时通知重新分配。
- 〔原因 / 做法第 1 步〕ForEach 非首次渲染按键使用已有组件，两个动作项如果占同一位置并生成同一个键，该位置可能仍使用旧命令子组件。
- 〔适用情境 / 原因 / 做法第 1、4 步〕同一自绘上栏在布局时只读取一次屏幕尺寸且尺寸未接状态时，转屏可保留原有动作数；宽度变化导致子集换位时，真机的下标键还可留下重复动作图标。
- 〔做法第 2、7 步〕框架 MenuItem 的 never、ifRoom、always、withText、collapseActionView 分别是 0、1、2、4、8；withText 修饰表示方式，collapseActionView 控制动作视图的折叠，二者都不是独立的上栏位置策略。
- 〔做法第 2 步〕AppCompat SupportMenuInflater 读属性 MenuItem_showAsAction，AppCompat 包内声明对应该库命名空间；仅在 android:showAsAction 写了标志而没有 app:showAsAction 或程序设置时，AppCompat 填充保留该 MenuBuilder 的缺省值。
- 〔做法第 2 步〕应用未显式设宽度预算时，框架 ActionMenuPresenter 以显示 metrics 的 widthPixels / 2 初始化预算，保留溢出钮时减其实测宽；分配前有非动作项或 always 与 ifRoom 总数超额时给保留的溢出钮留一个名额，always 先扣，ifRoom 受宽度、可选的严格格子测量和组联动约束。
- 〔做法第 2 步〕AppCompat ActionMenuPresenter 在未显式设置预算时用 widthPixels / 2 并扣保留的溢出钮宽；flagActionItems 也先给可能出现的溢出钮留名额并扣 always，再以名额、宽度与组规则分配 ifRoom。
- 〔做法第 2 步〕ArkUI MenuItem 的 selected(value: boolean): MenuItemAttribute 与 selectIcon(value: boolean | ResourceStr | SymbolGlyphModifier): MenuItemAttribute 的布尔写法从 API 9 起可用；未设时两者为 false，已选且 selectIcon(true) 显示勾选图标，ResourceStr 自 API 10、SymbolGlyphModifier 自 API 12 可指定图标。
- 〔做法第 3 步〕android-36.1 框架 presenter 未另设名额时采用 ActionBarPolicy 分档，按当前 w、h 和 sw（dp）依次为 5、4、3、2：5 在 sw>600 或 w>960 且 h>720 或 w>720 且 h>960，4 在 w≥500 或 w>640 且 h>480 或 w>480 且 h>640，3 在 w≥360，其余为 2。
- 〔做法第 3 步〕AppCompat 1.0.0、1.1.0、1.7.1、1.8.0 未另设名额时使用 ActionBarPolicy 分档，当前 widthDp>600 也给 5；其 presenter 在配置变更时重算未另设的名额，有已绑定菜单时通知重新分配。
- 〔做法第 4 步〕在 android-36.1 口径下，Configuration 的 screenWidthDp/screenHeightDp 在分屏下取应用窗口，targetSdk 35 起包括避让区，低版本扣除避让区；smallestScreenWidthDp 是横竖屏应用可用配置尺寸的最小值。
- 〔做法第 4 步〕@ComponentV2 从 API 12 起可用 @Local，数值重新赋值会刷新使用该值的 UI。
- 〔做法第 4 步〕Window.getWindowProperties(): WindowProperties 自 API 9 起可读 windowRect；Window.on(type: 'windowSizeChange', callback: Callback<Size>): void 和 off(type: 'windowSizeChange', callback?: Callback<Size>): void 自 API 7 起在主线程注册与注销，回调返回 px 尺寸。
- 〔做法第 4 步〕import { display } from '@kit.ArkUI' 后，display.on(type: 'add' | 'remove' | 'change', callback: Callback<number>): void 与 off(type: 'add' | 'remove' | 'change', callback?: Callback<number>): void 自 API 7 起登记和注销屏幕变化回调；change 可汇报旋转，回调是显示 ID；API 9 起 display.getDefaultDisplaySync(): Display 可读取默认屏方向。
- 〔做法第 4 步〕应用窗口从 API 9 起可登记和注销 avoidAreaChange，API 9 至 11 的回调参数是 { type: AvoidAreaType, area: AvoidArea }，API 12 起声明为 Window.on(type: 'avoidAreaChange', callback: Callback<AvoidAreaOptions>): void 和 off(type: 'avoidAreaChange', callback?: Callback<AvoidAreaOptions>): void；UIContext.px2vp(value: number): number 自 API 12 起将窗口测量的 px 换算为 vp。
- 〔例外与边界 / 做法第 5 步〕窗口 ActionBar 存在时，Android Activity 发现 manifest 的 parentActivityName 会启用缺省 Up；AppCompat 由读取父页的 AppCompatDelegateImpl 启用缺省 Up，显式设过 Up 时 WindowDecorActionBar 让显式值优先。
- 〔例外与边界 / 做法第 5 步〕AppCompat 的 Base.V7.Theme.AppCompat 没有覆写时设 windowActionBar=true，Theme.AppCompat.NoActionBar 设 windowActionBar=false；自建 Toolbar 的导航图标与点击监听由自身 API 管理。
- 〔做法第 6 步〕框架菜单有图标又请求 withText 时，ActionMenuItemView 在宽≥480dp、宽≥640dp 且高≥480dp 或横屏时允许图标旁的文字；未改样式的 Holo 菜单文字取 TextAppearance.Holo.Widget.ActionBar.Menu，浅深主题下 12sp 粗体，平台 config_actionMenuItemAllCaps 为 true。
- 〔做法第 6 步〕框架 Theme.Holo 与 Theme.Holo.Light 未另设 ActionBar 几何时，action_bar_default_height 与 action_bar_title_text_size 在基础目录取 48dp / 18dp，land 取 40dp / 16dp，sw600dp 取 56dp / 18dp；深色 Widget.Holo.ActionBar 背景用 ab_transparent_dark_holo，浅色 Theme.Holo.Light 用 Widget.Holo.Light.ActionBar.Solid，主题覆写优先。
- 〔做法第 6 步〕框架 Theme.Material 系未另设高度和标题样式时，action_bar_default_height_material 与 text_size_title_material_toolbar 在手机基础配置取 56dp / 20dp，手机横屏取 48dp / 14dp，sw600dp 平板取 64dp / 20dp；深浅主题沿同一尺寸资源匹配，应用自设覆盖优先。
- 〔做法第 7 步〕AppCompat 的普通 MenuBuilder 缺省 SHOW_AS_ACTION_NEVER，StandaloneActionMode 与 WindowDecorActionBar 的 ActionMode 菜单缺省 SHOW_AS_ACTION_IF_ROOM；SupportMenuInflater 未读到 showAsAction 时保留所填充菜单的缺省。
- 〔做法第 7 步〕AppCompat 1.1.0 的 StandaloneActionMode 需要单独状态栏遮层时采用 abc_input_method_navigation_guard，1.7.1 的独立遮层按浅色状态栏标志取白或黑；1.8.0 的 AppCompatDelegateImpl 对该栏改用 inset padding，安装包仍可见旧颜色资源。
- 〔做法第 7 步〕在 android-36.1 框架的旧 ActionMode 避让路径中，DecorView 的状态栏遮层在 SYSTEM_UI_FLAG_LIGHT_STATUS_BAR 开启时取 decor_view_status_guard_light，另一支取 decor_view_status_guard；是否走这一遮层路径受 actionModeEdgeToEdge 配置影响。
- 〔做法第 7 步〕Android 15 起，targetSdk 35 的应用未设置 windowOptOutEdgeToEdgeEnforcement 时落在强制 edge-to-edge 的兼容策略内；Android 16 起 targetSdk 36 禁用该退出选项，较低目标版本按对应平台策略和窗口主题处理。
- 〔做法第 8 步〕DrawerArrowDrawable.draw 按 progress 在汉堡和返回箭头之间插值；ActionBarDrawerToggle.syncState 按开合设进度，未关闭滑动动画时 onDrawerSlide 跟随抽屉偏移，setDrawerIndicatorEnabled(false) 恢复 Home/Up 图标和已设的导航监听。
- 〔做法第 6 步〕应用未另设 homeAsUpIndicator 时，平台 Theme.Material 和 Theme.Material.Light 用 ic_ab_back_material，Theme.Holo 用 ic_ab_back_holo_dark，Theme.Holo.Light 用 ic_ab_back_holo_light，其 DarkActionBar 变体用 ic_ab_back_holo_dark；AppCompat 1.0.0、1.7.1、1.8.0 的 Base.V7.Theme.AppCompat 资源用 abc_ic_ab_back_material。
