# app/identity

应用身份字段从 Android 迁到 AppScope 与入口模块：显示名及其 label 资源、bundleName/vendor、版本号的读取，以及应用级图标引用与 AppScope 图标资源，以及启动窗图标与底色，以及 productFlavors 工程按选定 flavor 解析身份串

[上一级](../index.md)

## 本级经验

- [productFlavors 工程按选定 flavor 一次解析身份串：包名加 applicationIdSuffix，应用名取该 flavor 覆盖值](lesson-03786d9b08a145f0cc6e.lesson.md)
  - 时机：资源迁移与应用身份落地阶段，为 bundleName、应用显示名与资源映射选择 Android 构建变体的取值时
  - 情境：源 build.gradle 定义 productFlavors，各 flavor 带 applicationIdSuffix、resValue 或 src/&lt;flavor&gt;/res 下的 app_name、包名字符串等覆盖值；派工或决策台账指定了目标 flavor，转换脚本或资源映射却可能默认取第一个或某个 flavor，下游再把“选定 flavor”只当作包名语境。解析包名时还要看两处：选定 flavor 自己写了 applicationId 的，以它代替 defaultConfig 的 applicationId 再加后缀；buildType 也可以带 applicationIdSuffix，身份串按要发布的那个 buildType 解析，不把只用于调试构建的后缀带进 bundleName。有多个 flavorDimensions 时每个维度各定一个 flavor，合起来才是一个变体。
- [启动窗按源端实际启动画面映射：未自定义 SplashScreen 时图标取自适应图标前景层、底色取源主题背景，深色目录不留模板黑底](lesson-c4af68b3ee1456525e8e.lesson.md)
  - 时机：资源前置与应用身份迁移阶段，为目标启动窗（module.json5 的 startWindowIcon / startWindowBackground）选定图标与底色资源时
  - 情境：源工程（如 targetSdk 35）未定义 windowSplashScreen* 主题属性，在 Android 12+ 设备上显示系统启动画面；启动器图标是 adaptive-icon（前景层加背景）；主题是没有夜间变体的 Light 系主题，或 AppCompat 等库的 DayNight 主题（窗口背景取库默认的浅、深两态）；目标工程仍是脚手架 startIcon 与 start_window_background（base 白、dark 黑），身份技能只写“复制前景或 ic_launcher”。“源主题”指启动器 Activity 的 android:theme，它没设时才取 application 的主题。#FAFAFA、#303030 只是 AppCompat 一系 DayNight 在主题链没有覆盖 windowBackground 时的默认值：Theme.MaterialComponents.DayNight 一系在 API 21 起默认为日间 #FFFFFF、夜间 #121212，Material3 等其他主题族也按应用依赖的库版本另行解析，不套 AppCompat 的值。
  - 例外：源端用 windowSplashScreen* 属性或 SplashScreen API 自定义了启动画面，按其声明映射：windowSplashScreenBackground（含 values-night 里同名主题的取值，常写成 ?attr 主题色）在浅、深两套主题下各自解析出颜色，写进 module.json5 的 startWindowBackground 实际引用的那个资源名的 base 与 dark 同名键；从色板批量生成深色资源时这个键不在色板令牌里，要单独补上，缺了深色下回落 base 的模板白底
- [应用级图标只认 app.json5 里写的引用，AppScope 同名资源会盖掉模块的：身份落地时把 app.json5 icon 改指迁移后的分层图标，并在 AppScope 补齐它及其前景/背景（与 entry 用同一组文件），不把脚手架现值当作“不变”](lesson-feec63f65102f5396e51.lesson.md)
  - 时机：执行阶段应用身份落地（资源迁移之后），确定 AppScope/app.json5 的应用级 icon 引用，以及 AppScope 与入口模块分层图标的前景/背景资源时；源图标不是 adaptive-icon、只有栅格图时不拆前景/背景两层
  - 情境：脚手架 AppScope/app.json5 的 icon 仍指向模板占位图（如 $media:app_icon，AppScope media 下只有 1KB 以内的占位 PNG）；源 App 的启动图标（自适应前景/背景，矢量或位图）已由资源迁移落到 entry 模块并被入口 Ability 的 icon（如 $media:layered_image）引用；身份步骤的说明只描述 PNG 来源，或把 icon 写成“保持目标值（不变）”。也包括 entry 侧 layered_image 的前景/背景本身仍是脚手架 PNG（源前景为 ic_launcher_foreground 矢量、背景为 @color），资源迁移把启动图标层留给身份步骤，身份步骤只改了显示名。
  - 例外：AppScope 的 icon 已指向能解析到源 App 图标的资源；此时只需核对引用在 AppScope media 内闭合；源图标以 Manifest 上 application（或启动器 Activity）的 android:icon 实际引用的资源为准，不默认是 mipmap/ic_launcher；它在 anydpi-v26 下不是 adaptive-icon、只有各密度栅格图时，不硬拆前景/背景两层，app.json5 的 icon 可以指向取自最高密度源图的单层图标
- [沿用脚手架 bundleName/vendor 前核对所引部署期决策与签名配置：查不到就按源包名写入，vendor 按源端落地](lesson-fb996956b33a1ba65861.lesson.md)
  - 时机：资源前置阶段落地应用身份字段、执行编排为该步骤撰写派工、决定 bundleName 与 vendor 是否替换脚手架值时；规格/决策阶段登记模板身份技术项时；以及维护流水线里身份规则与验证门的口径时；功能实现阶段在代码或快捷方式配置里写指向本应用的 bundleName（通知、长时任务的 WantAgent，快捷方式 wants）时
  - 情境：AppScope/app.json5 仍是 com.example.* 包名与 example 厂商，源 build.gradle 给出真实 applicationId；执行规则或身份技能的受限范围（如只写显示名与版本的开发期身份）要求这一阶段把包名、厂商一并留到部署期决策，而验证门对 com.example.* 包名或 vendor=example 判失败。源 applicationId 本身也可能位于 com.example.* 下（教学或示例工程）。源工程有 productFlavors 时，applicationId 按派工或台账选定的那个变体解析（该 flavor 自己写的 applicationId 覆盖 defaultConfig 的值），不在各 flavor 之间混取。 也包括编排者自己写了“bundleName 对齐源 package”的台账技术项，执行规则或身份技能的开发期范围仍引用台账里不存在的部署期决策编号要求跳过，身份步骤只写了版本号。
  - 例外：工程已有签名配置，或决策台账里确有已批准的部署期身份决策；这只影响 bundleName，且即使延后也不保留通用脚手架名 com.example.myapplication，至少换成由源包名派生的唯一值；vendor 不参与签名，仍按源端落地
- [源启动主题声明了 windowSplashScreen* 图标、底板色或字标图时：逐项给鸿蒙启动窗落点，不只填图标和底色](lesson-431176541efda7a63c55.lesson.md)
  - 时机：规格提取、迁移契约与资源转换阶段，把源端自定义启动主题映射成鸿蒙启动窗配置与图片资源时
  - 情境：启动 Activity 的主题（常在 values-v31）声明了 windowSplashScreenAnimatedIcon（可能是 animated-vector）、windowSplashScreenIconBackgroundColor、windowSplashScreenBrandingImage、windowSplashScreenBackground 中的若干项；目标准备只写 module.json5 的 startWindowIcon 与 startWindowBackground。
  - 例外：源主题链和代码都没有 windowSplashScreen* 或 SplashScreen API 的自定义时，是系统默认启动画面，按自适应图标前景层和窗口背景色映射，不套本条
- [源端应用版本（BuildConfig.VERSION_NAME/CODE 或注入的 getVersionName()）迁为运行时读取包信息，不写成字面量或复制 app.json5 的值](lesson-a6ed8a9c6017ddb73beb.lesson.md)
  - 时机：接线阶段闭合“显示版本号”“按版本码判断更新提示”这类占位时；实现阶段为 Server 头、User-Agent、设备信息版本等对外协议字段填写应用版本时
  - 情境：源页面用 BuildConfig.VERSION_NAME/VERSION_CODE 显示版本或比较更新提示；目标 app.json5 已写有 versionName/versionCode，页面留有“由服务提供版本”的前向占位。也包括源端协议栈以构造参数接收 appVersion，拼进 Server 头、User-Agent 或 ONVIF FirmwareVersion，上游服务用 getVersionName()（读 PackageManager 包信息）赋值。只处理源端取自 BuildConfig 或运行时包信息的版本值；源端本来就写死在代码里的版本数字（更新日志条目、数据迁移的版本阈值、和服务端比较的固定版本）照源端保留，不因和 app.json5 的值相同而改成运行时读取。
- [落地应用显示名时同时改 AppScope 的 app_name 与入口 Ability 的 label 字符串，值取 Android 的应用名（有语言译名时 AppScope 与 entry 同建语言目录）；资源迁移合并而不覆盖模板 string.json](lesson-55f44e2efdc1a49ac387.lesson.md)
  - 时机：执行编排阶段的应用身份落地步骤（资源迁移之后、页面转换之前），资源迁移任务写入或重写 string.json 时，以及编译修复补回缺失的身份字符串时
  - 情境：目标工程由脚手架生成，AppScope/app.json5 的 label 与 entry 模块 module.json5 中入口 Ability 的 label 都指向 $string 资源，值仍是脚手架工程名；module.json5 还引用 module_desc、EntryAbility_desc 等模板键；Android 应用名来自 strings.xml 的 app_name（由 Manifest 的 android:label 引用），或由 build.gradle 的 resValue 提供。工程还可能有 en_US 等语言限定目录，含同名的脚手架身份键（可能由 i18n 补齐步骤以模板值填入）。 也包括 Android 应用名在 values-&lt;语言&gt; 有译名（如 values-ja 的 app_name），而身份裁决只给出 base 显示名。“Android 应用名”按两层取：application 的 android:label 对应 AppScope 的 app_name；桌面上显示的名称先取启动器 Activity 的 MAIN/LAUNCHER intent-filter 的 label、再取该 Activity 的 android:label，都没设才用 application 的 label，所以启动器 Activity 自己设了不同的 label 时，入口 Ability 的 label 取它，不统一改成 application 的值。
  - 例外：本条只处理显示名；bundleName、vendor 等部署身份字段按工程已记录的决策处理
