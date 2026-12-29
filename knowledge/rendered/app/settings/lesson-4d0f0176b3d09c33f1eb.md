# 迁移设置开关、设置保存与持久化的界面状态时为每项落实运行期消费方：只调持久化 setter、只写远端设置不算完成

## 何时使用

功能接线阶段实现设置页开关与偏好仓库，或页面转换遇到按偏好切换的渲染与行为分支时；迁移设置页的保存逻辑，或切换即持久化的界面状态（如首页视图位置）时；规格提取阶段为页面或渲染组件写状态接口、列出它读取的偏好（含经 CompositionLocal 等隐式下发、由共用文本函数读取的排版设置）时

## 适用情境

源端设置用 DataStore/SharedPreferences 持久化，并被主题、计时器、反馈等运行期代码实时读取；目标端的设置页、偏好仓库、主题状态和消费页面由不同任务编写，靠占位登记传递“持久化并立即生效”的契约。也包括源端设置保存除远端同步外还更新本地配置缓存并发刷新事件（如排序设置保存后各列表按新配置排序），目标只写远端设置；以及源端切换视图即写偏好、启动时读取恢复，目标只改内存状态。也包括应用内语言选择只调用持久化的偏好语言接口（含选“跟随系统”时只设 'default'），而规格要求保存后立即切换。 也包括偏好名像播放行为（repeat、loop），源端却只在构建控制栏时读取它、决定是否加入某个切换按钮。 也包括同一篇内容有 WebView 样式表与原生组件渲染器两条渲染路径读取同一组排版偏好，目标已把偏好接进其中一条（如 CSS 变量），另一条由另一段代码另写。 也包括读方页面持有经 AppStorageV2 等共享的可观察偏好副本，副本只在首次装载时从持久化读一次（带已装载快捷分支），设置页保存只写持久化键；以及同一偏好有多个消费组件（日期表头与两种行组件、两张自绘图表），组件参数带默认值，调用处不传也能编译和显示。

## 例外与边界

- 主题设置里有“跟随系统”一项时，目标对应设成未设置颜色模式（COLOR_MODE_NOT_SET），由系统深浅色决定，不在启动时读一次系统当前模式再固定成深色或浅色；只有用户选了明确的深色、浅色才设成对应模式。源端某项设置本来只在启动时读一次（改完要重启才生效）时，目标照源端的生效时机，不必为它补即时生效。

## 原因

设置页只调持久化 setter 时，开关看起来能切换，行为却不变；消费方在另一个文件，编译和结构审计都不检查。来源中主题与波浪计时器开关只写偏好，主题状态类除默认值外无人读写；步骤提示音与振动开关同样没有消费方，振动封装也没移植；页面转换者以“偏好未知”为由只写了进度样式的一个分支，还是源端默认值之外的那个。另一应用的排序设置保存只写远端设置，列表查询不读任何本地排序配置，重构时又原样抽进 ViewModel；首页视图位置的持久化规格获批后没有排期，视图选择只写内存，重启总回默认视图。 同一组偏好有多条渲染路径时，已接好的那条让按键名检索的收尾核对显示“有读取点”，另一条路径仍用固定值或只接了部分字段，切到该模式后设置照样不生效。

## 做法

1. 为每个开关写出“键 → 读取点 → 效果”：主题类接到全局主题状态（@ObservedV2/@Trace），由应用入口在启动与用户切换处应用（如 ApplicationContext.setColorMode）；onConfigurationUpdate 只按 newConfig 刷新主题状态、不调 setColorMode（它实测会同步回调 onConfigurationUpdate，互相递归到栈溢出）；渲染样式类接到对应组件的分支；反馈类在事件分支里读开关再播放或振动。 “读取点”按源码实际读取的位置取，不按键名推断效果：源端只在构建控制栏时读取的偏好只决定按钮是否出现，接到该按钮的可见性参数（不写成常量 false）；按钮切换的会话内状态（如单曲循环）由按钮点击维护，不把偏好直接设成播放器的循环属性。
2. 页面转换遇到按偏好切换的渲染分支时，两个分支都实现并以源端默认值为初值，或在该位置登记指向设置切片的前向占位；不要静态只写一个分支。同一组偏好由多条渲染路径（如 WebView 样式表与原生渲染器）各自消费时，以设置模型字段或已写好的样式变量表为清单，按路径逐项写出读取点或注明源端该路径不读；源端可配置的值（字重、字距、边距）不用固定数值代替。
3. 反馈类：本地提示音用 rawfile 加 AVPlayer（resourceManager.getRawFd 设给 fdSrc）；振动移植源端封装，并在 module.json5 的 requestPermissions 声明 ohos.permission.VIBRATE。
4. 收尾 grep 偏好 getter 与状态字段：除默认值和 setter 外没有读取点的开关就是没完成；有多条渲染路径时按路径分别核对，一条路径的读取点不算另一条已接。 带默认值的组件参数（如每周首日、逆序显示）要在每个调用点传入偏好值：把这个参数的本地默认值去掉并加 @Require（@Prop 自 API 11 起可加，@Param 和普通成员变量自 API 12 起可加），编译报出的就是没传它的调用点，逐个补上偏好值；读方持有共享偏好副本时，写入方保存成功后更新同一副本实例或通知它重读，按“装载旧值 → 修改并保存 → 在同一实例上读到新值”核对。
5. 迁移设置页保存逻辑时列出源端保存处理的全部副作用（远端同步、本地配置缓存、刷新事件），每一项在目标端指明消费者；配置键或加载函数在仓库、查询服务中没有调用点就是未接通。
6. 切换即持久化、启动恢复的界面状态，写入与恢复两端都落地：切换时先持久化再更新状态，恢复放在偏好异步加载完成之后，非法值按源端规则回退。
7. 应用内语言切换核对所选 API 的生效时机：偏好语言接口 setAppPreferredLanguage 不论传什么都只影响本应用、不改系统语言；传具体语言 ID 时，运行中的应用界面随即切换为该语言，之后启动也按该偏好加载资源；传 'default' 时只在应用冷启动后生效。要求保存后立即切换时，另外刷新已用 getStringSync 等取出、存在代码里的文案（这些字符串不会自己变）；另一种即时生效写法是 ApplicationContext.setLanguage（来源采用；调用后应用不再支持订阅系统语言变化，系统语言再变也不触发 onConfigurationUpdate），以 SDK 声明或真机确认。 选“跟随系统”时，setAppPreferredLanguage('default') 只在应用冷启动后生效：先调 setAppPreferredLanguage 传 i18n.System.getSystemLanguage() 返回的系统语言，让运行中界面即时切到系统语言，再设 'default' 清除应用偏好覆盖：不重启即显示系统语言，冷启动后继续跟随系统；不用 ApplicationContext.setLanguage 代替第一步（setLanguage 设置的语言在冷启动后是否保留，声明和文档都没写；调用后应用不再支持订阅系统语言变化）；只设 'default' 时运行中界面停在原语言。

来源支持：16 张卡 · 10 次迁移 · 10 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 media3-ui、media3-common、media3-exoplayer 1.0.0、1.11.1（Google Maven 源码包）；androidx.compose.runtime:runtime 1.0.0、1.13.1（Google Maven 源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔何时使用〕Jetpack Compose 的 CompositionLocal（androidx.compose.runtime:runtime 1.0.0 与 1.13.1 相同）是沿组合树隐式下发数据的方式：上层用 CompositionLocalProvider(LocalX provides 值) 提供，夹在中间的可组合函数不必在参数里声明它；消费处在可组合函数里读 LocalX.current，取到调用链上最近一个 Provider 给的值；Provider 给的值变了时，用 compositionLocalOf 创建的只让读了 current 的地方重组，用 staticCompositionLocalOf 创建的读取不被追踪，整个 Provider 的内容都重组。调用链上没有 Provider 另设值时取创建它时（compositionLocalOf / staticCompositionLocalOf）传入的 defaultFactory 算出的值；runtime 1.13.1 另有 compositionLocalWithComputedDefaultOf（1.0.0 没有），没有 Provider 时每次读 current 都按传入的计算现算默认值，可以由别的 CompositionLocal 推出；同版另有 staticCompositionLocalWithComputedDefaultOf（没有 Provider 时同样现算默认值，Provider 用 provides 给的值按 staticCompositionLocalOf 的方式处理，值变了时整个内容重组）和 compositionLocalWithHostDefaultOf(key)（没有 Provider 时按 key 向组合里的 LocalHostDefaultProvider 取宿主给的默认值，Provider 给的值按 compositionLocalOf 的方式处理），1.0.0 都没有。
- 〔何时使用 / 做法第 2 步〕Text.textAlign(value: TextAlign)（首段 @since 7）没设时为 TextAlign.Start（Wearable 设备上为 TextAlign.Center）；TextAlign 的成员有 Start、Center、End、JUSTIFY（API 10 起），API 23 起另有 LEFT、RIGHT，大小写不一：两端对齐是全大写的 JUSTIFY，起始边是 Start，写成 TextAlign.Justify、TextAlign.START 编译不过。枚举值两边不同：文档表格写 Start 为 0、Center 为 1、End 为 2、JUSTIFY 为 3、LEFT 为 4、RIGHT 为 5；SDK 的 enums.d.ts 按 Center、Start、End、JUSTIFY 的顺序声明且不写值（按声明顺序是 0 到 3，Start 与 Center 的值和文档相反），只给 LEFT = 4、RIGHT = 5 写了值。设为 JUSTIFY 时最后一行对齐首部、不参与两端对齐，要按文本内容设 wordBreak；textOverflow 为 TextOverflow.MARQUEE 且文本可滚动时 textAlign 不生效。
- 〔做法第 1 步〕ApplicationContext.setColorMode 只能在主线程调用；可设深色、浅色或不设置（COLOR_MODE_NOT_SET，跟随系统主题模式）
- 〔做法第 1 步〕Ability.onConfigurationUpdate（UIAbility 继承）在系统配置更新时回调，参数是更新后的配置
- 〔做法第 2 步〕自 API 10 起，Span 自身没设而父 Text 设了的 fontColor、fontSize、fontStyle、fontWeight、decoration、letterSpacing、textCase、fontFamily、textShadow 从父 Text 继承；Span 只支持无障碍、组件标识和 allowForceDark 这几项通用属性，padding、margin 等其他通用属性要设在 Text 上，或改用属性字符串的 CustomSpan 自行绘制。Span.letterSpacing(value: number | ResourceStr) 单位 fp，没设时为 0；Span.fontWeight(value: number | FontWeight | ResourceStr) 的数值取 100–900、间隔 100，没设时为 FontWeight.Normal（400），超出范围或不合间隔时取默认值
- 〔做法第 3 步〕vibrator.VibrateTime 按系统默认强度持续振动，duration 单位毫秒
- 〔做法第 3 步〕vibrator.startVibration 需要 ohos.permission.VIBRATE，缺权限时以 201 拒绝；该权限级别 normal、授权方式 system_grant，在 module.json5 里声明即被授予，不用运行时申请
- 〔做法第 5、6 步〕Preferences.put 把值写进 Preferences 实例（键已存在时覆盖），要调 flush 才保存到文件
- 〔做法第 6 步〕Preferences.get 是异步读取；键对应的值为 null 或不是 ValueType 格式时返回传入的默认值
- 〔做法第 7 步〕i18n.System.setAppPreferredLanguage(language: string): void（从 @kit.LocalizationKit 导入 i18n，首段 @since 11）设置应用偏好语言，只影响本应用、不改系统语言；language 为合法语言 ID 或 'default'，校验失败抛 890001，缺参或类型错抛 401。传具体语言 ID 时：开发指南写应用界面会切换为目标语言，参考文档写设置后应用优先加载偏好语言对应的资源，声明注释写应用启动时按偏好语言加载资源。传 'default' 时应用语言跟随系统语言，应用冷启动后生效
- 〔做法第 7 步〕ApplicationContext.setLanguage(language: string): void 设置应用语言，首段 @since 11（API 21 起的声明去掉了 401 错误码），只能在主线程调用；language 取 i18n.System.getSystemLanguages() 列出的语言；要在窗口创建完成、UIAbility 页面加载完成之后调用（onWindowStageCreate 里 loadContent 之后）；调用后应用不再支持订阅系统语言变化，系统语言再变也不触发 onConfigurationUpdate 回调和 ApplicationContext.on('environment') 的回调；上下文不存在时抛 16000011
- 〔做法第 7 步〕卡里真机上保存语言时调用 ApplicationContext.setLanguage，当前进程的语言即时切换；此前用 getStringSync 取出、存在代码里的文案不会自己变，要重新取
- 〔做法第 7 步〕i18n.System.getSystemLanguage(): string（首段 @since 9）返回系统当前设置的语言 ID（系统为简体中文时是 'zh-Hans'）；要监听系统语言变化可订阅公共事件 COMMON_EVENT_LOCALE_CHANGED
- 〔做法第 7 步〕目标 SDK 为 API 23 的应用里，应用偏好语言为简体中文、系统为英文时：只调 setAppPreferredLanguage('default')，设备上运行中的语言页仍是中文，从桌面冷启动后才显示英文；先调 setAppPreferredLanguage 传 getSystemLanguage() 返回的语言、再设 'default'，不重启即显示英文，冷启动后仍为英文
- 〔适用情境 / 做法第 1 步〕media3-ui 的 PlayerControlView（1.0.0 与 1.11.1 相同）：重复切换按钮只在 repeatToggleModes 不是 RepeatModeUtil.REPEAT_TOGGLE_MODE_NONE 时显示；布局属性 repeat_toggle_modes 和代码 setRepeatToggleModes 都没设时取 DEFAULT_REPEAT_TOGGLE_MODES，即 REPEAT_TOGGLE_MODE_NONE(0)，按钮不显示。设成 REPEAT_TOGGLE_MODE_ONE（数值 1，与 Player.REPEAT_MODE_ONE 相同）后，点按钮按 RepeatModeUtil.getNextRepeatMode 在 Player.REPEAT_MODE_OFF 与 REPEAT_MODE_ONE 之间轮换并调用 player.setRepeatMode（设成 REPEAT_TOGGLE_MODE_ALL(2) 时在 OFF 与 ALL 之间，ONE|ALL(3) 时按 OFF→ONE→ALL 轮换），按钮图标和内容描述随 player.getRepeatMode() 刷新（重复模式在别处被改时也跟着刷新）；没有关联播放器或播放器不支持 COMMAND_SET_REPEAT_MODE 时按钮显示为禁用、图标为 OFF。调用 setRepeatToggleModes 时已关联播放器且它支持 COMMAND_SET_REPEAT_MODE 的：设回 NONE 而播放器当前不是 REPEAT_MODE_OFF 的被设回 OFF；模式集合只剩 ONE（或只剩 ALL）而播放器当前是 ALL（或 ONE）时设为 ONE（或 ALL）；setPlayer 关联播放器时不按模式集合调整它的重复模式。
- 〔做法第 1 步〕media3 Player 的重复模式：REPEAT_MODE_OFF(0) 不重复，REPEAT_MODE_ONE(1) 在播放中无限重复当前 MediaItem，REPEAT_MODE_ALL(2) 无限重复整个时间线；ExoPlayer 实例创建时重复模式为 REPEAT_MODE_OFF，没有调用方调 setRepeatMode 时一直不重复——会调它的不只应用代码，PlayerControlView 的重复切换按钮（用户点击时）和它的 setRepeatToggleModes 也会调。ExoPlayer 在 REPEAT_MODE_ONE、REPEAT_MODE_ALL 下播到结尾接着重播当前项或转到下一项（最后一项之后回到第一项），不进入 STATE_ENDED（应用开了 setPauseAtEndOfMediaItems(true) 时每项播到结尾先暂停）；REPEAT_MODE_OFF 下播完最后一项才进入 STATE_ENDED（1.0.0 与 1.11.1 相同）。
- 〔做法第 1 步〕AVPlayer.loop: boolean（从 @kit.MediaKit 导入 media，首段 @since 9）是循环播放的动态属性，应用没设时为 false；为 true 时播放到结尾跳回开头重播并触发 endOfStream 事件，不上报 completed；为 false 时播放到结尾经 stateChange 上报 completed；直播状态不支持设置。可设置的状态：文档写 prepared、playing、paused，声明注释写 prepared、playing、paused、completed。
- 〔适用情境 / 做法第 4 步〕AppStorageV2.connect<T extends object>(type: TypeConstructorWithArgs<T>, keyOrDefaultCreator?: string | StorageDefaultCreator<T>, defaultCreator?: StorageDefaultCreator<T>): T | undefined（从 '@kit.ArkUI' 导入，首段 @since 12）：key 已在 AppStorageV2 里时返回存着的那个对象，不在时用默认构造器新建、存入并返回；没给 key 时以 type 的 name 作 key、第二个参数当默认构造器；同一个 key connect 不同类型会导致应用异常；数据没存又没给默认构造器时，参数说明写返回 undefined，使用说明写会导致应用异常。修改 connect 返回对象（@ObservedV2 类实例）的 @Trace 属性会同步到使用它的 UI；组件自己 new 的同类实例是另一个对象，存着的那个对象变化时它不变
- 〔适用情境 / 做法第 4 步〕@ComponentV2 组件的 @Param（首段 @since 12）允许本地初始化：有本地初值时父组件构造它可以不传，本地初值和外部传入值都有时用外部传入值；没有本地初值时必须和 @Require 一起用、由外部传入。@Component 组件的 @Prop 当且仅当有本地初始化时，父组件才可以不传。@Require（首段 @since 11；自 API 11 起校验 @Prop、@BuilderParam，自 API 12 起校验 @State、@Provide、@Param 和普通成员变量）装饰的成员，父组件构造该组件时不传就编译失败
- 〔做法第 4 步〕preferences.getPreferences（首段 @since 9）、getPreferencesSync（首段 @since 10）（从 '@kit.ArkData' 导入 preferences）对同一个 Preferences 实例首次获取时从持久化文件读入并缓存，以后每次获取都直接返回缓存里的实例、不再读文件；get、getSync 从这个缓存实例取值，put 也写进这个缓存实例（flush 才写进文件），同进程里按同名取到的实例在 put 之后立刻读得到新值。removePreferencesFromCache 移除缓存以后，下一次获取会重新读文件、生成新实例，文档不建议再用旧实例操作数据
- 〔做法第 4 步〕Preferences.on(type: 'change', callback: Callback<string>): void（首段 @since 9）订阅这个实例全部键的变化：被订阅的键值变化、并且执行 flush 之后才回调，回调参数是变化的键名；on(type: 'dataChange', keys: Array<string>, callback: Callback<Record<string, ValueType>>): void（首段 @since 12）只订阅给定的键，同样在 flush 之后回调，回调带变化后的键值。调用 removePreferencesFromCache 或 deletePreferences 后这些订阅自动取消，重新 getPreferences 后要重新订阅；off('change')、off('dataChange') 取消订阅
- 〔做法第 1 步〕HarmonyOS 6.1.0 模拟器（API 23）上，应用调 UIAbilityContext.setColorMode 或 ApplicationContext.setColorMode 时，本应用的 UIAbility.onConfigurationUpdate 在这次调用返回前就被同步回调（冷启动时传 COLOR_MODE_NOT_SET 也会回调）；回调里同步走到又一次 setColorMode 时两者互相递归到栈溢出，应用启动即崩溃。只在这一版模拟器上观察到，其他版本与真机没有核
- 〔做法第 1 步〕ApplicationContext.setColorMode(colorMode: ConfigurationConstant.ColorMode): void（首段 @since 11；由 context.getApplicationContext() 取到 ApplicationContext）和 UIAbilityContext.setColorMode（同一签名，首段 @since 18）从 '@kit.AbilityKit' 导入类型，ColorMode 为 COLOR_MODE_NOT_SET(-1)、COLOR_MODE_DARK(0)、COLOR_MODE_LIGHT(1)。两个接口都只能在主线程调用，文档要求调用时窗口已创建完成、UIAbility 的页面已加载（onWindowStageCreate 里 loadContent 之后）。生效优先级：UIAbility 级 > 应用级 > 系统；UIAbility 级传 COLOR_MODE_NOT_SET 文档写“跟随系统或应用”；UIAbility 级调用后会创建新的资源管理器对象，此前缓存的资源管理器要更新
- 〔做法第 1 步〕UIAbility.onConfigurationUpdate(newConfig: Configuration): void 的 newConfig.colorMode?: ConfigurationConstant.ColorMode 是更新后的颜色模式。应用没设深浅色时跟随系统，系统深浅切换回调它；应用或 UIAbility 用 setColorMode 设了深色或浅色后，不再支持订阅系统的深浅色变化。深浅色适配指南在监听深浅色切换事件一节写“使用 setColorMode 手动设置深浅色的情况下，将不会收到 onConfigurationUpdate() 回调”，与模拟器上 setColorMode 调用内同步回调本应用的观察不一致
