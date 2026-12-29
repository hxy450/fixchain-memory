# app/settings

设置项迁移：偏好存储的同步装载与读写时序，偏好键与默认值（同一键按读点的不同缺省值）之外，每个开关的运行期消费方与应用入口；onPreferenceChange 返回值决定的落值时刻与验证补偿；设置保存的副作用（远端、本地缓存、刷新事件）与切换即持久化界面状态的恢复，应用内语言切换的即时生效；应用壳下传的页面显示设置：占位初值来源与壳层一次计算的派生判定；只改会话字段的选项不建偏好键，以 null 区分缺键而空串合法时的存在性判断；集合型偏好的空数组处理，带伴随开关键的文本偏好与父页摘要；源端逐项设置编辑器的编辑态移植

[上一级](../index.md)

## 本级经验

- [SharedPreferences 迁移保留同步时序：onCreate 用 getPreferencesSync 装载，读写走 Sync 接口、异步 flush](lesson-9fa98065e5de983b7c01.lesson.md)
  - 时机：基础层偏好迁移阶段，设计偏好存储封装的初始化与读写时序时；派工者为该任务写验收标准时
  - 情境：源端用 SharedPreferences（或其封装库）在 Application.onCreate 构建，之后任意读都等待载入完成；目标改用 @ohos.data.preferences，派工或封装设想“异步载入 + 内存缓存 + 写队列”，载入完成前的读返回调用方默认值。
  - 例外：同一键在不同读点用不同缺省值（如过滤处读 false、菜单显隐处读 true）时，封装保留各读点自己的缺省值（getSync 的 defValue 由调用处传），不收敛成按键的单一默认；源端用 commit() 并依赖它的返回值，或要求落盘后才继续（随后结束进程、导出或分享偏好文件）时，对应处等 flush 完成再继续，不按「异步 flush」处理
- [onPreferenceChange 返回 true 即接受并持久化新值：其中发起的验证按源顺序先落值再补偿，取消不回滚](lesson-8b84279c4ecbeaf26e3e.lesson.md)
  - 时机：设置页实现阶段，把 Preference 的 onPreferenceChange 监听（含其中发起的验密、确认弹窗）翻译成目标开关回调时；规格提取阶段描述这类联动流程时
  - 情境：源端在 onPreferenceChange 里发起异步验证后立即 return true，验证成功的回调只做补偿动作（如再次 setChecked 同值），取消没有回滚分支；目标用受控 Toggle 与回调实现，写者倾向“先回滚、验证成功才落值”。
  - 例外：源端这项 Preference 设了 android:persistent="false" 或没有 key 时，返回 true 只更新这项的显示状态、不写入偏好；目标照样先更新开关显示，但不新增一条持久化写入。
- [偏好封装把集合型偏好（StringSet）落到 ArkData preferences 时，空数组不作 get 缺省值或 put 值，空集合改用非数组哨兵](lesson-b30009e795f9b5525851.lesson.md)
  - 时机：基础设施实现阶段，编写偏好封装的数组/集合读写，以及移植以空集合为缺省的偏好迁移步骤时
  - 情境：源端 SharedPreferences.getStringSet 以空集合为缺省并整体回写；目标 @ohos.data.preferences 的数组值类型（Array&lt;string&gt;/Array&lt;number&gt;/Array&lt;boolean&gt;）由元素区分；设置页读写先等待按版本号串行执行的一次性迁移。
- [同一偏好键在不同读点用不同缺省值时按读点保留，不收敛成键常量上的单一默认](lesson-0c355313bc2e9e0cb7ab.lesson.md)
  - 时机：偏好键表与访问器设计阶段，以及页面实现中修改某个偏好读取的缺省值时
  - 情境：源端同一键在不同调用点以不同 defValue 读取（如过滤逻辑读 false、菜单显隐读 true）；目标准备在键常量或单一访问器里集中定义一个默认值，键表或规格摘要只写了一个缺省。
  - 例外：源端启动时调用 PreferenceManager.setDefaultValues 把偏好 XML 里各项的 android:defaultValue 写入存储的，这些键在首次启动后已经有值，读点缺省只在写入之前起作用；目标要在首次启动时同样写入这批初值，读点缺省照样按读点保留，不能拿 XML 初值替换读点缺省，也不能因为保留了读点缺省就省掉初值写入。
- [带开关的文本偏好（文本键加伴随开关键，如 key_switch）迁移时，确定时写文本并按是否为空写开关，绑定从伴随键读回，父页摘要由两者派生](lesson-b87b399e9c16e10aa481.lesson.md)
  - 时机：设置页实现与接线阶段，迁移带开关的文本偏好、父页动态摘要，以及按页面条目 key 批量加载、保存的设置仓库时
  - 情境：源端自定义偏好用 key 存文本、key 加后缀（如 _switch）存启用开关：对话框点确定时按文本是否为空置开或置关，绑定时按伴随键读回，父页 setSummaryProvider 由开关与文本共同派生；目标用通用行组件和按页面条目 key 批量加载的设置仓库。
- [应用用 setColorMode 覆盖自身后仍要显示系统当前深浅色时，读 uiAppearance.getDarkMode()，不读应用侧配置](lesson-653b7f0762ca133ba1d8.lesson.md)
  - 时机：界面实现阶段，把源端读取系统深浅色设置的界面文字（如“跟随系统（亮色/暗色）”）接到鸿蒙读取接口时
  - 情境：源端用 UiModeManager.nightMode 一类系统级接口显示系统当前深浅色；目标应用提供应用内深浅色选项，用 ApplicationContext.setColorMode 覆盖自身颜色模式，仍要在界面上显示不受该覆盖影响的系统值。
- [源端 SharedPreferences.Editor 累积 put 后一次 commit 的流程（恢复、导入），目标先暂存、全部校验通过后再 put 并 flush：preferences.putSync 立即改共享实例，中途失败不能留下部分写入](lesson-24bc4929b771a9a33ef4.lesson.md)
  - 时机：数据层实现阶段，迁移 Editor 批量写入后 commit/apply 的恢复或导入流程时
  - 情境：源端遍历输入逐键 editor.putX，遇到未知键或格式错误时抛出，末尾才 commit；目标准备逐键 putSync 到共享 preferences 实例。
  - 例外：本条只管同一个 Editor 累积、末尾一次提交的流程：源端每个键各自 edit()…apply()/commit() 时，失败前已提交的键在源端本来就留着，目标逐键 put 是对的，不改成暂存。源端在这个 Editor 上调了 clear() 的（恢复等于整体替换），暂存校验通过后先 clear 再 put，不论源端 clear 写在 put 之前还是之后，也不漏掉这一步只做覆盖写。
- [源端用 getString(key, null) 区分缺键、空串又是合法值时，偏好封装提供 has 判断，不以空串作缺省哨兵](lesson-463f8ca86a0d06dd5022.lesson.md)
  - 时机：数据层与设置实现阶段，迁移以 null 默认值区分“键不存在”的偏好读取（历史列表、可选路径等）时
  - 情境：源端 SharedPreferences.getString(key, null) 只把缺键当作不存在，空串是合法值（例如表示根目录或默认位置）；目标偏好封装只提供 get(key, def)，没有存在性判断。
  - 例外：源端写入一侧用 putString(key, null) 清除条目时，那等同删除这个键；目标对应 delete/deleteSync，不改写成存空串——空串在这里是合法值，存进去会被当成有效条目读回。
- [源端设了应用语言时 Locale.getDefault() 是应用当前语言、不是系统语言：语言页选中项取已存选择，摘要读应用偏好语言](lesson-6e3737453d541e2dd54f.lesson.md)
  - 时机：规格提取与设置页实现阶段，把源端读取当前语言的 Locale.getDefault()、当前 Configuration 的 locale 映射成目标端语言选择页的选中项、设置页语言摘要的取值口径时
  - 情境：源端用 AppCompatDelegate.setApplicationLocales 等应用内语言接口设置应用语言，语言选择页用 Locale.getDefault() 与各选项比较决定单选，设置页摘要显示 Locale.getDefault() 的显示名；目标端用 i18n.System.setAppPreferredLanguage 承接应用偏好语言，规格或实现准备拿 getSystemLanguage、getSystemLocale 作选中判断或摘要来源。
  - 例外：应用自己调用 Locale.setDefault 改过进程默认 Locale 时，Locale.getDefault() 是应用设的那个值，按它映射，不按本条推定为应用偏好语言。
- [源端设置分全局与单实体两级（覆盖标志）时，保存、加载与作用域切换都按该标志分流，不一律读写全局](lesson-6415fb1527f3f45f4619.lesson.md)
  - 时机：功能切片实现阶段，编写播放效果等可按单个实体覆盖全局值的设置的保存、加载与设置面板时
  - 情境：源端实体带覆盖标志（如节目的 overrideGlobalEffects）：为真时读写实体自己的设置，否则读写全局设置；设置面板用分段控件切换作用域（全部 / 当前实体），加载内容时按实体覆盖选择生效值；目标端可能已有实体级设置的存储与编辑页。
- [源端选项只经 setter 改会话字段、不写持久偏好时，目标落成会话态并接到读取它的流程，不新建偏好键](lesson-372d4a11039d986a573d.lesson.md)
  - 时机：规格提取阶段整理“读写偏好键”清单，以及实现与接线阶段为弹层或设置选项确定写入目标（持久偏好还是会话状态）时
  - 情境：源端选项回调里写偏好的 editor.putString 被注释或不存在，只调用应用接口的 setXxx 改会话字段，业务流程经对应 getter 读取；目标的偏好键表、会话状态与应用接口由不同切片产出，规格可能把该项列入持久键或引用并不包含它的权威键表，实现者在目标端找不到对应的会话 setter。
- [源设置项各有独立编辑器组件时逐项移植编辑态：不压成通用单选/文本/多选面板，不用弹出行标题的提示条占位](lesson-d73190ced5d987582a2f.lesson.md)
  - 时机：界面实现与切片实现阶段，为设置页或模块设置卡的每个可编辑行补全点击后的编辑器、解析“设置编辑器”占位时；规格提取阶段列设置组的源码锚点与行清单时
  - 情境：源设置组按条目分派到各自的 XxxSettingItem/XxxEditor 组件（数值区间输入、分段模式、调色板加 RGB 滑杆、下拉加滑杆、带说明的复选），或父屏把 settings 与 updateSettings 传给多个子卡组件；目标侧已有只含行骨架、按运行期截图或字段值域列出的设置行与“编辑弹层”占位，规格锚点只到父屏或分派函数。
  - 例外：源端该行本来就只是提示或只读信息行（点击只弹 Snackbar/Toast、没有编辑器），目标照源端保留
- [设置页由 addPreferencesFromResource/PreferenceFragment 挂载时，缺持久值的偏好会写入 android:defaultValue：目标在设置页出现时按 XML 顺序为缺键补写默认值并落盘，不只在读取时回退默认](lesson-4283cc343b875489b851.lesson.md)
  - 时机：规格提取与设置页实现阶段，迁移带 android:defaultValue 的 PreferenceScreen XML 时
  - 情境：源设置页由 PreferenceFragment/PreferenceActivity 以 XML 挂载偏好，各项有 defaultValue；目标偏好服务只在读取时回退默认值；偏好文件内容会被备份等流程读取。
  - 例外：不补写的键：XML 里标 android:persistent="false"、没有 key，或应用给偏好另设了 PreferenceDataStore 的项，源端挂载时不写偏好文件，目标也不写。时机要前移的：源端在主界面启动时调 PreferenceManager.setDefaultValues 的，默认值在应用首次启动就写进偏好文件，目标对应在启动流程里补写，而不是等进入设置页。
- [迁移设置开关、设置保存与持久化的界面状态时为每项落实运行期消费方：只调持久化 setter、只写远端设置不算完成](lesson-4d0f0176b3d09c33f1eb.lesson.md)
  - 时机：功能接线阶段实现设置页开关与偏好仓库，或页面转换遇到按偏好切换的渲染与行为分支时；迁移设置页的保存逻辑，或切换即持久化的界面状态（如首页视图位置）时；规格提取阶段为页面或渲染组件写状态接口、列出它读取的偏好（含经 CompositionLocal 等隐式下发、由共用文本函数读取的排版设置）时
  - 情境：源端设置用 DataStore/SharedPreferences 持久化，并被主题、计时器、反馈等运行期代码实时读取；目标端的设置页、偏好仓库、主题状态和消费页面由不同任务编写，靠占位登记传递“持久化并立即生效”的契约。也包括源端设置保存除远端同步外还更新本地配置缓存并发刷新事件（如排序设置保存后各列表按新配置排序），目标只写远端设置；以及源端切换视图即写偏好、启动时读取恢复，目标只改内存状态。也包括应用内语言选择只调用持久化的偏好语言接口（含选“跟随系统”时只设 'default'），而规格要求保存后立即切换。 也包括偏好名像播放行为（repeat、loop），源端却只在构建控制栏时读取它、决定是否加入某个切换按钮。 也包括同一篇内容有 WebView 样式表与原生组件渲染器两条渲染路径读取同一组排版偏好，目标已把偏好接进其中一条（如 CSS 变量），另一条由另一段代码另写。 也包括读方页面持有经 AppStorageV2 等共享的可观察偏好副本，副本只在首次装载时从持久化读一次（带已装载快捷分支），设置页保存只写持久化键；以及同一偏好有多个消费组件（日期表头与两种行组件、两张自绘图表），组件参数带默认值，调用处不传也能编译和显示。
  - 例外：主题设置里有“跟随系统”一项时，目标对应设成未设置颜色模式（COLOR_MODE_NOT_SET），由系统深浅色决定，不在启动时读一次系统当前模式再固定成深色或浅色；只有用户选了明确的深色、浅色才设成对应模式。源端某项设置本来只在启动时读一次（改完要重启才生效）时，目标照源端的生效时机，不必为它补即时生效。
- [页面显示设置由应用壳下传时：占位初值取源端默认值常量而非 @Preview 实参，派生判定（如省流是否生效）在壳层算一次共享，多值枚举不按 0/1 判](lesson-0670bec94637c8ff8c28.lesson.md)
  - 时机：页面转换与功能接线阶段，为由应用壳下传的显示设置确定初值、读取方式与激活判定时；数据模型阶段为设置列写类型与注释时
  - 情境：Android 页面的显示设置是 Composable 必填参数，由主 Activity 从设置存储读取并下传（@Preview 里另有一组示例实参）；省流一类设置是 Auto/Always/Never 三值 ordinal 枚举，激活结果由应用壳统一计算一次；目标页面改为各自读取设置存储。
