<!-- lesson-87a49ae6bc4b4bd5eeef · 由 lesson-2986423250986124d039 那组卡重新归并 · 新建 -->

# Android 用 TaskStackBuilder 合成任务栈、目标只压一页时，按完整路径清栈重建，从非根页验返回

## 何时使用

提取跳转规格或为共享入口接线时，源端实际启动 TaskStackBuilder 合成的同应用任务，目标用单个 Navigation 和 NavPathStack 承载，规格或实现把跳转写成在当前栈上追加目的地。

## 适用情境

抽屉、菜单等入口可由多个宿主页发起，或由外部入口发送构建器生成的 PendingIntent。源代码用构建器按目标展开父 Activity 链或显式排列 Intent，各项成功进入同一个被启动的任务。

## 例外与边界

- 只有清单父项声明、普通 startActivity 或同任务 Up 路径时，按该调用自身的返回契约接线。
- 源端会把后续 Intent 启到另一个任务时，按实际的任务归属和各自返回路径建模。

## 原因

合成栈由待启动的 Intent 序列决定，首项匹配到已有任务时会清除该任务的旧页面。NavPathStack 上单次入栈会保留来源页及其下方历史，从恰好只剩栈根的入口发起时可能看不出差异。

## 做法

1. 认准实际批量启动的 TaskStackBuilder（直接 startActivities 或发送其 getPendingIntent）和目标单栈中仅追加目的地的写法，按完整 Intent 序列重建。已有等价的完整栈重建时保留。
2. 依构建器调用顺序列页面及入参，addNextIntentWithParentStack 先按目标声明展开祖先到直接父项的序列，再追加目标，addParentStack(类或组件) 只加入父链，addNextIntent 只追加给定项。兼容实现回退到 android.support.PARENT_ACTIVITY 时按该元数据展开，目标确无父项时父链为空，addParentStack(activity) 取得运行时直接父 Intent 时按它展开上级并把它放在这段父链末尾。
3. 规格写清底到顶的完整栈、逐次返回的落点和到根后的行为，用从非根宿主页发起的路径验共享入口。已有规格写成单次追加时，按源端 Intent 序列纠正实现并回写规格。
4. 在已绑定的 NavPathStack 上连续调用 clear，再按序用 pushPathByName 压入已注册的页面及对应参数。序列首项已是单栏可见的 Navigation 首页时，让它留在栈外，只压其余项，首项由栈内 NavDestination 承载时随序列压入。
5. API 11 起，要求无转场时给 clear 和每次 pushPathByName 传 false，允许转场时传 true 或省略，API 10 省略 animated。直接启动在对应跳转时重建，延迟启动在收到对应请求且路由宿主已就绪时重建。
6. 返回到合成栈底时，按源端已确认的退出、退后台与实例态行为接回根页返回。栈底是 NavDestination 时，在它的 onBackPressed 中接回该行为，处理完毕返回 true。

## 可选检查

- 从非根宿主页发起，用 dumpsys 核对 Android 的任务栈，用 NavPathStack.getAllPathName() 核对目标的栈内顺序，再逐次按返回，确认沿合成路径退回，走到栈根后下一次返回符合源端表现。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 SDK 源码 android-36.1、AOSP android-16.0.0_r4；AndroidX Core 1.0.0 和 1.19.1；Support Library 24.2.0、27.1.1 和 28.0.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 3 步〕Android 从非根页经 TaskStackBuilder 启动具有一级父 Activity 的同任务目的地时，设备上的任务栈为 [父页, 目的地]，从目的地首次按返回落到父页。
- 〔原因 / 做法第 1、3 步〕单个 Navigation 已停在非根页时，在其 NavPathStack 上仅追加目的地，设备上从目的地首次按返回会回到发起页。
- 〔标题 / 何时使用 / 做法第 1、2 步〕框架 TaskStackBuilder 的 addNextIntentWithParentStack 根据显式组件或解析所得组件调用 addParentStack，再追加目标 Intent。addParentStack(Class 或 ComponentName) 按各级 parentActivityName 将父项从最上层祖先到直接父项插入构建器当前末端，确无父项时该段为空，addNextIntent 则仅追加传入项。
- 〔适用情境 / 做法第 2 步〕核对过的 AndroidX Core 和 Support Library 版本中，组件重载沿 NavUtils 解析并以祖先到直接父项的顺序构造父链，在可用且有值时优先取 ActivityInfo.parentActivityName，取不到时才回退到 android.support.PARENT_ACTIVITY，二者均无时这一级没有父项。
- 〔做法第 2 步〕addParentStack(Activity) 在框架版读取 Activity.getParentActivityIntent()，在核对过的兼容版优先读取 SupportParentable.getSupportParentActivityIntent()，取不到时走 NavUtils。取得有效的直接父 Intent 后，构建器先添加该父组件的祖先，再追加该 Intent 及其原参数。
- 〔原因 / 做法第 1、3 步〕框架 TaskStackBuilder.startActivities 启动非空序列时，复制首个 Intent 并加上 FLAG_ACTIVITY_NEW_TASK、FLAG_ACTIVITY_CLEAR_TASK、FLAG_ACTIVITY_TASK_ON_HOME，后续项保留原标志。第一个 Intent 对应预定任务栈底，最后一个对应预定栈顶。
- 〔原因 / 做法第 1、5 步〕核对过的 AndroidX Core 和 Support Library 版本中，TaskStackBuilder 实际批量启动 Intent 序列时，首项带 FLAG_ACTIVITY_NEW_TASK、FLAG_ACTIVITY_CLEAR_TASK、FLAG_ACTIVITY_TASK_ON_HOME。生成多 Activity PendingIntent 的分支也用同一组首项标志，序列在 PendingIntent 被发送时才启动。
- 〔何时使用 / 做法第 1、5 步〕框架 TaskStackBuilder.getPendingIntent 把首项带 FLAG_ACTIVITY_NEW_TASK、FLAG_ACTIVITY_CLEAR_TASK、FLAG_ACTIVITY_TASK_ON_HOME 的 Intent 数组交给 PendingIntent.getActivities，系统在该 PendingIntent 被发送时依次启动这些 Intent。
- 〔原因 / 例外与边界 / 做法第 3 步〕首项 Intent 带 NEW_TASK 和 CLEAR_TASK 且命中可复用任务时，Android 清除该任务原有 Activity（系统 task overlay 除外）再放入新根。批量启动中上一项成功启动且与调用方同 UID 时可作为下一项的来源，否则框架可给下一项追加 NEW_TASK，后续 Intent 的标志与 Activity 启动模式也影响归属。带 NEW_TASK 和 TASK_ON_HOME 的新任务按 Intent 契约放在已有 Home 任务之上，应用未覆写返回行为且按返回退出该任务时落到系统首页。
- 〔例外与边界〕应用未覆写 Activity.onNavigateUp 时，有父 Intent、任务亲和性非空且 shouldUpRecreateTask 返回 true 会经 TaskStackBuilder 启动合成栈，shouldUpRecreateTask 返回 false 则调用 navigateUpTo。没有父 Intent 时 onNavigateUp 返回 false，有父 Intent 而亲和性为空时只结束当前 Activity。普通 Activity.startActivity 发送单个 Intent，父链由实际调用构造。
- 〔做法第 4、5 步〕ArkUI Stage 模型的内置 NavPathStack 自 API 10 支持 clear，当前声明为 clear(animated?: boolean): void，清除与其绑定的 Navigation 路由栈里所有页面。animated 自 API 11 支持，省略或传 true 支持转场，传 false 关闭转场。
- 〔原因 / 做法第 1、4、5 步〕ArkUI Stage 模型的内置 NavPathStack 自 API 10 支持按名入栈，当前声明为 pushPathByName(name: string, param: unknown, animated?: boolean): void，将已注册的 name 所指页面及参数追加到栈顶。此重载的 animated 自 API 11 支持，省略或传 true 支持转场，传 false 关闭转场。连续调用栈操作时 Navigation 显示最终的栈操作结果。
- 〔做法第 4 步〕Navigation 单栏显示且 NavBar 可见时，NavBar 是栈外首页，路由栈清空时显示它。若首页以压入 NavPathStack 的 NavDestination 承载，清栈会移除该栈内页面。
- 〔做法第 3、6 步〕ArkUI Stage 模型中自 API 10 提供 NavDestination 的 onBackPressed(callback: () => boolean): NavDestinationAttribute，绑定的导航栈有内容时点击返回触发，回调返回 true 表示接管返回，返回 false 走上一级的默认回退。
- 〔做法第 3 步〕ArkUI Stage 模型的内置 NavPathStack 自 API 10 提供 getAllPathName(): Array<string>，按从索引 0 开始的顺序返回全体栈内 NavDestination 名称。
