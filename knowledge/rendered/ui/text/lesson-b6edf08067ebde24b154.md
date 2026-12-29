# 安卓文件大小单位改用 intl.NumberFormat 单位格式时，英文千字节显示 KB，须归一回 kB

## 何时使用

实现或复核阶段，把 Formatter.formatFileSize、formatShortFileSize 这类平台本地化单位名改由目标系统 intl.NumberFormat 输出时

## 适用情境

源端单位名由安卓系统按语言给出（Android 8.1 和 14 及以上取 ICU 数据，9–13 与 8.0 及更早取框架字符串资源；英文自 8.0 起为 kB，7.x 及更早为 KB 且按 1024 进位）；目标自写换算，准备用 intl.NumberFormat 的 style:'unit'（kilobyte 等）输出单位名。

## 原因

同是 ICU 短格式也不保证字符一致：鸿蒙模拟器英文环境实测 kilobyte 短格式为 'KB'，安卓为 'kB'。

## 做法

1. 保留系统本地化结果（其他语言的译名照用），源端按 Android 14 及以上对照时，把日语以外结果里的 'KB' 替换为 'kB'（按 Android 9–13 或 8.0 及更早对照时单位名取框架资源 kilobyteShort：9–13 里德、日、韩、波兰、葡萄牙语（pt-PT 除外）、繁体中文（台湾）等本身就是 'KB'，7.x 及更早连英文也是 'KB'，按该语言的框架资源值决定换不换）；取不到本地化结果时的固定回退也写 'kB'。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 平台资源 android-30、android-33；源码 android-36.1；AOSP frameworks/base 7.0 至 15 的发布标签、external/icu 14.0.0_r75、15.0.0_r36、16.0.0_r4。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕Formatter.formatFileSize、formatShortFileSize 对 KB 及以上的单位名：Android 14 及以上（到 android-36.1）和 8.1 用 ICU MeasureFormat 的 SHORT 宽度、按 context 的首选语言给出；9–13 和 8.0 及更早用框架字符串资源 kilobyteShort、megabyteShort 等
- 〔适用情境 / 做法第 1 步〕Android 9–13 框架资源 kilobyteShort（按 android-30、33 资源）：无语言限定的基准资源和多数语言为 'kB'（含简体中文、en-GB 等）；af、de、es-US、ja、ko、lt、mk、pl、pt、pt-BR、sl、uz、zh-TW 为 'KB'，nl 为带前导空格的 ' KB'；ru、uk、be、bg、kk 为 'КБ'，fr-CA 为 'ko'，fr 在 android-30 为 'Ko'、android-33 为 'ko'；ar、fa、hi、ta、ka、hy、mn、ky、fi（'kt'）等另用本地文字或缩写，按目标语言的资源值取
- 〔适用情境〕Android 8.0 的框架资源 kilobyteShort：英文基准资源为 'kB'，日语、德语为 'KB'；7.x 英文、日语、德语都是 'KB'
- 〔原因 / 做法第 1 步〕Android 14–16 的 ICU 短格式 digital-kilobyte：英语及多数语言（含德、西、葡、波兰、中文）为 '{0} kB'，日语 '{0} KB'，韩语 '{0}kB'（无空格），法语 '{0} ko'（窄不换行空格 U+202F，fr-CA 为普通空格），俄、乌、哈萨克语 '{0} кБ'，白俄罗斯语 '{0} КБ'
- 〔原因〕鸿蒙英文环境下 intl.NumberFormat 以 style:'unit'、unit:'kilobyte'、unitDisplay:'short' 格式化千字节，输出的单位是 'KB'
- 〔原因〕鸿蒙 intl 模块按 CLDR 数据实现，结果会随 CLDR 版本调整（API 12 对应 CLDR 42），文档要求不对返回格式硬编码或做假设性判断
- 〔做法第 1 步〕单位格式写法：从 '@kit.LocalizationKit' 导入 intl，new intl.NumberFormat(locale, { style: 'unit', unit: 'kilobyte', unitDisplay: 'short', minimumFractionDigits, maximumFractionDigits }).format(n) 返回带数字的整串；unitDisplay 默认 short，minimumFractionDigits 默认 0、maximumFractionDigits 默认 3，useGrouping 默认 true，roundingMode（API 18）默认 halfExpand
- 〔适用情境 / 做法第 1 步〕安卓 8.0 起 formatFileSize 按 1000 进位（7.x 按 1024），数值大于 900 就进到下一级单位；formatFileSize 的小数位：小于 100 两位、100 起 0 位；formatShortFileSize：小于 1 两位、1 到 10 一位、10 起 0 位；字节级不带小数；固定位数（末尾 0 保留）
- 〔做法第 1 步〕字节级的单位安卓不取 ICU，用框架资源 byteShort（基准资源为 'B'，源码注明 ICU 会拼成 byte；部分语言另有取值，按 android-36 资源：fr 'octet(s)'、fr-CA 'o'、ru、uk、be、kk、ky 'Б'、fi 't'、da 'b'，ar、fa、am、hy、ka 等用本地文字）与数字按框架资源 fileSizeSuffix 拼接：基准为 '%1$s %2$s'（按 android-33、android-36 资源，cs、de、es-US、fr、lt、lv、ru、sk 中间是不换行空格 U+00A0，ko 无空格，sw 单位在前）；9–13 与 8.0 及更早的 KB 及以上单位也用 fileSizeSuffix 拼接。RTL 语言下整串另包一层双向控制字符
