# 源端在入口 onCreate 首帧前按偏好设主题时，目标在 EntryAbility.onCreate 同步读取偏好并在 loadContent 前 setColorMode；恢复函数返回 Promise 而调用方不等待，就是首帧后才生效

## 何时使用

入口与应用级配置阶段，规格提取或实现冷启动时应用持久化外观设置（深浅色等）的时机，并为启动恢复写移交或接线时

## 适用情境

源入口 Activity 在 onCreate 首行（super.onCreate 之前）按 SharedPreferences 同步设置 DayNight 主题；目标 ApplicationContext.setColorMode 是进程态，偏好仓库只提供异步 init；功能规格只写“保存后即时生效”，没有冷启动恢复要求；恢复函数由一个任务写成 async，并以 HANDOFF 交给入口接线者调用。 也包括源端单 Activity 的启动门先 initialize 设置存储、再以已保存的 nightMode 调 applyNightMode 并持续观察变更；目标的偏好存储、主题服务与 EntryAbility 启动门分属不同单元，移交只写“追加初始化”，启动门只等存储初始化而不回放已保存值，或只把内存里的默认值写回 setColorMode。 也包括源列表 Activity 在 onCreate 先按已保存主题与系统深浅判定是否用暗色，暗色分支再读纯黑偏好选色板，之后才 setContentView；目标页面从共享的可观察主题状态取色，主题状态只在偏好异步读取完成后才应用，入口没有在列表 loadContent 之前可同步调用的应用入口。

## 例外与边界

- 源端存的是 AppCompatDelegate 的夜间模式整数时按含义对应、不照搬数值：MODE_NIGHT_YES（2）→ COLOR_MODE_DARK（0），MODE_NIGHT_NO（1）→ COLOR_MODE_LIGHT（1），MODE_NIGHT_FOLLOW_SYSTEM（-1）→ COLOR_MODE_NOT_SET（-1，跟随系统）；「跟随系统」不写成浅色
- setColorMode 只承接深浅色；源端按偏好切换的是主题色、字号等其他 style 时，首帧前生效的要求照样成立，但目标的承接方式另定，不套用 setColorMode：应用自有的色板（如纯黑深色）由页面从共享可观察主题状态读取时，在 EntryAbility 的同一同步路径上从同一偏好文件读出主题与色板相关的全部键，写进页面实际读取的那份主题状态，再 loadContent

## 原因

不等待的异步恢复在 loadContent 之后才完成，首帧先按系统深浅色绘制再切换；接线者只看到“请在 onCreate 调用”，按原样补调用点不会发现时序问题。源端把主题放在 super.onCreate 之前正是为了首帧生效，这一时机若只留在设计参考里、没写进功能契约，下游就收不到。来源中偏好 worker 自己注意到 setColorMode 是进程态、需跨启动恢复，仍写成 async 恢复并交接，收口者不等待地调用。

## 做法

1. 在 EntryAbility.onCreate 的同步路径用 preferences.getPreferencesSync 读取主题键，并在 onWindowStageCreate 的 loadContent 之前完成 setColorMode。
2. 规格提取读入口 Activity.onCreate 时，把 super.onCreate/setContentView 之前的调用（如 setTheme）连同“首帧前生效”的时机写进功能契约，并指定目标承接位置。
3. 为启动恢复写移交时写明时序约束（如“首帧前同步生效”）；接线者看到 onCreate 调用的是 async 函数时，先确认它是否须在首帧前完成，不只机械补调用点。
4. 接线启动门时逐项对照源端启动函数在初始化之后紧跟的调用：存储加载完成后、loadContent 之前用已保存值调一次主题应用函数，再订阅变更；grep 该应用函数的调用方，只剩用户点选路径就是冷启动回放缺失。

来源支持：3 张卡 · 3 次迁移 · 3 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 android-36.1 的源码。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 2 步〕Context.setTheme 设定基础主题，源码注释要求在该 Context 实例化任何 View 之前调用（例如 setContentView 或 LayoutInflater.inflate 之前）
- 〔做法第 1 步〕启动 UIAbility 时依次触发 onCreate、onWindowStageCreate、onForeground；页面在 onWindowStageCreate 中经 loadContent 加载
- 〔做法第 1 步〕preferences.getPreferencesSync 同步返回 Preferences 实例，首次获取时从持久化文件读入并缓存；getSync 在值为 null 或类型与 defValue 不同时返回 defValue
- 〔做法第 1 步〕ApplicationContext.setColorMode 只能在主线程调用；接口参考的说明要求在 onWindowStageCreate 中通过 loadContent 加载页面之后调用，而深浅色适配指南的示例在 EntryAbility.onCreate 里调用它；深浅色生效优先级为 UIAbility 的设置 > 应用的设置 > 系统
- 〔做法第 1 步〕ConfigurationConstant.ColorMode 中 COLOR_MODE_NOT_SET（-1）表示不设置、跟随系统或应用，是缺省值，COLOR_MODE_DARK（0）为深色，COLOR_MODE_LIGHT（1）为浅色；应用没有调用 setColorMode 时默认跟随系统切换深浅色
- 〔原因〕EntryAbility.onCreate 中不等待地调用一个先 await 异步偏好加载、再 setColorMode 的函数时，首帧按系统深浅色绘制，偏好加载完成后主题才切换
- 〔做法第 1 步〕在 EntryAbility.onCreate 中用 getPreferencesSync 同步读出主题并调用 ApplicationContext.setColorMode 时，首帧即按所设深浅色绘制
- 〔适用情境 / 做法第 4 步〕AppStorageV2（API 12 起）是应用 UI 启动时创建的单例，只在应用运行过程中保留数据、不写磁盘：新进程里第一次 connect 某个 key 时，数据由传入的默认构造器新建。PersistenceV2（API 12 起，从 '@kit.ArkUI' 导入）还把数据存到设备磁盘，应用退出再启动后仍保留，自动落盘有前提：与它关联的 @ObservedV2 对象的 @Trace 属性变化时，整个关联对象自动持久化；非 @Trace 属性的变化（普通类的属性都不是 @Trace）不会自动持久化，要调 PersistenceV2.save(keyOrType: string | TypeConstructorWithArgs<T>): void（API 12 起）把这个 key 手动持久化一次，对当前不处于 connect 状态的 key 调 save 没有意义。被持久化的类属性必须有初值，否则不支持持久化
- 〔适用情境 / 例外与边界〕UIAbilityContext.config（Configuration，首段 @since 9）在 UIAbility.onCreate 里即可同步读取，其中 colorMode（ConfigurationConstant.ColorMode，首段 @since 9）是应用当前的深浅色模式，文档写默认为浅色；深浅色适配指南的示例在 onCreate 里读 this.context.config.colorMode、在 onConfigurationUpdate 里取变化后的 newConfig.colorMode。应用没用 setColorMode 设定深浅色时，应用的深浅色模式跟随系统；设成深色或浅色后固定为所设模式、不再随系统改变
