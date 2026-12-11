# 源工具栏由主题或 DrawerToggle 接管时，迁移最终导航槽、进度和返回顺序

ID：`lesson-9bd0caf6d162df6b0fe1` · 版本：4

[本主题](index.md)

## 何时使用

源有 AppCompat 窗口 ActionBar、setSupportActionBar 的 Toolbar 或基类装抽屉开关。目标只凭有没有调用 setDisplayHomeAsUpEnabled 绘制箭头，或自绘标题栏时省掉抽屉、工具栏动作、AppBar 内标签与局部主题。 源 AppBarLayout 或 Toolbar 的 android:theme、兼容 app:theme 设了 ThemeOverlay，目标从 Activity 的 DarkActionBar 猜白标题和白汉堡，或用系统符号代替 DrawerArrowDrawable 时也适用。 指示器禁用、菜单更新后 syncState 或返回委托被留在注释中，或者汉堡与箭头用两个图标交叉淡化时也适用。

## 适用情境

用于规格和 ArkUI 自绘标题栏的导航入口与共享栏装配。沿 Activity 和基类的实际初始化次序还原工具栏，系统返回走源的独立返回契约。 在有效布局上下文分别确定标题色、导航与溢出色、抽屉图形、标题锚点和 AppBar 阴影。

## 例外与边界

- 手工 Toolbar 或自绘栏以最后生效的 navigationIcon 和点击逻辑为准。抽屉指示器关闭、装在另一 Toolbar 或图标和点击被后续覆盖时，按实际最终写者判定。已有等效入口和样式时沿用。
- 组件或实例另设 titleTextColor、导航图标/tint、style、contentInset、titleMargin、AppBar 状态动画或任一资源变体时，按该字段实际生效值。Material3 标准 Toolbar 或独立的窗口 ActionBar 各用本身主题和度量。

## 原因

窗口 ActionBar 的默认 Up 来自有效父级，Toolbar 的图标和点击还能由后运行的开关接管，栏内容与菜单各从有效主题取样。混用会藏掉返回或抽屉入口，或用错栏内前景。 View 的布局主题包装先改变控件取值用的 Context。窗口 actionBarTheme 不会替布局 Toolbar 改色。导航图标外盒、inset、标题边距和栏阴影各有自己的提供方。

## 做法

1. 先按生命周期查同一 Toolbar 的最终图标和点击写者。基类或本页在 onPostCreate 等后续回调中给该 Toolbar 装 ActionBarDrawerToggle、启用抽屉指示器并 syncState()，且后续未覆盖时，保留抽屉基座，关闭时画汉堡，开启时按源开度画抽屉箭头，点击开关或按锁定模式处理。 同时定位 Toolbar 自身及最近祖先的 android:theme 或生效的兼容 app:theme，在该布局 Context 解析默认 style 和显式属性。看到父 Activity 的 DarkActionBar 与布局 ThemeOverlay 并存时用第 4 步。 源刷新菜单后调用 syncState() 时，在目标菜单刷新后按实得抽屉开关同步同一 controller。setDrawerIndicatorEnabled(false) 独立存为指示器禁用，在关闭分支恢复显式 Up 或原导航监听。
2. 有效的窗口 ActionBar 有 Manifest parentActivityName 或有效 android.support.PARENT_ACTIVITY 时默认显示 Up。应用调用 setDisplayHomeAsUpEnabled 或 setDisplayOptions 时以最终生效的 DISPLAY_HOME_AS_UP 为准，无有效父级且未启用或最终关闭时隐藏 Up；启用时画源箭头并保留 android.R.id.home 自定义处理与实际向上目标。
3. NoActionBar 里使用显式安装的 Toolbar 时，按其实际图标和监听判定。抽屉栏还承载动作、溢出或 TabLayout 时，在共享基座保留工具栏动作槽和 AppBar 下部槽，把 showAsAction=never 的项送到实际锚点的溢出菜单。
4. 沿 Activity / 应用 Context 至祖先及控件局部 overlay，再应用 style、XML 与运行时覆写。setSupportActionBar 安装的布局 Toolbar 继续用该控件 Context，分开绑定内容主题和 popupTheme。标准 ThemeOverlay.AppCompat.Light 无覆写时标题取 textColorPrimary #DE000000，默认 DrawerArrowDrawable 与 colorControlNormal 着色的溢出均取 textColorSecondary #8A000000；切到普通 ThemeOverlay.AppCompat.Dark 时相应是 #FFFFFFFF 和 #B3FFFFFF。Dark.ActionBar 的 colorControlNormal 取主色，默认 drawerArrowStyle 的箭头仍取次色，自己的导航 drawable/tint 走其属性。popupTheme 浅时画浅底 PopupMenu，TabLayout 选中与常态仍走各自有效状态色。
5. 实际采用默认 AppCompat Toolbar 标题外观时用 Medium，按参考保留由 dp 决定的字号及有导航图标时的 inset，不套用固定 fp。标题起点按实际按钮外缘和有效 inset 取靠末端的边，再加有效 titleMarginStart。默认导航按钮最小宽为 56dp，源关闭抽屉时画 DrawerArrowDrawable 的三条，开启时接原形变。 同一 DrawerArrowDrawable 按抽屉开度插值条长、角度、间距与原旋转镜像状态，在原 onDrawerSlide 启用时连续跟随。回到全闭或全开时复位到对应端点，保持源实际禁用滑动动画的分支。
6. 实际 AppBarLayout 仍用库的 elevation state animator 且稳定抬升值是 4dp 时在同一栏层画等效 4dp 状态投影，使正文位于其下。源未抬升、被折叠状态覆写或有局部 elevation 时依其实际动画分支。
7. 在实际宿主接 onBackPressed，按源顺序落实抽屉开关、收 FAB 与离开清会话等业务守卫及消费结果。源委托 AppCompatDelegateImpl.onBackPressed 时，在已核 1.6.1、1.7.1、1.8.0 先处理已开的选项面板，匹配长按来源时按源只消费。随后处理 ActionMode 和可收起 actionView。1.0.0 的该回调直接从 ActionMode 开始。消费一项即结束，均未消费时交给下一层。

## 可选检查

- 有汉堡与无导航图标各量标题起点，切换浅深状态确认实际 overlay 颜色、图标槽和 AppBar 阴影。

来源支持：5 张卡 · 已知 2 次迁移（部分未记录） · 已知 2 个应用（部分未记录）

## 来源（按需复核）

- [case-255a399de4580990a70e](../../../store/cases/case-255a399de4580990a70e/f6ed46916e4fffbe8498bb8d8758eba997c05df5680aa0652de88a8b74f512c9.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`f6ed46916e4fffbe8498bb8d8758eba997c05df5680aa0652de88a8b74f512c9`
- [case-855df43db43e4ed66f9e](../../../store/cases/case-855df43db43e4ed66f9e/90ab1730914da1d421431502024f5fc3fbce0c541761fd4b3ae9ed8a57255a58.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4
  卡片版本：`90ab1730914da1d421431502024f5fc3fbce0c541761fd4b3ae9ed8a57255a58`
- [case-aa81c21ff3eaca257ba4](../../../store/cases/case-aa81c21ff3eaca257ba4/186b3ad1798ec3352fd7eec9416a225c17b00304f58ef4f907d2a94f7d32f674.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4
  卡片版本：`186b3ad1798ec3352fd7eec9416a225c17b00304f58ef4f907d2a94f7d32f674`
- [case-d5cb8650c08eea9be356](../../../store/cases/case-d5cb8650c08eea9be356/df4be57c701f032a5cdb6a55f4ee38cbaaddc1a1b5271f670da37e3fb9eeaced.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`df4be57c701f032a5cdb6a55f4ee38cbaaddc1a1b5271f670da37e3fb9eeaced`
- [case-ee2085c48fe78dbd3a2f](../../../store/cases/case-ee2085c48fe78dbd3a2f/0d5ffa24bf798f0358ab64f71da008ad0e9a55d64c0c62be2089ad430e3160d1.json) · 结论：diagnosis, recommendation:4, recommendation:6
  卡片版本：`0d5ffa24bf798f0358ab64f71da008ad0e9a55d64c0c62be2089ad430e3160d1`
