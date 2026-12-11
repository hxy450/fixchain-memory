# 源 Activity 因配置变化重建时，Stage 按实际时序重放恢复、View 与 Compose 首次进入

ID：`lesson-ec1aa004d7be04b7b108` · 版本：7

[本主题](index.md)

## 何时使用

源 Activity 未接管本次配置变化，屏幕方向允许翻转，或语言、深浅、字号、显示密度会改变。旧窗口直接 show 对话框，或 onCreate 按 getLastNonConfigurationInstance 或 getLastCustomNonConfigurationInstance 是否为空分流。目标只在冷启恢复、旋转仍留浮层，或用单例存在掩盖本次进入参数。 清单只写 screenSize 而未接管 orientation 的横竖切换、旧窗口还有活跃 Surface 渲染，以及点击监听直接换视图背景且无恢复规则时也适用。 源 DialogFragment 用 setter 注入参数或回调，目标只标“托管保留”，或重建规格没有 onCreate(savedInstanceState) 与 onResume 的效果时也命中。 目标在每次 onConfigurationUpdate 无条件重放，尤其是冷启或重放里还会设置应用语言时，也命中。 源 Compose 的副作用读约束、配置或 onCreate 写入的状态，目标规格写成键没变所以转屏不算，或重放消息先让订阅方判定再写状态时也适用。

## 适用情境

用于 Stage 页面继续存活时复刻 Android 新实例的用户可见结果，包括无动态文案的静态列表和直接 show 的弹窗。区别配置重建、首次进入、普通重新路由和前后台可见切换。 对 Stage 将应用自身的设置回调与有效配置变化区分开。 Compose 分支含首次组合、保存状态与实际 ViewModel 留存。

## 例外与边界

- 源已接管本次 configChanges 并保留 Activity 时执行其 onConfigurationChanged 更新。固定方向只排除相应旋转分支，普通区域变化只改几何。托管弹窗或应用自行持久化并重开弹窗时按源恢复条件，已有等效时序沿用。
- 源仍在同一组合中或主动接管该次配置时，按其实际键、读写和测量更新。不确定的冷启回调时序以已验证的用户可见结果判定。

## 原因

配置重建的旧窗口被移除，只有经保存恢复或非配置保留通道移交的状态会进入新实例。单例跨正常路由存活，拿它代表重建会吞掉新进入参数；目标页常驻则会留下旧浮层、资源与布局。 运行中的旧 Surface 线程可在销毁前后触发源可见故障；仍常驻的目标也可能把重建后应恢复到布局初值的外观带过去。 托管打开态可以恢复，框架新实例仍按参数、保存状态和普通字段初值工作。直接沿用旧实例会留下原按钮或原数据，也会遗漏新 Activity 的启动和恢复副作用。 应用自身的语言设置链可能在同一调用栈通知 onConfigurationUpdate，若基线未就绪或在副作用之后才更新，重复回灌可使冷启动栈溢出。 新 Activity 的首次组合建新槽并读到新约束，键未变化仍可执行。把源代码行序当成首次组合的执行序会让计数提示提前或延后，漏掉布局副作用会让转屏后继续沿用旧尺寸。

## 做法

1. Stage 启动或重放会套语言时，调用前记有效配置基线，回调仅在真正变化时先更新基线再重放。按实际 screenOrientation、configChanges 及运行版本判定每种变化；横竖方向变化时只有 screenSize 仍缺 orientation。旧窗持有 SurfaceView 时先按运行中或已结束判源是否能进入新实例；看见目标仅保弹层或漏重建动作时，分窗体打开态、实例字段、恢复输入与生命周期副作用逐项列出。再列直接 AlertDialog.Builder.show()／Dialog.show() 且无重开规则的浮层、可保存的状态、专门保留对象和值由布局重建的视图属性。 源 Compose 的 BoxWithConstraints 约束被 keyed effect 读取，或 onCreate 中 setContent 后写入组合内会读的状态时，把首次进入与同一组合的重组分开，按第 6 步排实际顺序。
2. 正常路由进入按实际 mode、参数和源对象选择逻辑初始化，即使已有旧单例也执行新建或续用各分支。只在本次配置变化确实模拟源重建且有源会移交的对象时，复用当前对象并沿源规则跳过启动参数。没有移交对象仍执行源缺省入口。
3. 在第一次可触发配置回调的语言设置之前，从当前 UIAbility context.config 记录源重建所依赖的有效配置快照。UIAbility.onConfigurationUpdate 对照这份基线，只纳入源相关的 language、colorMode、direction、fontSizeScale、fontWeightScale、screenDensity、mcc/mnc 等字段，缺省字段合并已有有效值；同一有效语言用两端同一归一规则，源只按基础语言区分时比较语言子标签，源按脚本、地区取资源时保留这些差异。快照相同直接返回，有实际变化时先存新基线再合并通知和执行重放。若用 ApplicationContext.setLanguage 主动应用语言，按主线程窗口与页面已加载的时机调用；同一基线守卫也用于重放中的同步回流。
4. 源显示密度变化会重建时，另用 display.on('change') 监听当前屏，按显示 ID 取 densityPixels 并比较，变化时重算从窗口 px 换算的缓存 vp 避让值，送到同一重建入口。监听拥有期结束用 display.off 注销。 源旋转重建而目标可从根容器可靠地区分方向时，也可用 onAreaChange 的宽高转向送入同一入口，初次只记方向，键盘和分屏的纯区域改变不计作旋转。 源重建时首次组合确实按新内容宽度重算而目标页常驻时，从实际测量容器的 onAreaChange 在初次有效测量和等价变化中宽度确实改变时按新宽重算，原业务键变化仍照常触发，格数或结果相同沿源的同值守卫。
5. 按源时序关闭随旧窗消失的非托管弹层，保存可恢复的局面，重建未保存的临时输入和界面，再按源规则恢复。DialogFragment、Activity.showDialog 或 DialogPreference 确由管理方恢复时保留重显与正常关闭规则；只做过未保存的 setBackgroundResource 时恢复新布局或初始化外观。
6. 先按源实际时序执行新 Activity 的 onCreate（含 savedInstanceState 和 setContent 后的同步写入）、onStart、onResume 的可见副作用。源先构造 View 再 load 时照该顺序；新 Activity 首次挂载标准、尚未附窗的 ComposeView 时，首次组合读取在 onCreate 返回后的已有值，目标重放在发布给组件的同步通知前完成相应写入。首次组合按新约束初始化普通 remember 并重跑 LaunchedEffect、DisposableEffect，LifecycleEventEffect(ON_CREATE) 按实际 owner 已达到状态时的补发位置重放，不把同一组合中键未变的规则套到重建。逐页重读配置相关的文案和颜色，重算布局、命中与安全区后重绘；正常回前台走已有恢复路径。
7. 源横竖切换在活动渲染中已实测因 lockCanvas 无画布且绘制未判空退出，且规格要求保留时，旋转入口先执行该 Surface 失效的退出分支；只有源继续重建的分支才关旧弹窗、按新窗口尺寸和仍有效参数重建视图与循环。
8. 对由管理器重新构造的 DialogFragment 按新实例执行 onCreateDialog。按 arguments、显式保存恢复、视图自存状态和实际重绑恢复内容，未移交的 setter 字段取初值。默认列表、标题、按钮按新实例的有效数据和监听重新绑定，源监听缺失且按钮默认关闭时仅关闭，已自存且可恢复的文本保留。 源既恢复已开弹窗，又在新宿主的创建分支因原 Intent 另开一次时，两条入口均按源的次序呈现。

## 可选检查

- 核打开非托管浮层后旋转会关闭且宿主列表仍在，源支持的配置变化也刷新缓存。另核已有旧会话时正常新建仍应用新参数，而配置重建继续保留当前局面。
- 分别打开带运行中和已结束状态的源页旋转，再在改过一次背景的源页旋转；核实际退出或重开与布局初始背景。
- 弹窗打开时触发一次真实重建配置，逐项比文本、默认列表和按钮；对有明确重读、状态复位、按 Intent 重开的入口，核恢复后的显示及下一次业务动作。
- 测试有已存应用语言的冷启及真正修改语言或主题。相同有效配置的同步回调应在重放前返回，真实变化只按相关域执行一次。
- 对照两种实际横竖布局宽度和回转后的计算结果。对先写计数后判定的分支分别记录冷启与连续配置重放的命中边界。

来源支持：9 张卡 · 已知 5 次迁移（部分未记录） · 已知 5 个应用（部分未记录）

## 来源（按需复核）

- [case-69a2766b2050118ebd5a](../../../store/cases/case-69a2766b2050118ebd5a/6d5ac1c6e6d2ab3eae9fdfa84fcbe2a5898f18f062dd05c39baed1dcb8862237.json) · 结论：diagnosis, recommendation:1
  卡片版本：`6d5ac1c6e6d2ab3eae9fdfa84fcbe2a5898f18f062dd05c39baed1dcb8862237`
- [case-6e71bead39034fb1d84f](../../../store/cases/case-6e71bead39034fb1d84f/c8b4957e633b96abdda726cad3c1317747814e18b8e7fc6902c32e7c34d368d9.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`c8b4957e633b96abdda726cad3c1317747814e18b8e7fc6902c32e7c34d368d9`
- [case-a95e51b69844d2f11187](../../../store/cases/case-a95e51b69844d2f11187/e42f6a772e92b6a946bc742efe37a90c306ee4b738af14df8d8becac10594761.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`e42f6a772e92b6a946bc742efe37a90c306ee4b738af14df8d8becac10594761`
- [case-aac91310ef7e70c88957](../../../store/cases/case-aac91310ef7e70c88957/e9dea16e5f5fff626689b42b7d8863682b54ad4e947f2648c138ea8820cee70c.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:5, recommendation:6
  卡片版本：`e9dea16e5f5fff626689b42b7d8863682b54ad4e947f2648c138ea8820cee70c`
- [case-b99e7061a74e82b731f3](../../../store/cases/case-b99e7061a74e82b731f3/f12a65132c4acbc8fdba01b0f8f225d439bcb9807cf4d66d5048269d53bd1c24.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`f12a65132c4acbc8fdba01b0f8f225d439bcb9807cf4d66d5048269d53bd1c24`
- [case-d3f1bcc562a64e5f56f7](../../../store/cases/case-d3f1bcc562a64e5f56f7/5c0afd723a88fe2ebd2bd100b43aeab602cd42264e70eb03e30e4e9cb7ea012f.json) · 结论：diagnosis, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`5c0afd723a88fe2ebd2bd100b43aeab602cd42264e70eb03e30e4e9cb7ea012f`
- [case-d7e5a2d2f2014ce7f39c](../../../store/cases/case-d7e5a2d2f2014ce7f39c/050e1d9c3d8b39b8081f47302db26fb62929efdf9cdf67eb98f4f7557f53685a.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`050e1d9c3d8b39b8081f47302db26fb62929efdf9cdf67eb98f4f7557f53685a`
- [case-dd1e7cc2d529146faabb](../../../store/cases/case-dd1e7cc2d529146faabb/bb320f0bef54701d104cd64c5cf1049189471bc643fc7c70bc851fe92f24a573.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`bb320f0bef54701d104cd64c5cf1049189471bc643fc7c70bc851fe92f24a573`
- [case-f879e05d3c9a16396341](../../../store/cases/case-f879e05d3c9a16396341/69fa6f457f66c6ff881053653eea36550ebf3f4dae7c5dcc206a8258a65007ef.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`69fa6f457f66c6ff881053653eea36550ebf3f4dae7c5dcc206a8258a65007ef`
