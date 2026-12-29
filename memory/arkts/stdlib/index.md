# arkts/stdlib

Java 标准库与语言语义到 ArkTS 的等价实现：读行、split/trim、BOM、String.format 与 Locale、Calendar 周规则，HashSet/HashMap 迭代序、有符号 byte 比较与 switch 返回码；DecimalFormat、BigDecimal 舍入与 Float.toString 的数值转文本，位置参数的字面插入（避开 String.replace 替换模式）；Java/ICU 正则字符类与单遍替换、split("")、compareToIgnoreCase、List.remove 与 Android 工具类（Base64、Uri、getType）的语义；Kotlin 严格解析（toIntOrNull、ZonedDateTime.parse、类型化解码）、字符串判定的大小写与 trim 语义、以 java.net.URL 抛错判定绝对性的替代

[上一级](../index.md)

## 本级经验

- [DecimalFormat、BigDecimal 舍入与 Float/Double 转字符串按源 API 语义复刻：HALF_EVEN，未传 Locale 时小数点与数字符号取应用偏好语言（Locale.getDefault 跟随应用语言，不是系统区域），Float/Double.toString 的十进制串与“.0”；不用 Math.round、toFixed、无参 intl.NumberFormat 或模板串顶替](lesson-ae093dedda604fddf17e.lesson.md)
  - 时机：实现阶段把 Kotlin/Android 的数值转文本函数（DecimalFormat 模式串、Float.toBigDecimal().setScale、Float 的 toString 或字符串模板）翻译成 ArkTS 共享工具或页面内函数时；规格提取阶段为这些格式化函数写映射与验收判例时；修改已有共享数值工具时
  - 情境：源端用 android.icu.text.DecimalFormat 或 java.text.DecimalFormat（"0.#"、"0.00"、",##0.00" 等模式）生成显示文本且未传 Locale，用 Float.toBigDecimal().setScale(n, RoundingMode.HALF_EVEN).toFloat() 舍入，或把 Float 值直接 toString、写进字符串模板或字符串资源参数；应用可单独设置应用语言；目标 number 为双精度，准备用 Math.round(v*10)/10、toFixed(n)、无参 intl.NumberFormat 或模板字符串实现；共享数值工具与页面可能各有一份同名函数。源端构造时传了 Locale 或 DecimalFormatSymbols 的（如 new DecimalFormat(pattern, DecimalFormatSymbols(Locale.US))、NumberFormat.getInstance(Locale.ROOT)），符号按传入的 Locale 取，目标写死对应符号（如“.”）是对的，不改成应用偏好语言；按应用偏好语言取只针对没传 Locale 的调用。 也包括 Double 值直接写进字符串模板或 toString（整数值显示为“2.0”）。
- [Java 文本读行、split/trim、BOM、String.format、SimpleDateFormat/Calendar 的时区与周规则不用同名 JS API 近似：按 Java 语义集中实现兼容函数，未 setTimeZone 的格式化按构造时默认时区取本地字段](lesson-237091b9b04bc4cd340b.lesson.md)
  - 时机：页面转换和服务/VM 抽取阶段，把 Java 标准库的读行、切分、去空白、解码、数值格式化与日历计算翻译成 ArkTS 时；把 SimpleDateFormat 格式化毫秒值（含语义像时长的值）或格式化固定 epoch 的偏移探测翻译成显式算术时；规格提取阶段为按区域格式化的数值显示写契约与验收样例时
  - 情境：源码用 BufferedReader.readLine、String.split/trim、FileReader/InputStreamReader、String.format("%.2f", float) 或 Calendar.getInstance() 的 WEEK_OF_YEAR 处理文件行、编辑框文本、百分比与日期；目标准备用 JS 的 split/trim/toFixed、TextDecoder 或手写 ISO 周换算；派工可能写“与 readFileLineByLine 等价”“数值域同 Android”。 也包括 new SimpleDateFormat(pattern, Locale) 或 Calendar 未调用 setTimeZone 就格式化一个毫秒值（变量语义像时长，如 gameTime + hourOffset×3600000），或格式化 1970-01-01T00:01Z 按本地小时位探测偏移；目标准备“不经 Date/Intl”按 UTC 手工拆 h/m/s。第 2、3 步对应的是源端的默认写法：split 传了负数 limit 时保留末尾空串、传正数 limit 时最多切成 limit 段；String.format 显式传了 Locale（如 Locale.US）时按传入的区域输出小数点和数字。按源端实际传的参数实现，不统一成丢弃末尾空串或按默认区域输出。 也包括 Kotlin 多平台代码的 expect 声明在 JVM actual 里调用不传 Locale 的 String.format，目标准备用 toFixed。
- [Java 集合迭代序、有符号 byte 比较与 switch 返回码按 Java 语义复刻：HashSet/HashMap 决定顺序时用桶序，byte 先换回 -128..127，只把源 case 列出的码判失败](lesson-1f4747c81f16e9529787.lesson.md)
  - 时机：规格提取与切片实现阶段，转写依赖 Java 集合迭代序（keySet、toArray、new ArrayList&lt;&gt;(set)）、byte 与 int 字面量比较、按返回码 switch 分支的逻辑时
  - 情境：源端用 HashSet/HashMap 的迭代序决定输出文件、尝试顺序、写入顺序或问题清单顺序；用 byte 变量与 0x81 一类 int 字面量比较；switch 只把部分返回码（如 2、-1）判为失败；目标准备用 JS Set/Map（插入序）、0–255 的 number 与相邻方法的 result !== 0 判定。
  - 例外：规格或决策明确不要求复刻集合迭代序，并在验收中写明；按实际构造的类型判断，不看变量声明成 Set/Map：源端构造的是 LinkedHashSet/LinkedHashMap（默认插入序）时，JS Set/Map 的插入序本来就一致，不改成桶序；TreeSet/TreeMap 按键排序；源端迭代后随即整体排序再输出的，按那次排序复刻即可，不需要桶序工具。
- [Java/ICU 正则、String/List 方法与 Android 工具类不按形似 JS 内建改写：先列语义差异，不等价就按源实现移植](lesson-0cbafc2ad4096001d0e8.lesson.md)
  - 时机：服务层、模型层与页面逻辑实现阶段，把源码直接调用的 Java 正则、String/List 方法或 Android 平台工具类翻译成 ArkTS 表达式时；规格提取阶段为这些调用写契约时
  - 情境：源方法体调用的是平台库而不是应用自身代码：Pattern/matches/replaceAll（\\s、\\p{L}、Pattern.quote 交替）、String.split("")、compareToIgnoreCase、List.remove(Object)、android.util.Base64.decode、Uri.parse(path).getPath()、ContentResolver.getType；目标只有 JS RegExp/String/Array 与内建解码可用，写者准备在注释里写“等价/直迁”。 也包括 Kotlin 的 contains/endsWith/startsWith（未传 ignoreCase）、lineSequence().firstOrNull(String::isNotBlank) 一类判定与截取；也包括 String.replaceFirst(…, ignoreCase)、java.net.URL.host、Patterns.WEB_URL.matcher().matches()、io.ktor.http.Url 等依赖库语义的 URL 工具函数，目标准备改用手写正则或 @ohos.url URL（WHATWG 语义）。也包括对系统选择器返回 URI 的路径做关键字子串判定，以及传给 removeIf、filter 等集合操作的谓词里访问同一列表首元素而函数体没有判空。
  - 例外：规格或差异决策已明确接受对应差异，并写明受影响的输入
- [Kotlin 严格解析（toIntOrNull、ZonedDateTime.parse、类型化解码）不改写成 parseInt、Date.parse 或 as](lesson-c1e00d34bafe6700a8ca.lesson.md)
  - 时机：数据层与服务层实现阶段，把外部字符串或 JSON 转成数值、时间或类型化对象的 Kotlin 解析调用改写为 ArkTS 时
  - 情境：源码用 toIntOrNull/toLongOrNull、ZonedDateTime.parse、Json.decodeFromString 等严格解析，失败时回落默认值、null 或保留旧值；目标侧可选 parseInt、Number、Date.parse 与 as 类型断言，它们接受的输入更宽或不做运行时检查。
  - 例外：toLongOrNull 对应的值可能超过 9007199254740991（2^53 − 1）时（如 64 位 id），整串校验后不要直接 Number()：number 已不能精确表示，范围检查和保存改用 BigInt 或保留原字符串；只有值域确定落在安全整数内（如 Int 范围、分钟数）才用 Number()。
- [手写 getString/String.format 的位置参数插入时，不把用户数据作为 String.replace 的替换串：用 split/join 或替换回调字面插入](lesson-ecbaa1723e2beb9b1aec.lesson.md)
  - 时机：实现阶段，把 Android getString(resId, args) 或 String.format 的 %1$s、%s 位置参数改写为 ArkTS 字符串拼装（自写 formatRes 一类 helper）时
  - 情境：源端 getString(R.string.x, name) 把用户输入的名称、标题插入格式串（如克隆名后缀）；目标取到格式串后准备用 s.replace('%1$s', arg) 替换占位，或复用兄弟页面已有的同类 helper。
- [映射 stackTraceToString() 时用 name: message 首行加 stack 拼装，不单用 ArkTS Error.stack](lesson-71770011d3c29e0c0dc7.lesson.md)
  - 时机：规格提取阶段映射 Throwable.stackTraceToString() 或 printStackTrace 时；崩溃上报与错误日志实现阶段，把捕获到的 ArkTS Error 写成报告文本时
  - 情境：安卓用 Throwable.stackTraceToString() 生成崩溃或错误报告（首行是 Throwable.toString()：异常类全名，消息不为 null 时再接「: 消息」；其后每帧一行 at 栈帧；有被抑制的异常时接 Suppressed: 段，有 cause 时再接 Caused by: 段），报告页显示或复制这段文本；目标经 errorManager 的 onException 或 try/catch 拿到 Error 对象，规格或实现准备把 error.stack 当作同等的完整文本，只在 stack 为空时才用 name 与 message。
- [源端取 Period 的 days/months/years 时按历法分量实现，不当成总天数](lesson-36a7a395c035412ea18a.lesson.md)
  - 时机：实现阶段把 LocalDate.until / Period.between 取分量的表达式翻成目标日期运算时；规格提取阶段为这类阈值写契约时
  - 情境：源码用 a.until(b).days 或 Period.between(a, b).days/months/years/toTotalMonths() 做阈值比较或显示，目标日期类型没有 Period，需要手写日期运算。
