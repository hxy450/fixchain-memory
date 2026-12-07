# app/entry

入口 Ability 与应用级配置：onCreate/onDestroy 中基础设施的显式初始化时机、需要补上的平台级守护，系统配置变化（源 Activity 未声明 configChanges 时的重建语义，含旋转、非托管对话框与 NonConfigurationInstance 取回）在 onConfigurationUpdate 与页面中的承接与跟随系统字号的 configuration，以及 module.json5 中入口 Ability 的 skills（深链、App Links 的 domainVerify）声明、桌面快捷方式（shortcuts）声明与外部 Want 的入口分支；冷启动首帧前按偏好同步恢复主题的时机；进程回收后页面栈恢复（setRestoreEnabled、restoreWindowStage、recoverable）；AndroidManifest 各 intent-filter 到 skills 的逐条映射与入口载荷键；System.exit 式重启迁为 restartApp 并携带界面状态；被第三方拉起并回传结果的入口（terminateSelfWithResult 单一出口）、singleton 入口经 onNewWant 收到的新请求的观察与重放、外部一次性请求在设备就绪回调中消费；setContent 组合副作用与 onCreate 语句的执行先后，配置回调按真实变化把关（应用自设语言会回灌）；外部拉起参数转交给多布尔取 OR 的模式开关时的实参来源

[上一级](../index.md)

## 本级经验

- [System.exit/killProcess 式“重启”迁为 ApplicationContext.restartApp，并携带系统原本重建的界面状态](lesson-0880ecd4fe9a29885ba7.lesson.md)
  - 时机：规格提取与入口实现阶段，为源端进程退出类调用（System.exit、Runtime.exit、Process.killProcess）确定目标行为与状态保留要求时（方法注释或调用点表明意图是重启）
  - 情境：源方法注释或调用点表明意图是重启（语言切换、数据恢复或重置后、导入完成通知点击），实现只有 System.exit(0)；源前台进程被杀后，Android 按残留任务栈重建 Activity 并交回 savedInstanceState（抽屉开合、列表位置、搜索条件等）；目标在 UIAbility.terminateSelf 与 ApplicationContext.restartApp 之间选择。
  - 例外：调用点的用户可见终态就是离开应用（如“退出”菜单、上报后结束的致命错误处理），或调用时应用已在后台、没有前台任务可重建的，按退出处理，不改成 restartApp。
- [intent-filter 逐条映射为 module.json5 skills：有对应 action 的不合并，载荷键不自造，源端没有的不加](lesson-a23ad0b53c75e49ca117.lesson.md)
  - 时机：规格提取阶段把 AndroidManifest 的 intent-filter 与入口 Intent 载荷翻成 module.json5 skills 与 Want 参数契约时；接线阶段按笔记或 skill 参考给出的片段修改 skills 时；集成阶段在入口 Ability 实现外部 Want 的参数解析时
  - 情境：源 Activity 声明多条 intent-filter（SEARCH、VIEW 自定义 scheme、SEND/SEND_MULTIPLE */*、PROCESS_TEXT 等），入口分发读取 Intent.EXTRA_* 键，并可能在初始化或验密门之后才处理 Intent；目标为 UIAbility 的 module.json5 skills（actions、entities、uris，分享目标需 utd 与 maxFileSupported）与 Want parameters、systemShare 载荷；skill 参考或交接笔记可能给出“调用某系统能力须声明某 skill”的片段。源端 MAIN/LAUNCHER 对应的入口 skill（ohos.want.action.home 加 entity.system.home）留在入口 Ability 上，不在“源端没有的不加”之列。也包括集成者在入口 Ability 解析第三方拉起 Want 的 extras：多个键表达同一选项、源端按固定顺序短路判定，且取值限定在少数几个值。源端某条 intent-filter 的 action 在鸿蒙没有对应值（如 PROCESS_TEXT）时，不自造 ohos.want.action.* 字符串当作已映射（skills 的 actions 收任意字符串，写错也不报错），在规格里写明鸿蒙没有对应入口。
- [ohos.ability.shortcuts 挂在承载快捷方式的 UIAbility 的 metadata 下，不追加到 module 级 metadata](lesson-67118603fcc769a5edc9.lesson.md)
  - 时机：配置实现阶段，在 module.json5 中挂载桌面长按快捷菜单（ohos.ability.shortcuts）时；构建后长按不出菜单或快捷方式条目变少时；编译门报 module.json5 schema 不允许某字段时；只管源端清单静态声明的快捷方式，不含运行时动态添加的
  - 情境：把 Android App Shortcuts 迁为 HarmonyOS 静态快捷方式：在 resources/base/profile 下新建快捷方式配置，并在 module.json5 中用 metadata 引用；module 级已有 metadata 数组（如 client_id），入口 UIAbility 还没有 metadata。把 shortcuts 引用从 module 级挪到 ability 下时，module 级 metadata 里原有的其他项（如 client_id）原样保留，只移走 ohos.ability.shortcuts 这一项。这里管的是源端在清单里静态声明的快捷方式（启动器 Activity 下 meta-data 引用的 shortcuts XML）；源端用 ShortcutManager.setDynamicShortcuts、requestPinShortcut 在运行时添加的动态或固定快捷方式不属于这份静态配置，不在这条范围内。 也包括规格或笔记凭记忆给出 module 级 shortcuts 数组，构建 schema 报 propertyName shortcuts 不允许，编译门准备删掉整块并记缺口。
- [onCreate 里 setContent 挂的 Compose 组合副作用晚于 onCreate 其后的全部语句执行：读写先后按运行顺序定，不按源码行号](lesson-97966205ebe707e2e535.lesson.md)
  - 时机：规格提取阶段确定源端 onCreate 语句与 setContent 内组合副作用对同一状态的读写先后、首启边界样例时；实现阶段排列首启或配置变化重放里的读写次序，或在契约注释里规定先后时
  - 情境：源 Activity 在 onCreate 中 setContent 挂载 Compose 内容，组合内用 LifecycleEventEffect(ON_CREATE)、LaunchedEffect、DisposableEffect 读取持久计数或状态，而 onCreate 在 setContent 之后还有写同一状态的语句（如启动计数自增）；目标要显式排列首启或重放里的读写次序，上游规格或契约注释可能只凭行号写“先判后增”。
- [onNewWant 收到的新 Want 交给已显示的页面时，用回调或可观察状态立即消费：应用已在前台时 onPageShow 不会触发](lesson-804f78850da3336f6216.lesson.md)
  - 时机：入口接线阶段，决定 UIAbility.onNewWant 收到的新 Want（通知点击、深链、分享）由页面在什么时机消费并驱动导航时
  - 情境：源 Activity 以 singleTop/singleTask/singleInstance 复用实例，在 onNewIntent 或 addOnNewIntentListener 里新 Intent 一到就解析并导航（如点通知直接打开对应条目）；目标入口 UIAbility 为 singleton，onNewWant 把解析结果写进 AppStorage 或共享队列，准备由根页面在 onPageShow 里读取。
  - 例外：onNewWant 也会在不带新请求的场景触发（如实例已存在时从桌面图标再次进入、系统把已有实例调回前台）：Want 里没有源端载荷键时不触发导航，照原有页面栈停留
- [入口 Ability 按应用自定义的提醒标记（专用 URI 前缀或参数）识别通知点击，不用 want.uri 是否 undefined 区分普通启动](lesson-093cd8135633a73be55c.lesson.md)
  - 时机：入口实现阶段，在 UIAbility 的 onCreate/onNewWant 解析器里区分提醒（通知）点击入口与普通桌面启动，并决定何时弹失效提示时
  - 情境：源端只在启动 Intent 带专用 extra（如通知任务 ID）时进入通知分支；目标让提醒 WantAgent 带自定义 URI（如 &lt;scheme&gt;://reminder/&lt;id&gt;）与参数打开同一个 EntryAbility，每次 onCreate/onNewWant 都调用解析器，判为无效的入口会弹提示或面板。
- [把入站解析结果转交给多个布尔取 OR 的模式开关时，每个实参取自解析结果：缺字段复用已算好的总标志或传 false，不用字面量 true 占位](lesson-04411c75e623ea82281d.lesson.md)
  - 时机：跨切片接线阶段，在入口或页面冷启动处理器里把已解析的外部拉起参数转交给持久化等全局模式开关接口时
  - 情境：源端按外部 Intent 是否携带某几个 extras 关闭持久化等全局模式（任一存在即关闭），桌面图标普通启动不带这些 extras、保持默认；目标的入站解析状态已算好总标志，页面上的转交接口却按多个布尔参数取 OR，解析状态里缺其中某个字段。
- [深链 intent-filter 迁移时声明 module.json5 skills（App Links 加 domainVerify），用隐式 Want 验收](lesson-d77baa7494930d485425.lesson.md)
  - 时机：入口与导航接线阶段，把源端 Activity 的 VIEW/BROWSABLE intent-filter 迁成 UIAbility 的 Want 接收与路由解析时；以及规格提取阶段描述深链映射时
  - 情境：源 AndroidManifest 在启动 Activity 上声明 VIEW+BROWSABLE、http/https 与固定 host 的 intent-filter；目标 module.json5 的入口 Ability skills 仍是脚手架默认的 HOME 一项。 也包括 intent-filter 带 android:autoVerify="true"（App Links），或决策写明 https 由域名校验的 App Linking 承载。也包括导航图 navDeepLink 的 uriPattern 或分享/复制链接由常量拼接（如 "$baseUrl/item/{id}"），深链规格的源码锚点没有列入 AndroidManifest。也包括 scheme 常量定义在外部库里、仓库内看不到取值。
- [源 Activity 为 standard、目标入口为 singleton 时，onNewWant 送达的外部请求要被已存在页面观察并重放](lesson-dc66a65d3ec6e3619046.lesson.md)
  - 时机：规格提取与入口接线阶段，确定第三方拉起请求（拍摄、选择等带结果回传的 Want）在已运行实例上的承接方式，以及设计 Want 快照的写入点与消费点时
  - 情境：源 Activity 未声明 launchMode（standard）且没有 onNewIntent，每次外部请求都新建实例、在 onCreate 一次性读取 Intent extras 并经自己的结果通道回传；目标沿用 singleton 入口 UIAbility，新 Want 经 onNewWant 到达已运行实例，Want 解析写进共享快照，页面或 ViewModel 只在构造时读取一次。
  - 例外：每次外部请求已由独立的 multiton Ability 实例承接、每个实例只处理自己的 Want 时，不需要本条的重放与失效处理；onNewWant 不只在外部拉起请求到达时触发：用户把已在后台的实例切回前台、showAbility 等场景也会触发，这时传入的 Want 不带新的拉起请求；只有 Want 里确实带有新请求（action、请求参数）时才递增修订号并结束旧请求的工作，不带新请求的 onNewWant 要保留进行中的采集、录制和旧请求的结果通道
- [源 Activity 未声明 configChanges 时，旋转（未被 screenOrientation 锁定）、语言、深浅色、字号、显示大小变化都会重建它：目标 UIAbility 与页面不重建，逐页按源端重建时序显式处理——直接 show() 的非托管对话框关闭、托管对话框以新实例重显（setter 注入的监听与参数丢失）、文案与一次性状态刷新、新实例 onCreate/onResume 的可见效果重放；configChanges 不含 orientation 时旋转同样重建](lesson-94715d0df4c03a8fb5a5.lesson.md)
  - 时机：规格提取阶段把 Activity 生命周期回调与 Manifest 属性映射为目标生命周期契约时；实现阶段接线 UIAbility、页面生命周期，以及资源文案与一次性状态的缓存时；为只有静态列表与弹窗的页面写配置变化行为时
  - 情境：源 Activity 在 AndroidManifest 中未声明 android:configChanges，实现了 onSaveInstanceState/savedInstanceState 恢复分支，或在 View 构造、onSizeChanged、绘制时读取资源文案与 firstRun 等一次性状态；目标 HarmonyOS UIAbility 在语言、深浅色、字号、显示大小变化时不重建，只回调 onConfigurationUpdate 或发出 display 'change'。 也包括页面用 AlertDialog.Builder.show()/Dialog.show() 直接弹出非托管对话框（不经 DialogFragment、showDialog 或 DialogPreference），目标用页内状态驱动的浮层承载，页面没有动态文案。 也包括 configChanges 已声明但不含 orientation（如只写 screenSize），Activity 持有 SurfaceView 与自建渲染线程，监听器里用 setBackgroundResource/setImageResource 等代码设置界面状态。 也包括源界面是 Compose（setContent），组合内以 LaunchedEffect(key)、remember 或 BoxWithConstraints 读取窗口约束做一次性计算（如按宽度算格数、列数），ViewModel 跨重建存活；目标在启动或重放中调用设置应用语言的接口（setLanguage、setAppPreferredLanguage）；页面用 getStringSync 等把资源文案取成字符串存进状态。不论源端是 View 还是 Compose，跨重建保留的东西不在复位和重放范围：ViewModel 里的数据、onRetainNonConfigurationInstance 或保留实例的 Fragment 持有的对象、onSaveInstanceState 与 rememberSaveable 存下的值，重建后仍是原值，目标对应的状态保持不动；要复位的只是 Activity 字段、代码设置且未存档的视图属性和非 Saveable 的 remember。
- [源 Activity 的 SEND 分享接收入口（standard 启动、无 onNewIntent）映射为独立 multiton Ability：skills 用 sendData 加 utd 声明，结束只 terminateSelf 本实例](lesson-51651155ed8226212e55.lesson.md)
  - 时机：规格提取与入口配置阶段，把源端 ACTION_SEND/SEND_MULTIPLE 接收入口映射为目标 Ability 的实例形态、module.json5 skills 声明与结束范围时；接线阶段给入口 Ability 加分享解析或结束逻辑时
  - 情境：源 AndroidManifest 在某 Activity（常是 LAUNCHER）上另有 SEND + DEFAULT + mimeType（如 text/plain）的 intent-filter，未声明 singleTop/singleTask/singleInstance/singleInstancePerTask（API 31 起），源码没有 onNewIntent，只在 onCreate 读 EXTRA_TEXT 等处理，结束时 finish()。目标工程只有入口 EntryAbility（launchType 默认 singleton），外部数据经系统分享面板送达，接收方用 systemShare.getSharedData 读取。
  - 例外：源 Activity 声明 singleTop/singleTask/singleInstance 或实现 onNewIntent 承接分享：按源端复用实例的语义映射到已有 Ability 的 onNewWant；把分享承接从 EntryAbility 移到独立 Ability 时，只删 EntryAbility 里为分享加的解析、热启动分支和中转事件槽；它的桌面入口 skill（ohos.want.action.home 加 entity.system.home）和 onNewWant 里其他来源的处理保留；新 Ability 的分享 skill 不挂 entity.system.home
- [源端“getLast(Custom)NonConfigurationInstance 为空才按启动参数建立状态”只在配置变化重建时取回实例：目标按“本次是否由配置变化重建”区分，正常进入一律按入口参数分支，不用单例是否存在代替](lesson-ed571550c44efdeb321e.lesson.md)
  - 时机：规格提取与页面实现阶段，翻译源 Activity.onCreate 中“取回保留实例为空才读启动参数”的建局或建状态逻辑时
  - 情境：源 Activity 未声明 configChanges，用 onRetain(Custom)NonConfigurationInstance 与 getLast(Custom)NonConfigurationInstance 跨配置变化保留对象，该对象可能同时是静态单例（只在退出时 destroy）；目标页面不因配置变化重建，单例跨页面常驻，同一页面有多个入口模式（如新开与续局）。
  - 例外：源 onCreate 另外还按 savedInstanceState（进程被回收后重建时非空）恢复状态的，那条路径上取回保留实例同样为空，但它不是“正常进入”：把它单独保留为恢复分支，不并进按入口参数新建的分支
- [源端在入口 onCreate 首帧前按偏好设主题时，目标在 EntryAbility.onCreate 同步读取偏好并在 loadContent 前 setColorMode；恢复函数返回 Promise 而调用方不等待，就是首帧后才生效](lesson-dcb3c5e66dec2d126234.lesson.md)
  - 时机：入口与应用级配置阶段，规格提取或实现冷启动时应用持久化外观设置（深浅色等）的时机，并为启动恢复写移交或接线时
  - 情境：源入口 Activity 在 onCreate 首行（super.onCreate 之前）按 SharedPreferences 同步设置 DayNight 主题；目标 ApplicationContext.setColorMode 是进程态，偏好仓库只提供异步 init；功能规格只写“保存后即时生效”，没有冷启动恢复要求；恢复函数由一个任务写成 async，并以 HANDOFF 交给入口接线者调用。
  - 例外：源端存的是 AppCompatDelegate 的夜间模式整数时按含义对应、不照搬数值：MODE_NIGHT_YES（2）→ COLOR_MODE_DARK（0），MODE_NIGHT_NO（1）→ COLOR_MODE_LIGHT（1），MODE_NIGHT_FOLLOW_SYSTEM（-1）→ COLOR_MODE_NOT_SET（-1，跟随系统）；「跟随系统」不写成浅色；setColorMode 只承接深浅色；源端按偏好切换的是主题色、字号等其他 style 时，首帧前生效的要求照样成立，但目标的承接方式另定，不套用 setColorMode
- [源端在设备或会话就绪回调（如相机打开）里读后即清的一次性入口请求，目标在同类就绪回调消费，不用页面显示时机代替](lesson-49ea8b0d74b224c316af.lesson.md)
  - 时机：规格提取与跨切片接线阶段，为桌面卡片、快捷方式等外部入口置位的一次性请求确定目标消费时点与挂载点时（源端在设备或会话就绪回调里读取并清除该请求；源端在页面创建、恢复时就消费的不在此列）
  - 情境：源端由小部件或快捷入口置位一次性标志，在设备或会话就绪回调（如相机打开后进入 setup）中读取并清除，再按就绪后的分支延时执行；目标把入口分发、页面生命周期（aboutToAppear/onPageShow/onShown）与引擎回调分给不同切片或文件。
- [源端返回栈靠框架在进程回收后重建（rememberNavController、savedInstanceState、Activity 任务栈）时，规格单列“回收后重建”分支：只在系统回收后恢复整栈并保留各页原参数，强停、划掉、覆盖安装后按冷启分流；目标显式开启 UIAbility 恢复与 Navigation recoverable](lesson-b0405a29415547485ecb.lesson.md)
  - 时机：规格提取阶段为宿主 Activity 生命周期与导航容器编写验收项、为“进程回收后重建”铸平台差异决策时；入口装配阶段实现 UIAbility 与根 Navigation 的恢复路由时
  - 情境：源 Activity 在 onCreate(savedInstanceState) 接收存档，或用 Compose rememberNavController + NavHost（以及 Fragment 返回栈）承载页面；源码里没有显式保存代码，进程在后台被系统回收后，返回栈与路由参数由框架恢复。也包括 View 体系的 Activity 任务栈（TaskStackBuilder 建出 \[主页, X\]、页面参数来自 Intent extra）：只有进程被系统回收而任务仍在时框架才重建整栈，重建页拿原始 Intent；强停、从最近任务划掉、覆盖安装、崩溃后任务已清空，再启动走启动页分流。定要恢复哪些页前先看源端清单：声明 android:noHistory 的 Activity 离开即被 finish，不在被重建的栈里；任务根 Activity 声明 android:clearTaskOnLaunch 时，从桌面图标重新进入会把任务清回根页，这条路径也不恢复内页。目标为 UIAbility + Navigation/NavDestination + NavPathStack，页面栈恢复默认不开启；规格可能只写“冷启进入起始页”，或把回收重入合并进每次冷启动。
- [源端靠依赖注入或全局静态工具就绪的基础设施改成需显式 init 的封装后，在入口 onCreate 最早处调用，并确认启动期读写都晚于初始化](lesson-8a881c2e07f80f83447c.lesson.md)
  - 时机：网络、键值存储等基础设施实现与入口接线阶段：新建必须先 init 才能用的封装，或改写 EntryAbility.onCreate、宣告基础层完成时
  - 情境：源端网络 baseUrl 由 DI 模块在注入时带上、键值工具（SpUtils/MMKV 一类）全局静态可用，Application.onCreate 里看不到对应的初始化；目标端改为静态 HttpClient（baseUrl 默认空串）加 NetworkConfig.init()、偏好封装需先传入上下文；入口 Ability 由编排会话维护，Flutter 插件 onAttachedToEngine 等回调里也能拿到上下文。也包括网络层以静态运行期配置承接构建期注入值（configure 写入、未配置即 throw），基础模块不得改入口，启动接线者不知道这条调用义务。在入口补上 init 时，业务服务里原有的 init/configure 调用（如用户切换环境时按新环境重配）照留：它负责运行中改配置，不是重复调用，也不能替代入口那一次。也包括源端数据层每次读写都无条件调用的能力（加解密等），目标由基座在 DAO 留 setter 注入接缝并配恒等或空实现默认值，实现由后续切片注入。模块里还有别的 UIAbility 或 ExtensionAbility（服务卡片、后台服务等）可能不经入口 UIAbility 就被拉起并读写时，只写在入口 UIAbility.onCreate 的 init 在这些路径上不执行，要放到 AbilityStage.onCreate（模块内任何应用组件实例加载前执行）或在每个入口都调用。
- [经桌面快捷方式或通知点击进入的页面：module.json5 快捷方式声明、EntryAbility 的 Want 分支与目标页参数都要有确定写者](lesson-c46f182cf1d01a97e05f.lesson.md)
  - 时机：规格拆分、切片实现与入口接线阶段，迁移源端由外部 Intent（桌面快捷方式、本地通知点击）进入的页面时，包括这些页面在应用内另有菜单入口的情形
  - 情境：源端页面由静态或动态 shortcut、通知 PendingIntent 携带 extras（如 shortId、通知渠道）进入；目标规格把入口配置定为 module.json5 静态声明；页面与切片 worker 的写域不含 module.json5 和 EntryAbility。EntryAbility 的 onCreate、onNewWant 对点桌面图标的普通启动和其他入口同样触发（某些系统场景下实例已存在时也会触发 onNewWant），加快捷方式、通知分支时只认带源端 extras 键的 Want；不带这些键的 Want 照原有启动流程（启动页分流、首页或留在当前页）走，已有的其他 Want 分支原样保留。 也包括源 AndroidManifest 的启动 Activity 用 android.app.shortcuts meta-data 引用 res/xml/shortcuts.xml，目标页同时可从应用内菜单进入，切片写者以“应用内入口可达”把快捷方式对接点记为完成。
- [被第三方拉起并回传结果的入口：setResult+finish 映射为一次 terminateSelfWithResult，最终状态确定后从唯一出口回传](lesson-bd33d8bad29d8f6f5315.lesson.md)
  - 时机：功能实现与接线阶段，移植源 Activity 响应第三方带结果请求（如 ACTION_IMAGE_CAPTURE、ACTION_VIDEO_CAPTURE）的结果回传、输出位置与限制参数时；判定这类入口的平台缺口时
  - 情境：源端以 setResult(RESULT_OK/RESULT_CANCELED, data)+finish() 回传，可能在多处调用 setResult（后一次覆盖前一次，finish 幂等），并按 EXTRA_OUTPUT、时长/大小/质量限制或内联数据分支处理；目标由 Want 拉起，结果经 UIAbilityContext.terminateSelfWithResult 以 AbilityResult 一次性返回。
  - 例外：写调用方给的输出 URI 依赖调用方在 Want 的 flags 里临时授予写权限（FLAG_AUTH_WRITE_URI_PERMISSION）；打开或写入失败时按取消回传，不改写到本应用自选的位置再报成功。；只有经 startAbilityForResult 拉起时结果才会回到调用方；普通拉起的同一入口照样走唯一出口结束，不另写一条只 terminateSelf 的分支。
- [裁定“大字体”是否迁移时看源端是否有随系统字号缩放的文本，而不是有无 fontScale 代码；需要时在 AppScope 声明 configuration 跟随系统字号](lesson-ea965b7baf2488be23cd.lesson.md)
  - 时机：规格的横切能力裁定阶段（i18n、深色、大字体、无障碍）判断系统字号缩放是否迁移时；派发应用身份或应用外壳任务、落定 AppScope/app.json5 的 configuration 时
  - 情境：源应用主体可能是固定 px 字号的 Canvas 自绘，但仍有系统 AlertDialog、Toast、菜单或 sp 单位文本；Activity 是否在 configChanges 声明 fontScale 决定字号变化时重建还是回调；目标 HarmonyOS 应用默认不跟随系统字号（nonFollowSystem），需在 AppScope 配置 configuration profile 才会跟随并下发配置变化。改成跟随后，目标里不带单位的 fontSize（按 fp 计）和写成 fp 的字号都会随系统字号放大；源端用 px 或 dp 固定的字号（自绘文字、固定尺寸标签），在目标要写成 px 或 vp 才保持不随系统字号变化，不要随这次改动一起变成 fp。
