# 运行快照在空数据、无选择或未登录状态采集时，菜单与操作项按源菜单资源和可见条件实现，不按快照删项

## 何时使用

页面转换阶段，依据运行快照与源码菜单资源确定溢出菜单、多选菜单或工具栏包含哪些项时；功能切片实现菜单分派类验收项时

## 适用情境

源菜单项在 onPrepareMenu/onCreateMenu 一类回调里按数据条件显隐（如有行时才显示预览），可用的运行快照是在空集合、无选择或未登录状态下采集的，快照菜单缺少这些条件项。 也包括菜单 XML 把条目声明为默认隐藏（android:visible="false"），代码在创建或准备菜单时按偏好（如开发者模式）setVisible(true)；或布局把条目声明为默认隐藏（android:visibility="gone" 或 "invisible"），代码按条件 setVisibility(View.VISIBLE)；两种情形快照里都看不到该项。

## 原因

快照只反映采集时的数据状态，条件项被隐藏就不在快照里；照快照逐项抄写会删掉源端有数据时才出现的入口，后续切片只替换已有占位也补不回来。

## 做法

1. 把快照菜单与源菜单 XML、onPrepare/onCreate 回调逐项对照；快照缺少的项先查可见条件，按同一条件实现（如有行才显示），当场接不上的登记占位。 默认隐藏、由代码按条件显示的项同样按该条件实现，不因 XML 默认隐藏就省略；条件依赖的偏好、文字资源与选中分派一并列入接线交接。
2. 功能切片实现菜单分派类验收项（预览、撤销、编辑）时，先确认页面上有对应入口；转换阶段没留占位的缺失入口补上或回报，不只替换已有占位就报完成。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1；平台资源 android-36.1；androidx.appcompat:appcompat 1.0.0、1.8.0（另看 1.7.1），androidx.core:core 1.7.0、1.8.0、1.19.1、1.20.0（均为 Google Maven 源码包）；另看 androidx.core:core 1.6.0，androidx.appcompat:appcompat 1.8.0 的 aar 资源，androidx.activity:activity 1.3.1、1.4.0、1.5.0、1.5.1、1.13.0、1.13.1，androidx.fragment:fragment 1.4.1、1.5.0、1.8.0、1.8.9（Google Maven 源码包）；另看 androidx.appcompat:appcompat 1.4.1、1.4.2 源码包。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕安卓菜单 XML 的 <item> 没写 android:visible 时取所在 <group> 的 android:visible，group 也没写（或 item 不在 group 里）时为 true，inflate 时按这个值调用 setVisible；XML 里声明的项不论可见与否都会加进 Menu，运行时的显隐由代码里的 MenuItem.setVisible（按单项）或 Menu.setGroupVisible（按 group 整组）改
- 〔适用情境 / 做法第 1 步〕菜单显示时只排可见的项：MenuBuilder.getVisibleItems 只收 isVisible() 为 true 的项，ActionMenuPresenter.flagActionItems 只在这些项里分配上栏和溢出，visible 为 false 的项既不在栏上、也不在溢出菜单里，也不占栏上的格；对某项 setVisible 改了显隐时，MenuBuilder 标记可见项已变并通知各 presenter 重新分配栏上和溢出（AppCompat 1.0.0、1.8.0 的 ActionMenuPresenter 同样只取可见项）
- 〔适用情境〕布局里 View 的 android:visibility 控制初始显隐：visible（XML 枚举值 0，缺省，对应 View.VISIBLE 即 0）显示；invisible（枚举值 1，对应 View.INVISIBLE 即 4）不显示但在布局里占位；gone（枚举值 2，对应 View.GONE 即 8）完全隐藏，像没加进布局一样不占位；布局里设成 invisible 或 gone 的 View，代码调用 setVisibility(View.VISIBLE) 时才显示出来
- 〔适用情境 / 做法第 1 步〕ArkUI 通用属性 visibility(value: Visibility)（API 7 起）控制组件显隐，未设置时显示：Visibility.Visible = 0 显示；Hidden = 1 隐藏但参与布局占位；None = 2 隐藏且不参与布局、不占位；文档注明可按场景改用条件渲染（if/else）
- 〔何时使用 / 做法第 1 步〕菜单项的 showAsAction：菜单 XML 和代码都没设时，inflate 不调用 setShowAsAction，菜单项取所在 MenuBuilder 的默认值——选项菜单（含 Toolbar 自己的菜单）是 SHOW_AS_ACTION_NEVER，只出现在溢出菜单里；操作模式（startActionMode 的上下文操作栏、浮动文字工具栏）的菜单是 SHOW_AS_ACTION_IF_ROOM，有空间就显示在栏上。各取值：never 只进溢出菜单；ifRoom 在栏上有空间时作为操作按钮显示、没有空间时进溢出菜单；always 总在栏上；collapseActionView 让操作视图可折叠成普通菜单项；withText 要求显示在栏上时连文字一起显示，但带图标的项只在屏宽 ≥480dp、或宽 ≥640dp 且高 ≥480dp、或横屏时才显示文字，常见手机竖屏（宽 360–412dp）只显示图标。栏上最多几格按屏宽定（android-36.1 的 ActionBarPolicy）：最小宽度 >600dp、或宽 >960dp 且高 >720dp、或宽 >720dp 且高 >960dp 为 5 格；宽 ≥500dp、或宽 >640dp 且高 >480dp、或宽 >480dp 且高 >640dp 为 4 格；宽 ≥360dp 为 3 格；更窄为 2 格。有项要进溢出菜单（或想上栏的项多于格数）时其中一格留给溢出按钮，always 项先占格，ifRoom 项再按剩下的格数和宽度依次放；所以常见手机竖屏 3 格（有溢出菜单时最多 2 个操作按钮），手机横屏 4 格，最小宽度 >600dp 的平板 5 格
- 〔何时使用 / 做法第 1 步〕AppCompat 的 SupportMenuInflater 读菜单 XML 时：item 没写 android:visible 时取所在 group 的，都没写时为 true；showAsAction 只读 app:showAsAction（写成 android:showAsAction 时不读、按没写处理），没写时不调用 setShowAsAction，菜单项取所在 androidx.appcompat MenuBuilder 的默认值——选项菜单是 SHOW_AS_ACTION_NEVER，startSupportActionMode 的操作模式菜单是 SHOW_AS_ACTION_IF_ROOM。AppCompat 操作按钮显示文字、栏上格数的规则同平台，只是 5 格的条件多一条宽 >600dp，所以手机横屏（宽 660–915dp）在 AppCompat 的栏上是 5 格、竖屏仍是 3 格（appcompat 1.0.0、1.7.1、1.8.0 相同）
- 〔原因 / 做法第 1 步〕MenuItem.setVisible(false) 让菜单项不显示；不显示的项设了快捷键时仍可经快捷键触发，要完全禁用须同时 setEnabled(false)
- 〔适用情境 / 原因 / 做法第 1 步〕Activity.onPrepareOptionsMenu(Menu) 的参数是上次显示的、或 onCreateOptionsMenu 初始化的那个菜单，可在里面按当前状态改各项的可用、显隐和内容。调用时机分两种：选项菜单以面板弹出（没有操作栏）时，每次显示之前调用；有操作栏（窗口自带的 ActionBar，或用 Toolbar 作操作栏，框架和 AppCompat 都一样）时菜单项常驻栏上，它在菜单建好时、每次 invalidateOptionsMenu() 之后调用，每次点溢出按钮展开溢出列表时也调用（溢出菜单进入展开时经 onPreparePanel 调用，收起时不调）。invalidateOptionsMenu() 声明菜单已变：有操作栏时清空菜单，随即（下一帧）重新调用 onCreateOptionsMenu 和 onPrepareOptionsMenu；没有操作栏时等下次需要显示时才重新调用 onCreateOptionsMenu。框架 Activity 里 onPrepareOptionsMenu 返回 false 时菜单不显示；androidx.activity 1.5.1 起 ComponentActivity 覆写 onPreparePanel、总返回 true，继承它的 AppCompatActivity 里返回 false 菜单照样显示。appcompat 1.4.2 起 AppCompatDelegateImpl.invalidateOptionsMenu（AppCompatActivity.invalidateOptionsMenu 转给它）在还没建出支持库 ActionBar（peekSupportActionBar() 为 null，如 NoActionBar 主题又没调 setSupportActionBar）时直接返回：不清空菜单，onCreateOptionsMenu 不因此重新调用；1.4.1 及以前在这种情形下照常让选项面板菜单失效
- 〔适用情境 / 做法第 1 步〕androidx.core 的 MenuProvider：onCreateMenu(Menu, MenuInflater) 由 MenuHost 调用来 inflate 菜单项；onPrepareMenu(Menu) 由 MenuHost 在菜单显示之前调用，provider 没覆写时什么都不做，这个方法 core 1.8.0 起才有（1.7.0 的 MenuProvider 只有 onCreateMenu、onMenuItemSelected，1.20.0 仍同 1.8.0）；菜单状态变化时调用 MenuHost.invalidateMenu() 让显示与当前状态一致（core 1.7.0 起有，1.6.0 没有 MenuHost）。最常见的 MenuHost 是 androidx.activity 的 ComponentActivity（AppCompatActivity 经 FragmentActivity 继承它）：activity 1.4.0 起实现 MenuHost、把 onCreateOptionsMenu 和菜单项点击转给各 provider，1.5.0 起才在准备选项菜单时调用各 provider 的 onPrepareMenu（1.5.0 在 onPrepareOptionsMenu 里调，1.5.1 起改在 onPreparePanel 里调，到 1.13.1 未变），所以 onPrepareMenu 的调用时机同 Activity.onPrepareOptionsMenu（有操作栏时在菜单建好、每次失效重建和每次点溢出按钮展开溢出列表时）；它的 invalidateMenu() 就是调用 invalidateOptionsMenu()
- 〔做法第 1 步〕Navigation 的 menus(value: Array<NavigationMenuItem> | CustomBuilder)（首段 @since 8）与 NavDestination 的 menus(value: Array<NavigationMenuItem> | CustomBuilder)（首段 @since 12）设置标题栏右上角菜单，不设置时不显示菜单；用数组写法时竖屏最多显示 3 个图标、横屏最多 5 个，多出的放进自动生成的「更多」图标里；API 19 起两者另有 menus(items, options?: NavigationMenuOptions) 重载。NavigationMenuItem 的字段只有 value（string | Resource，API 10 起不显示文本）、icon?、symbolIcon?（API 12+）、isEnabled?（API 12+，不设时为 true）、action?，没有控制单项显隐的字段
- 〔做法第 1 步〕通用属性 bindMenu(content: Array<MenuElement> | CustomBuilder, options?: MenuOptions)（首段 @since 7）给组件绑定点击后弹出的菜单，另有 bindMenu(isShow: boolean, content: Array<MenuElement> | CustomBuilder, options?: MenuOptions)（首段 @since 11）；窗口大小变化或点击菜单内容区时菜单自动隐藏。MenuElement 的字段只有 value（ResourceStr）、icon?（API 10+）、symbolIcon?（API 12+）、enabled?（API 11+，不设时为 true）、action，没有控制单项显隐的字段
- 〔做法第 1 步〕应用取资源（如 $r('app.string.xxx') 的字符串）时，系统先按设备状态在匹配的限定词目录里找（语言区域如 zh_CN、en_US 等），只有没有与设备状态匹配的限定词目录、或限定词目录里找不到这个资源时，才去 base 目录找；限定词目录里的语言、文字、国家或地区等限定词要与设备状态完全一致才参与匹配。所以只写在 base 目录里的字符串在各语言设备上都显示 base 的值，某语言的限定词目录里有同名资源时，该语言设备上显示限定词目录里的值
