# 源端经 Context 取安卓 DateFormat 格式器时，目标跟随系统小时制与地区日期样式，不拼固定 HH:mm、yyyy-MM-dd

## 何时使用

界面与数据装配阶段，把源端用 DateFormat.getTimeFormat(context)、getMediumDateFormat(context) 一类方法生成的显示文本（如列表行发布时间：当天显示时刻、较早显示日期）迁到目标时

## 适用情境

源端经 android.text.format.DateFormat 的 getTimeFormat、getDateFormat、getMediumDateFormat、getLongDateFormat（参数是 Context）取格式器，输出随用户的 12/24 小时设置与当前区域变化；目标准备用 getHours/getMinutes 补零拼 HH:mm，或把较早日期拼成 yyyy-MM-dd。

## 原因

安卓 getTimeFormat(context) 按 context 的配置区域取时刻格式，小时制取用户的 12/24 小时设置，用户没设时按该区域的默认；getDateFormat、getMediumDateFormat、getLongDateFormat 分别取该区域的 SHORT、MEDIUM、LONG 日期样式，月名、字段顺序和分隔符随区域变。固定拼接让 12 小时制用户仍看到 24 小时制时刻，较早日期丢掉地区样式；只在一种区域和小时制下看，显示没有差别。

## 做法

1. 时刻分支：用 i18n.System.is24HourClock() 读系统小时制，按结果设时制：24 小时制给时刻格式器设 hourCycle: 'h23'（0–23，对应安卓 Hm 骨架的 H），12 小时制设 hour12: true，两者不同时设（同时设时 hourCycle 不生效）；时刻格式器只给 hour: 'numeric'、minute: '2-digit' 两个字段，不配 dateStyle 或 timeStyle（配了时 hourCycle 的 h23 显示成不带上下午标记的 0–11、h11 显示成 1–24），时、分和上下午标记交给格式器按区域输出，不手拼数字与 AM/PM。
2. 日期分支：源端 getMediumDateFormat 写成 dateStyle 为 'medium' 的日期格式器；getDateFormat、getLongDateFormat 分别对应 'short'、'long'。
3. 格式器的区域取源端 context 配置区域在目标的对应值（应用没设语言时就是系统区域）。格式器用 ECMAScript 标准的 Intl.DateTimeFormat，或 @kit.LocalizationKit 的 intl.DateTimeFormat（后者 API 6 起就有，从 API 20 起标为废弃、声明指向前者）；工程 compatibleSdkVersion 低于 20 时用 intl.DateTimeFormat（文档没写 Intl.DateTimeFormat 从哪个 API 版本起可用），dateStyle、hour12、hourCycle 选项同名。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1（DateFormat 另比对 AOSP android-10.0.0_r47、11.0.0_r48、12.0.0_r34、12.1.0_r27、13.0.0_r83、13.0.0_r84、14.0.0_r1、14.0.0_r75、15.0.0_r36）；依赖库不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕android.text.format.DateFormat.is24HourFormat(context) 读 Settings.System.TIME_12_24：值为 "24" 时是 24 小时制，为其他非空值时是 12 小时制；用户没设 12/24 小时制、没有这项设置时按 context 配置区域（getResources().getConfiguration().locale）的默认：该区域 java.text.DateFormat LONG 时间格式里有 H 才算 24 小时制（Android 10 到 android-36.1 相同）
- 〔原因 / 做法第 1 步〕DateFormat.getTimeFormat(context) 返回 SimpleDateFormat，格式串取 context 配置区域下骨架 Hm（24 小时制）或 hm（12 小时制）的最佳格式：Android 12 起直接用 DateTimePatternGenerator.getBestPattern，Android 10、11 经 libcore LocaleData（ICU.getBestDateTimePattern，同样这两个骨架）；Android 14 起区域语言为 en 且地区为空或 US 时把格式里的 U+202F 换成普通空格，Android 13 及以前不换
- 〔原因 / 做法第 2 步〕DateFormat.getDateFormat、getMediumDateFormat、getLongDateFormat(context) 分别返回 java.text.DateFormat.getDateInstance(SHORT、MEDIUM、LONG, context 配置区域)（Android 10 到 android-36.1 相同）；android-36.1 里这几种样式的格式串取自 ICU 公历（gregorian）的 short、medium、long 日期格式，libcore 的 java.text 只支持公历
- 〔做法第 1 步〕i18n.System.is24HourClock(): boolean（@kit.LocalizationKit 的 i18n，API 9 起）判断系统时制是否为 24 小时制，true 为 24 小时制、false 为 12 小时制；系统时制变化可监听公共事件 COMMON_EVENT_TIME_CHANGED；文档没写用户没设时取什么
- 〔做法第 1 步〕@ohos.intl 的 DateTimeOptions：hour12 为 true 用 12 小时制、false 用 24 小时制；同时设 hour12 和 hourCycle 时 hourCycle 不生效；两者都没设且系统 24 小时开关打开时 hour12 默认为 false；hourCycle 取 'h11'（0–11）、'h12'（1–12）、'h23'（0–23）、'h24'（1–24）
- 〔做法第 1 步〕文档的格式化选项表（zh-CN，13:04 与 00:25）：不设 dateStyle、timeStyle 时，h11 显示为 下午1:04、上午0:25，h12 为 下午1:04、上午12:25，h23 为 13:04、00:25，h24 为 13:04、24:25；设了 dateStyle 或 timeStyle 时，h11 显示为 下午13:04、上午24:25，h12 为 下午1:04、上午12:25，h23 为 1:04、0:25（不带上下午），h24 为 13:04、0:25
- 〔做法第 1 步〕i18n.getSimpleDateTimeFormatBySkeleton(skeleton: string, locale?: Intl.Locale): SimpleDateTimeFormat（API 20 起；API 18、19 的同名函数参数是 intl.Locale，API 20 起废弃）按骨架取格式器，locale 默认系统区域；SimpleDateTimeFormat.format(date: Date): string（API 18 起）；文档示例骨架 'yMd' 在 zh-Hans-CN 下输出 2024/12/13
- 〔做法第 2 步〕DateTimeOptions.dateStyle 取 'full'、'long'、'medium'、'short'、'auto'；文档示例 2021年9月17日在 en 下 short 为 9/17/21、medium 为 Sep 17, 2021、long 为 September 17, 2021，在 zh-CN 下 short 为 2021/9/17、medium 和 long 为 2021年9月17日；i18n 模块基于 CLDR，API 12 对应 CLDR 42，时间日期格式化结果随 CLDR 版本可能调整
- 〔做法第 3 步〕@ohos.intl 的 DateTimeFormat 类、构造函数 constructor(locale: string | Array<string>, options?: DateTimeOptions) 和 DateTimeOptions 都从 API 6 起，API 20 起废弃，声明的 @useinstead 指向 ECMAScript 标准的 Intl.DateTimeFormat、Intl.DateTimeFormatOptions；DateTimeOptions.locale 没设时取系统当前区域 ID；时间日期国际化指南直接让用 Intl.DateTimeFormat，没写它从哪个 API 版本起可用
- 〔做法第 3 步〕i18n.System.getSystemLocaleInstance(): Intl.Locale（API 20 起）取系统当前区域对象，getSystemLocale(): string（API 9 起，API 20 起废弃）取系统区域 ID；多语言适配指南把系统区域传给 Intl.DateTimeFormat 等接口，使返回值与用户设置一致
