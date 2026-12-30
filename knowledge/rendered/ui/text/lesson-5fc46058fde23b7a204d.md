# 显示值按源端渲染它的 UI 代码与格式资源生成：换算系数、小数位与标签拼接不凭字段名、单位标签或模型原始字段推算

## 何时使用

功能实现与接线阶段，把运行态模型字段（字节计数、速率、接口类型与地址标志）接到统计卡、地址行等显示文本与图表序列时；规格提取阶段为这类显示对接点写契约时

## 适用情境

源端模型字段带量纲或分项标志（BytesPerSecond、completedBytes、interfaceType 加 isPrivate/isLinkLocal），界面再由另一个 UI 文件用格式化函数、NumberFormat 或格式串资源（如 "%1$s (%2$s)"）换算、取整或拼成显示文字；目标派工或页面壳只给出 bps、sentMb、networkLine 一类简写字段名或单个字符串槽位。

## 原因

字段名和标签只说明显示什么，不说明怎样换算：字节/秒配 Mbps 标签要先乘 8，按 1_000_000 算的 MB 是 10^6 字节而不是 MiB，NumberFormat 的 maximumFractionDigits 不补尾零而 toFixed 会补；网络说明由类型标签与地址类别经格式串组成，模型里附带的接口名只是原始字段。不打开渲染代码就会写出量级差 8 倍、小数位与前缀都不对的显示，编译与结构检查发现不了。

## 做法

1. 写显示表达式前打开源端渲染该字段的 UI 代码（输入或页头注释点名的锚点优先），逐项抄出换算式、取整规则和格式串，再写目标表达式；汇总文本、图表序列与逐行显示用同一换算。
2. 写换算前核三项：源字段量纲（BytesPerSecond 是字节/秒）；标签单位（Mbps 为 10^6 比特/秒，源端按 /1_000_000 算 MB 时就是 10^6 字节，不用 1048576）；小数规则（NumberFormat/DecimalFormat 的 maximumFractionDigits 是最多 N 位、不补尾零（尾零只补到 minimumFractionDigits 位，它来自 setMinimumFractionDigits、DecimalFormat 模式小数点后 0 的个数（如 "#,#00.0#" 至少 1 位）或货币格式器按货币调整的位数，源端有这几种设定就照补；源端没调 setRoundingMode 时按 HALF_EVEN 舍入），不用 toFixed(N) 代替；同一组统计里不同字段可能用不同格式器，如帧率用整数格式）。
3. 源端用格式串资源拼标签时，目标格式化同名资源（含前缀与换行），模型里的接口名、枚举原值不直接显示；目标平台缺某个分项（如逐接口类型：@ohos.net.connection 只能按处于连接状态的网络（NetHandle）取网卡名和承载类型，不在其中的网卡取不到）时，沿用源端的回退推断规则（如按接口名前缀推断类型、回环优先）生成同一语义，不以原始字段顶替。
4. 规格或派工把显示值交给其他单元回填时，在对接点写明量纲、换算系数、小数位与格式资源，或把源端 UI 格式化文件列入可读范围，不只写 bps、network 这类简写。

来源支持：3 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1（java.text.NumberFormat、java.text.DecimalFormat、android.content.res.Resources）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 2 步〕安卓 java.text.NumberFormat 的 setMaximumFractionDigits(n) 设小数部分最多显示 n 位（小于 0 按 0）；小数尾零只补到 minimumFractionDigits 位；max 设得比 min 小时 min 跟着降到 max，setMinimumFractionDigits 设得比 max 大时 max 跟着升。DecimalFormat 的这两个位数也由模式定：小数点后 0 的个数是最少位，0 与 # 合计是最多位（如 "#,#00.0#" 为最少 1 位、最多 2 位）；getCurrencyInstance 得到的格式器按该货币的小数位数（Currency.getDefaultFractionDigits）调整这两个位数
- 〔做法第 2 步〕安卓 java.text.DecimalFormat 没调 setRoundingMode 时按 RoundingMode.HALF_EVEN 舍入（恰好一半时取偶数位）；NumberFormat.getIntegerInstance 返回的格式器最多 0 位小数、按 HALF_EVEN 舍入到整数，解析时只取整数部分
- 〔做法第 2 步〕安卓的 NumberFormat.getInstance(locale) 与 getNumberInstance(locale) 按该 locale 的数字模式和 DecimalFormatSymbols 建 DecimalFormat，分组、分组分隔符和小数点都随 locale；不传 locale 时取默认的 FORMAT locale
- 〔原因 / 做法第 2 步〕ArkTS（TypeScript 标准库声明）的 Number.prototype.toFixed(fractionDigits?: number): string 按定点写法返回，小数点后固定 fractionDigits 位（0–20），位数不够补 0
- 〔做法第 2 步〕@ohos.intl 的数字格式化：import { intl } from '@kit.LocalizationKit'；new intl.NumberFormat(locale: string | Array<string>, options?: NumberOptions)，format(num: number): string。NumberOptions 的 minimumFractionDigits 取值 0–20、不设时 0；maximumFractionDigits 取值 1–21、不设时 3（文档和声明的取值范围都不含 0）；useGrouping 不设时 true（分组显示）；roundingMode（API 18 起）不设时为 'halfExpand'（恰好一半时远离零），可设 'halfEven' 等。接口基于 CLDR，结果只用于界面显示
- 〔做法第 3 步〕安卓 Resources.getString(id, formatArgs) 先取字符串资源，再用资源配置里首选的 locale 调 String.format 替换 %1$s 一类占位符；返回的是去掉了样式信息的纯文本 String
- 〔做法第 3 步〕鸿蒙字符串资源带占位符时，用 $r('app.string.名字', 参数1, 参数2) 或 resourceManager 的 getStringSync(resId: number, ...args: Array<string | number>)（API 10 起）按顺序替换；支持的占位符是 %d、%f、%s、%%（转义为 %）和 %数字$d、%数字$f、%数字$s（数字从 1 起，%1$s 用第一个参数），文档列出的写法里没有带宽度或精度的（如 %.1f）；格式化失败报错误码 9001007
- 〔做法第 3 步〕@ohos.net.connection（import { connection } from '@kit.NetworkKit'，以下接口都要 ohos.permission.GET_NETWORK_INFO 权限）：connection.getAllNetsSync(): Array<NetHandle>（API 10 起）返回所有处于连接状态的网络；对每个 NetHandle，getConnectionPropertiesSync(netHandle)（API 10 起）给 ConnectionProperties.interfaceName（网卡名）和 linkAddresses（可能为空），getNetCapabilitiesSync(netHandle)（API 10 起）给 NetCapabilities.bearerTypes（只含一种 NetBearType：BEARER_CELLULAR=0、BEARER_WIFI=1、BEARER_BLUETOOTH=2（API 12 起）、BEARER_ETHERNET=3、BEARER_VPN=4（API 12 起））
