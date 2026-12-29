# DecimalFormat、BigDecimal 舍入与 Float/Double 转字符串按源 API 语义复刻：HALF_EVEN，未传 Locale 时小数点与数字符号取应用偏好语言（Locale.getDefault 跟随应用语言，不是系统区域），Float/Double.toString 的十进制串与“.0”；不用 Math.round、toFixed、无参 intl.NumberFormat 或模板串顶替

## 何时使用

实现阶段把 Kotlin/Android 的数值转文本函数（DecimalFormat 模式串、Float.toBigDecimal().setScale、Float 的 toString 或字符串模板）翻译成 ArkTS 共享工具或页面内函数时；规格提取阶段为这些格式化函数写映射与验收判例时；修改已有共享数值工具时

## 适用情境

源端用 android.icu.text.DecimalFormat 或 java.text.DecimalFormat（"0.#"、"0.00"、",##0.00" 等模式）生成显示文本且未传 Locale，用 Float.toBigDecimal().setScale(n, RoundingMode.HALF_EVEN).toFloat() 舍入，或把 Float 值直接 toString、写进字符串模板或字符串资源参数；应用可单独设置应用语言；目标 number 为双精度，准备用 Math.round(v*10)/10、toFixed(n)、无参 intl.NumberFormat 或模板字符串实现；共享数值工具与页面可能各有一份同名函数。源端构造时传了 Locale 或 DecimalFormatSymbols 的（如 new DecimalFormat(pattern, DecimalFormatSymbols(Locale.US))、NumberFormat.getInstance(Locale.ROOT)），符号按传入的 Locale 取，目标写死对应符号（如“.”）是对的，不改成应用偏好语言；按应用偏好语言取只针对没传 Locale 的调用。 也包括 Double 值直接写进字符串模板或 toString（整数值显示为“2.0”）。

## 原因

这些源 API 带隐含语义：DecimalFormat 默认 HALF_EVEN，并按 Locale.getDefault() 输出小数点与数字符号，设置了应用语言时它就是应用语言而不是系统区域；Float.toBigDecimal 以 Float.toString 产生的十进制串为起点再舍入；Kotlin/Java 的 Float.toString 对整数值输出“30.0”。Math.round 对半值向正无穷进位，toFixed 按双精度二进制值舍入且固定输出“.”，无参 intl.NumberFormat 取系统区域，JS 数字串对整数值不带“.0”；把 Float 当双精度运算还会暴露 float32 误差。近似实现在多数样例上碰巧一致，只在半值、非英语应用语言与整数值上偏离。String.format("%.Nf") 是另一套规则（HALF_UP），见 Java 标准库兼容函数的经验。

## 做法

1. 源端调用的是第三方库或应用自己封装的格式化方法、由它在内部调用 DecimalFormat 时，先读该版本封装在格式化之前做了什么（如先按 roundToLong 取整到指定位数、对 NaN/∞ 返回占位符），目标按同一顺序实现，下面的舍入规则只用于封装实际传给 DecimalFormat 的值；封装实现读不到时，不据本条改写已有的舍入和测试期望，先按依赖坐标取库，仍取不到登记为未核实。按源 API 逐项实现目标函数：DecimalFormat 用 HALF_EVEN（源端调用了 setRoundingMode 就照设置），是不是中点按源值 Double.toString 的十进制数字判断、不按二进制精确值（"0.0" 下 0.15 得 "0.2"、0.45 得 "0.4"）：目标对 String(v)（Float 源值用 String(Math.fround(v))）的数字串做十进制舍入，不按 v 乘 10 的幂后的二进制结果判断（绝对值在 [10^-7, 10^16) 内 String(v) 与 Double.toString 的数字相同），最少与最多小数位取自模式串（"0.#" 为 0～1 位，"0.00" 固定 2 位）；小数点与数字符号按 Locale.getDefault() 语义取应用偏好语言，目标用 new intl.NumberFormat(i18n.System.getAppPreferredLanguage()) 探测，不用无参构造、toLocaleString() 或系统区域，也不固定写“.”。
2. 源值是 Float 时先按 float32 取值（Math.fround），BigDecimal 舍入从该值的 Float.toString 十进制串开始；Float 直接转字符串（toString、字符串模板、资源参数）时按 Float.toString 输出：float32 的最短往返十进制，整数值保留“.0”，数量级在 [10^-3, 10^7) 之外为 E 记数；短写法：按 1..9 位依次 toPrecision，每个位数 p 把 toPrecision(p) 和它末位加 1、减 1 的两个 p 位邻值都当候选，留下往返的，取最接近原值的，一样近时取末位为偶数的（远近按精确十进制差比较，不用 double 相减）：toPrecision 遇到中点向绝对值大的一侧进位而 Java 取偶，如 1173722.25f 在 Java 上是 "1173722.2"，只用 toPrecision(8) 得 "1173722.3"；原值是 2 的整数次幂时下侧的往返区间只有上侧的一半宽，最接近的候选可能不往返而另一侧的往返；取首个经 Math.fround(parseFloat(s)) 往返等于原 float32 值的结果；首个是 1 位时再看 2 位的 toPrecision，它也往返且比 1 位的更接近原值时取 2 位；整数值补“.0”。 源值是 Double 时按 Double.toString 输出：整数值同样保留“.0”，数量级在 [10^-3, 10^7) 之外为 E 记数（边界与写法同 Float）；数字串在绝对值处于 [10^-7, 10^16) 时按与 Float 相同的选法取双精度的最短往返十进制，这个范围之外 android-36.1 源码里的 Double.toString（String.valueOf(double) 同）用的旧 FloatingDecimal 算法有一部分值比最短多出位数或末位不同（如 1.0E23 输出 9.999999999999999E22、2^-24 输出 5.9604644775390625E-8、2×Double.MIN_VALUE 输出 1.0E-323），同一份源码里的 StringBuilder.append(double)（拼接编译成 StringBuilder 追加时走它）则不论数量级都按最短选法（这三个值依次输出 1.0E23、5.960464477539063E-8、9.9E-324；这是 AOSP android-15.0.0_r20 起等较新标签和 android-16 的实现，android-14 与 android-15 的部分标签里 append(double) 也用旧算法，输出与 Double.toString 相同），源值会落到这个范围之外时按源端实际经过的那个 API 照 Android 源码的对应算法实现；不直接用 String(v) 或模板串输出。
3. 规格为格式化函数写映射时同时写舍入模式、应用语言下的小数点与 Float→String 规则，判例与所声明的舍入一致（HALF_EVEN 下 "0.#" 格式化 15.25 得 "15.2"），不配“四舍五入”式的例子。
4. 修改共享数值工具时对照源码与自己的源码笔记逐个函数核对；同文件里已有实现与源语义不符的函数（笔记写 HALF_EVEN、实现却是 Math.round）一并修正或登记，不只改派工点名的那个。

## 可选检查

- 最小样例："0.#" 下 15.25 → "15.2"；系统语言英语、应用语言德语时 "0.#" 下 12.5 → "12,5"；30f 直接转字符串 → "30.0"

来源支持：6 张卡 · 5 次迁移 · 5 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 android-36.1 的源码（另把其中 jdk.internal.math 的 FloatingDecimal、DoubleToDecimal 在 JDK 21 上编译运行逐值比对）；org.jetbrains.kotlin:kotlin-stdlib 2.3.20（字节码、Maven Central 源码包）；本次增量另读 kotlin-stdlib 2.3.20 源码包的 roundToLong、android-36.1 源码里 ICU 对负零与 NaN、无穷的格式化。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕java.text.DecimalFormat 和 android.icu.text.DecimalFormat 在应用没有另调 setRoundingMode 时都按 HALF_EVEN（中点取偶）舍入；安卓上 java.text.DecimalFormat 的 format 交给 ICU 的 DecimalFormat 做，ICU 格式化 double 时遇到可能正落在舍入中点上的值，改取 Double.toString 给出的十进制数字再舍入，所以是不是中点按这串十进制数字判断、不按二进制精确值："0.0" 下 0.15 得 0.2、0.45 得 0.4（0.15 的二进制值略小于 0.15、0.45 的略大于 0.45，按二进制精确值舍入会得 0.1、0.5）；Float 参数先转成 double（Java 按 format(double) 拓宽，Kotlin 装箱后经 format(Object) 取 doubleValue()）再照此处理
- 〔原因 / 做法第 1 步〕DecimalFormat(String pattern) 没传 Locale 时，小数点、分组符等符号取 Locale.getDefault(Locale.Category.FORMAT)；ICU 版取 ULocale.getDefault(Category.FORMAT)
- 〔原因〕应用没有另设 Locale.setDefault 时，进程的默认 Locale 由框架设成应用 Context 资源配置里的首个 locale：进程绑定应用时和每次配置变化后，ConfigurationController.updateLocaleListFromAppContext 调 LocaleList.setDefault，后者调 Locale.setDefault，同时设置 DISPLAY 和 FORMAT 两类默认值；应用代码自己调了 Locale.setDefault 的，以应用设的为准，直到下一次配置变化时又被框架设回
- 〔原因 / 做法第 1 步〕系统语言英语、应用语言设为德语时：安卓上未传 Locale 的 DecimalFormat(",##0.00") 输出 0,00；鸿蒙（HarmonyOS 6.1.0，API 23）上无参 new intl.NumberFormat() 格式化同一数值输出 0.00
- 〔原因 / 做法第 1 步〕intl.NumberFormat 的无参构造和 NumberOptions.locale 不写时都用系统当前区域；应用偏好语言决定优先加载哪种语言的资源，文档要求开发者自己把国际化特性的区域设为偏好语言
- 〔做法第 1 步〕Kotlin 的 Double.roundToLong()、Float.roundToLong()（JVM 上经 java.lang.Math.round）取最近整数、正好一半时向正无穷进（2.5 得 3，-2.5 得 -2）；值为 NaN 时抛 IllegalArgumentException，超出 Long 范围（含正负无穷）时取 Long.MAX_VALUE 或 Long.MIN_VALUE；结果是 Long、没有负零，-0.4 取整得 0
- 〔做法第 1 步〕安卓 DecimalFormat（java.text 版交给 ICU）格式化 -0.0，或舍入后为零的负数时，结果带负号（"0.#" 下 -0.04 得 "-0"）；NaN 和无穷不抛异常，按区域符号输出（符号缺省为 NaN、∞，负无穷带负号），应用没有另设 DecimalFormatSymbols 时按区域数据取
- 〔做法第 1 步〕NumberOptions 不写时 roundingMode 为 halfExpand（中点远离零），可选 halfEven（API 18 起）；minimumFractionDigits 为 0、maximumFractionDigits 为 3，useGrouping 为 true
- 〔做法第 2 步〕Kotlin 的 Float.toBigDecimal() 等于 BigDecimal(String.valueOf(f))，String.valueOf(float) 又等于 Float.toString(f)：BigDecimal 从 Float.toString 产生的十进制串构造
- 〔做法第 2 步〕android-36.1 的 Float.toString 选法：在按 IEEE 754 就近舍入后等于原值的十进制数里，先取长度最短（记为 p）的那些（p 为 1 时把 2 位的也算进来），再取其中最接近原值的一个，两个一样近时取有效数字为偶数的，所以结果几乎总是最短的；格式：十进制指数 e 在 [-3, 0) 写成 0.0…，在 [0, 7) 写定点且至少一位小数（123×10^2 写成 12300.0），其余用科学计数（1.0E23、1.23E-19）；零写成 0.0 或 -0.0；版本：AOSP 平台源码 android-15.0.0_r20、r30、r36 与 android-16.0.0_r1、r4 用这套 FloatToDecimal，android-14.0.0_r75（14 的最后一个标签）、android-15.0.0_r1、r5、r10、r15、r25 以及 ART 主线模块标签到 aml_art_351410020 为止用旧的 FloatingDecimal，更早的大版本没有逐个核；旧算法与 FloatToDecimal 在绝对值 [10^-3, 10^7) 内按位型抽样约 2140 万个没有找到不同，这个范围之外有一部分值输出不同
- 〔做法第 2 步〕android-36.1 的 Double.toString(double)（String.valueOf(double) 直接调它）用旧的 FloatingDecimal 算法，不是 Float.toString 用的 FloatToDecimal；格式与 Float.toString 相同：绝对值在 [10^-3, 10^7) 内写定点、小数部分至少一位（2.0、30.0、0.001），之外写科学计数（1.0E7、9.99E-4，尾数至少一位小数，指数不带加号），零写成 0.0 或 -0.0；数字串：javadoc 写小数部分至少一位、此外只写到能与相邻 double 区分为止；与同一份源码里的最短算法 DoubleToDecimal 逐值比对，绝对值在 [10^-7, 10^16) 内没有找到不同，之外有一部分值多出位数或末位不同：10^16 及以上如 1.0E23 得 9.999999999999999E22、2.0E23 得 1.9999999999999998E23、8.41E21 得 8.409999999999999E21，10^-7 以下如 2^-24 得 5.9604644775390625E-8（最短为 5.960464477539063E-8），次正规数里如 2×Double.MIN_VALUE 得 1.0E-323（最短选法首个是 1 位时再比 2 位，得 9.9E-324）；Double.MIN_VALUE 两者都得 4.9E-324；AOSP 平台源码 android-14.0.0_r75、android-15.0.0_r36、android-16.0.0_r1 与 r4 的 Double.toString 同样用 FloatingDecimal
- 〔做法第 2 步〕android-36.1 的 StringBuilder.append(double)、StringBuffer.append(double)（都经 AbstractStringBuilder.append(double)）用从 Java 21 导入的 DoubleToDecimal，与 Float.toString 的 FloatToDecimal 是同一套 Schubfach 最短算法，格式与 Double.toString 相同；javadoc 写它的效果等同 String.valueOf(double)，实现上在绝对值 [10^-7, 10^16) 之外的一部分值与 Double.toString 输出不同（如 1.0E23、2×Double.MIN_VALUE 追加得 1.0E23、9.9E-324，Double.toString 依次得 9.999999999999999E22、1.0E-323）；版本：AOSP 平台源码 android-15.0.0_r20、r30、r36 与 android-16.0.0_r1、r4 的 append(double) 用 DoubleToDecimal，android-14.0.0_r1、r75 与 android-15.0.0_r1、r5、r10、r15、r25 用旧的 FloatingDecimal，与 Double.toString 输出相同
- 〔做法第 2 步〕Kotlin 的 Double.toBigDecimal() 与 Float.toBigDecimal() 一样是 BigDecimal(this.toString())（InlineOnly，内联进调用处；带 MathContext 的重载同样先转字符串），即从 Double.toString 产生的十进制串构造
