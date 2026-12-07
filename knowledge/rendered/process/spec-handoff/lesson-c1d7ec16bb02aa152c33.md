# 规格提取把 AndroidManifest 声明（含未声明的平台缺省）解析成实际行为与鸿蒙目标值并指派实现：未声明 screenOrientation 时 EntryAbility 写 orientation: auto_rotation_restricted；未声明 windowSoftInputMode 时按是否含可滚动视图取 RESIZE/OFFSET，并写出首屏焦点与是否弹键盘；“默认”不能作目标值

## 何时使用

规格提取阶段，为每个 Activity 整理全屏、方向、软键盘等窗口行为，并整理 application 级属性（备份等）时；把“横竖屏双布局”“默认弹出”这类结论写进决策账本或页面规格时；收尾写 module.json5 的 EntryAbility 时（账本或规格已记“保留方向与可变窗口”，派工却只列权限与 Want 过滤器）

## 适用情境

窗口方向（如 screenOrientation=sensorLandscape）只声明在 AndroidManifest，Java 源码只见全屏标志一类调用；页面规格模板与元数据可能没有方向字段。也包括 application 显式 allowBackup=false，activity 未声明 screenOrientation、windowSoftInputMode 而依赖平台缺省；界面图谱把它们记为 unspecified/unknown，功能基线与计划都没有对应任务，目标备份配置保持模板值。 也包括各 activity 未声明 screenOrientation、源有 layout-land/values-land，规格只写“横竖屏双布局全支持”，module.json5 的 abilities 没有 orientation；以及未声明 windowSoftInputMode、布局含 EditText 和 ListView/ScrollView（或 Activity 继承 ListActivity），规格只写“无 windowSoftInputMode（默认弹出）”。

## 例外与边界

- 第 2 步的“可滚动视图”指安卓登记的滚动容器，不是能滚动的视图都算：显式写了 android:isScrollContainer 的按它；没写时开了竖直滚动条的才算，ListView、GridView、ScrollView 的平台样式开了竖直滚动条、RecyclerView 构造时自己登记，都算；androidx 的 NestedScrollView 不自己登记、库里也没有默认样式，布局和应用主题都没给它开竖直滚动条（android:scrollbars="vertical"）或 isScrollContainer 时不算，这时安卓取 adjustPan，目标写 OFFSET
- 窗口带全屏标志（FLAG_FULLSCREEN，主题 windowFullscreen 或代码设置）时，安卓忽略 adjustResize、窗口保持全屏不缩小，按“含可滚动视图取 RESIZE”推出的目标值不成立；这类页不写 RESIZE，源端实际表现上机看过再定目标值
- 源码在运行时调 setRequestedOrientation 时，以运行时设的方向为准写目标值（锁定值按第 1 步写进入页设方向、离开恢复），不按“未声明即随系统旋转”写 auto_rotation_restricted

## 原因

只读 Java 源码会漏掉 manifest 属性；规格与页面元数据都没有方向字段时，实现者会以“规格未覆盖”跳过。记为 unspecified/unknown 的项没有目标值，下游没有写者，模板默认值（如允许备份）会保留到交付。鸿蒙 EntryAbility 不写 orientation 就不随传感器旋转，只迁两套布局时横屏分支永不出现；未声明 windowSoftInputMode 时安卓缺省 adjustUnspecified 由系统按窗口是否含可滚动视图取 adjustResize 或 adjustPan，而 ArkUI 缺省 OFFSET 整页上推；状态半 stateUnspecified 让首个可获焦视图为 EditText 时自动弹键盘，ArkUI 不会自动给输入框焦点。另一应用中注入的一行提醒只剩“无screenOrientation=跟随旋转”“无windowSoftInputMode（默认）”，写者照写安卓语义就算交差，目标值没有进入任何任务。

## 做法

1. 逐个 activity 列出 manifest 属性，把未声明项解析成实际行为再写鸿蒙目标值，“默认/按系统缺省”不能作结论：未声明 screenOrientation（随系统旋转）时，module.json5 的 EntryAbility 写 orientation: auto_rotation_restricted，与权限并列为 module.json5 必做项；sensorLandscape 等锁定值写成“进入页 setPreferredOrientation(对应方向)、离开恢复”的验收条目。
2. 未声明 windowSoftInputMode 且含 EditText 时拆成两条验收并各自指派：调整方式——窗口含 ListView/ListActivity/ScrollView 等可滚动视图为 adjustResize（目标窗口级 setKeyboardAvoidMode(KeyboardAvoidMode.RESIZE)），否则为 adjustPan（OFFSET）；状态——首屏焦点给布局顺序中第一个可获焦视图（AdapterView 只在有数据时可获焦），写清各数据分支谁获焦、是否自动弹键盘；要自动弹键盘的分支，目标端等窗口获焦（WINDOW_ACTIVE）以后才给输入框请求焦点。
3. application 级属性同样逐项映射（如 allowBackup → allowToBackupRestore）并为每项指派实现任务，不留 unknown。

## 可选检查

- 解除旋转锁并转 90°，窗口宽高互换、横屏分支出现；点输入框弹出键盘时顶部内容不被推出屏幕、内容区收缩。

来源支持：10 张卡 · 已知 7 次迁移（部分未记录） · 已知 7 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 android-36.1 的平台资源与源码（另看 android-37.0 的 attrs_manifest.xml）；AOSP frameworks/base 的 android-16.0.0_r4（ImeVisibilityStateComputer、BackupEligibilityRules）、13.0.0_r84 与 9.0.0_r61（InputMethodManagerService）、12.0.0_r1（BackupEligibilityRules）、11.0.0_r1 至 14.0.0_r75 各版 InsetsState；recyclerview 1.0.0、1.3.1、1.4.0，core 1.16.0、1.19.0（字节码）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔何时使用〕android:resizeableActivity（application 或 activity 上）不写时，targetSdkVersion < 24 默认 false，≥ 24 默认 true。设为 false 只是告诉系统这个 activity 没为多窗口测试或优化过，系统仍可能以兼容模式把它放进多窗口，也不保证屏上没有别的应用。任务根 activity 的取值作用于这个任务里的全部 activity。Android 16 起的系统上，targetSdk ≥ 36 的应用在最小宽度 ≥ 600dp 的设备上，系统忽略这个属性。设备厂商可配置忽略它、强制可调整大小；Android 16 起受信任的虚拟设备所有者也可对它管理的设备这样配置。Android 11（API 30）及以下，多窗口模式里可调整大小的 activity 的 screenOrientation 被忽略
- 〔何时使用〕module.json5 abilities 的 supportWindowMode 可缺省，缺省为 ["fullscreen", "split", "floating"]（全屏、分屏、悬浮窗都支持）；自由窗口状态下同时配了 fullscreen 和 split 时，targetAPIVersion < 15 以悬浮窗启动、≥ 15 以全屏启动；maxWindowRatio、minWindowRatio、maxWindowWidth、minWindowWidth 缺省为平台支持的极值；窗口模式也可经 metadata 配置，规则和优先级见 metadata 标签
- 〔适用情境 / 做法第 1 步〕android:screenOrientation 不写时取 unspecified（-1）：由系统决定方向——这个 activity 不在任务最底层时取它下面那个 activity 选的方向，在任务最底层时取用户偏好的方向；用户没有在设置里关掉基于传感器的旋转时，方向随设备旋转，关掉时忽略传感器
- 〔原因 / 做法第 1 步〕module.json5 abilities 的 orientation 可缺省，缺省值为 unspecified（未指定方向，由系统自动判断显示方向）
- 〔做法第 1 步〕orientation 取 auto_rotation_restricted 时，系统旋转锁定开关关闭的情况下方向可随传感器旋转；取 auto_rotation_unspecified 时是受系统旋转锁定开关控制、并由系统判定的自动旋转模式
- 〔原因 / 做法第 1 步〕鸿蒙手机上 EntryAbility 不写 orientation 时，解除旋转锁并把设备转到 90° 后窗口 Rotation 仍为 0；EntryAbility 写 "orientation": "auto_rotation_restricted" 时同样操作，Rotation 为 1，窗口变成横屏尺寸
- 〔做法第 1 步〕运行时窗口方向枚举 window.Orientation 里，AUTO_ROTATION_RESTRICTED（8）随传感器旋转、受旋转锁控制；AUTO_ROTATION_LANDSCAPE（7）随传感器只在横向内旋转、忽略旋转锁；UNSPECIFIED（0）是默认值，由系统决定
- 〔做法第 1 步〕android:screenOrientation 的 sensorLandscape（6）要求横屏，但可按传感器在正反两个横向之间切换；注释没有像 userLandscape（11）那样加「用户开了基于传感器的旋转时」这个条件。Android 16 起的系统上，targetSdk ≥ 36 的应用在最小宽度 ≥ 600dp 的设备上，系统忽略 sensorLandscape、landscape、portrait 等固定方向值，按 unspecified 处理；设备厂商也可配置忽略这个属性
- 〔做法第 3 步〕android:allowBackup 不写时默认为 true（允许备份）。属性注释说设为 false 时不做任何备份或恢复（含 adb 全量备份）；Android 12 起的系统上另有两处例外：targetSdk ≥ 31 的非系统应用在设备到设备迁移（D2D）时忽略 allowBackup、照样迁移，false 只关掉云备份等其他途径；targetSdk ≥ 31 的普通（非特权）应用只在 debuggable 时才能 adb backup，不看 allowBackup
- 〔做法第 3 步〕鸿蒙备份恢复的元数据资源配置文件（module.json5 的 metadata 引用的 profile，如 backup_config.json）里，allowToBackupRestore 默认为 false，不写就不允许备份恢复
- 〔原因 / 做法第 2 步〕windowSoftInputMode 的调整方式未指定（adjustUnspecified，缺省）时，系统按窗口内容里有没有能滚动内容的视图在 resize 和 pan 之间自动选择，有就 resize。adjustResize 不缩小 activity 窗口本身（PhoneWindow 把它的 fitInsetsTypes 设为 0），而是把输入法 insets 并进系统窗口 insets，由框架的内容根按它补 padding；窗口 decorFitsSystemWindows 为 false 时（代码调了 setDecorFitsSystemWindows(false)，或在 Android 15（API 35）起的系统上 targetSdk ≥ 35 被强制 edge-to-edge），框架不按这些 insets 适配内容，只原样交给内容视图，应用自己不处理时内容不随输入法收缩。SOFT_INPUT_ADJUST_RESIZE 的注释另写窗口带 FLAG_FULLSCREEN 时忽略 adjustResize、保持全屏不缩小；android-36.1 的 InsetsState 对 FLAG_FULLSCREEN 只从这组 insets 里去掉状态栏、输入法 insets 仍在，两者说法不一致
- 〔做法第 2 步〕ViewRootImpl 在首次遍历、以及窗口里有视图在可见与 GONE、INVISIBLE 之间切换后的那次遍历时判定：调整方式为 unspecified 时，已登记的滚动容器里只要有一个 isShown() 就取 SOFT_INPUT_ADJUST_RESIZE，否则取 SOFT_INPUT_ADJUST_PAN，并把结果写回窗口的 softInputMode（输入法服务按它判断是否自动弹软键盘）；其间没有可见性切换时不重新判定
- 〔做法第 2 步〕没有显式设 android:isScrollContainer 的视图，构造时属性或样式里开了竖直滚动条（scrollbars 含 vertical）就被设为滚动容器，挂到窗口上时登记；之后代码再用 setVerticalScrollBarEnabled 打开竖直滚动条不会补登记（要另调 setScrollContainer(true)）；平台样式 Widget.AbsListView（ListView、GridView 的父样式）和 Widget.ScrollView 都设了 scrollbars=vertical
- 〔原因 / 做法第 2 步〕windowSoftInputMode 的 stateUnspecified（0）是缺省：软键盘状态未指定，由系统按它认为最合适的方式处理。输入法服务的规则（android-9.0.0_r61、13.0.0_r84、16.0.0_r4 相同）：窗口获得焦点时，获焦视图是文本编辑器（onCheckIsTextEditor 为 true，如 EditText）、窗口调整方式为 adjustResize（unspecified 被 ViewRootImpl 推成 resize 的也算）或屏幕尺寸达到 large、且是前进导航进入这个窗口，三条都满足才自动弹出软键盘；调整方式不是 adjustResize（如 adjustPan、adjustNothing）的窗口在小于 large 的屏幕上，即使 EditText 获焦也不自动弹；另外，回到上次软键盘开着、仍由输入框获焦的窗口时，16.0.0_r4 会恢复显示软键盘
- 〔做法第 2 步〕AdapterView 的 adapter 为 null 或条数为 0（且不在过滤模式）时把自己设为不可获焦（focusable、focusableInTouchMode 都关）；有数据时按应用期望的可获焦状态设置。首屏焦点由 ViewRootImpl 在首次遍历时分配：targetSdk < 28、或窗口不在触摸模式时，窗口里还没有焦点就调 restoreDefaultFocus（先给 focusedByDefault 的视图，否则按 FOCUS_DOWN 给布局顺序里第一个可获焦视图）；targetSdk ≥ 28 且在触摸模式时（AOSP 缺省 config_defaultInTouchMode 为 true，手指操作后也是触摸模式）不自动分配，只有布局里的 <requestFocus/> 或代码 requestFocus 让视图获焦。之后有视图变得可获焦（如 AdapterView 有了数据）时，ViewRootImpl.focusableViewAvailable 也只在同样两种条件下、窗口里还没有焦点时把焦点给它
- 〔原因 / 做法第 2 步〕安卓上未声明 windowSoftInputMode、布局里 EditText 前只有一个由 adapter 填充的 ListView 的 ListActivity，清数据冷启动、列表为空时 EditText 获焦并弹出软键盘；有记录时 ListView 获焦，不弹软键盘
- 〔原因 / 做法第 2 步〕鸿蒙冷启动时，在窗口获焦（WINDOW_ACTIVE）之前对 TextInput 请求焦点，输入框报告 focused=true，但不绑定输入法、不弹软键盘
- 〔原因 / 做法第 2 步〕UIContext.setKeyboardAvoidMode 不调用时为 KeyboardAvoidMode.OFFSET；OFFSET（0）是布局整体上移，RESIZE（1）是布局尺寸缩小
