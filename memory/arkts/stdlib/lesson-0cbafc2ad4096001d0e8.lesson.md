# Java/ICU 正则、String/List 方法与 Android 工具类不按形似 JS 内建改写：先列语义差异，不等价就按源实现移植

ID：`lesson-0cbafc2ad4096001d0e8` · 版本：5

[本主题](index.md)

## 何时使用

服务层、模型层与页面逻辑实现阶段，把源码直接调用的 Java 正则、String/List 方法或 Android 平台工具类翻译成 ArkTS 表达式时；规格提取阶段为这些调用写契约时

## 适用情境

源方法体调用的是平台库而不是应用自身代码：Pattern/matches/replaceAll（\s、\p{L}、Pattern.quote 交替）、String.split("")、compareToIgnoreCase、List.remove(Object)、android.util.Base64.decode、Uri.parse(path).getPath()、ContentResolver.getType；目标只有 JS RegExp/String/Array 与内建解码可用，写者准备在注释里写“等价/直迁”。 也包括 Kotlin 的 contains/endsWith/startsWith（未传 ignoreCase）、lineSequence().firstOrNull(String::isNotBlank) 一类判定与截取；也包括 String.replaceFirst(…, ignoreCase)、java.net.URL.host、Patterns.WEB_URL.matcher().matches()、io.ktor.http.Url 等依赖库语义的 URL 工具函数，目标准备改用手写正则或 @ohos.url URL（WHATWG 语义）。也包括对系统选择器返回 URI 的路径做关键字子串判定，以及传给 removeIf、filter 等集合操作的谓词里访问同一列表首元素而函数体没有判空。

## 例外与边界

- 规格或差异决策已明确接受对应差异，并写明受影响的输入

## 原因

这些调用与 JS 内建形似而语义不同：Android 的 java.util.regex 由 ICU 实现，\s 匹配 Unicode 空白而不只 ASCII 空白，\p{L} 不含组合标记 \p{M}；Pattern.quote 交替的 replaceAll 单遍扫描，拆成多遍 split/join 会重复替换；split("") 按码点切分而 JS 字符串按 UTF-16 单元；compareToIgnoreCase 逐字符先比大写再比小写，不等于整串小写比较；List.remove(Object) 原地移除首个相等元素，filter 新建数组并删掉全部；Base64.decode(DEFAULT) 跳过字母表外字符并按状态机处理“=”；Uri.parse(path).getPath() 剥离 scheme/authority 并做百分号解码；ContentResolver.getType 对未知扩展名常返回 application/octet-stream（例：FileProvider）。近似实现加“等价”注释收口后，编译与常规样例都通过，只在边界输入上偏离。

## 做法

1. 写“等价/直迁”前逐项列出所用调用的源端语义与 JS 内建的差异：正则字符类所属引擎、替换是否单遍、切分单位、比较规则、原地修改还是新建、解码容错、URI 解析与解码、未知值的平台默认；对不上的按源实现逐分支移植成共享函数，各调用点复用。
2. 常用对照：\s、\p{L} 按 ICU 字符集写成显式 Unicode 类并用 u 标志；Pattern.quote 交替的 replaceAll 写成一个交替正则单遍替换；split("") 用 Array.from 按码点切；compareToIgnoreCase 逐字符先比 toUpperCase 再比 toLowerCase；List.remove(Object) 用 indexOf + splice 原地移除首个；Base64.decode(DEFAULT) 移植 android.util.Base64 的解码状态机；Uri.parse(path).getPath() 先解析 scheme/authority 再百分号解码（URI 由平台选择器给出时两端形状不同：安卓系统文档选择器选文件返回的 URI 路径以 /document/ 开头（选目录返回的以 /tree/ 开头；GET_CONTENT 由其他应用应答时路径形状不保证），鸿蒙文档选择器返回 file://docs/…（从图库选媒体返回 file://media/…），只移植解析不等价——对它做的子串/前缀判定先按源端实际取值算出放行哪些文件，目标照这个放行集合写，不拿同一组关键字去匹配鸿蒙地址）；getType 未知扩展名回退 application/octet-stream 后再走源端归类；Kotlin contains/endsWith/startsWith 不传 ignoreCase 即大小写敏感，不自行加 toLowerCase，isNotBlank/isBlank 只用于判断、返回原串不 trim，lineSequence()/lines() 按 \r\n、\n、\r 分行。
3. 规格提取写这类契约时写语义点（切分与截断规则、正则引擎、舍入、解码容错、未知值默认）并标“需逐语义移植”，不用“非空白字符数”“拒绝某前缀”一类口语描述。
4. 源仓库有覆盖这些函数的单测（如 app/src/test 下的 *Test.kt）时先读，把用例当作移植样例逐条对拍；常见差异：java.net.URL.host 不含 userinfo 与端口、replaceFirst 只替换首个、Kotlin String.replace 替换全部、matcher().matches() 为整串匹配、ktor Url 接受相对路径；选用 @ohos.url URL 替代 java.net.URL 或 ktor Url 前同样用这些用例核对，不以“边缘情况可接受”跳过。源端以 URL(link) 是否抛 MalformedURLException 判定绝对、有无 scheme 或合法时，不用 new url.URL 构造器的抛错复刻：本地 @ohos.url.d.ts 中构造器标 @useinstead parseURL，已观察到它对无 scheme、相对路径与非法串不抛错，host 也省略默认端口；先用 scheme 正则（如 /^[a-zA-Z][a-zA-Z0-9+.-]*:/）判定，带 scheme 再解析校验，无 scheme 才补 http://，非绝对才按 base 解析，OrThrow 语义的调用点过滤失败项；URL(base, "/path") 取基址时按字符串截取 scheme://authority 并保留显式端口。
5. removeIf、filter、any、all、takeWhile 等带 lambda 的集合操作只对实际遍历到的元素执行谓词：谓词里的 list[0]、first()、!! 在空集合上不执行、不抛异常，规格边界样例按该操作在空集合上的结果写（removeIf 返回 false、列表不变，filter、takeWhile 得空列表，any 得 false，all 得 true）；改写成手写循环或把首元素取值提到循环外时先判空、直接返回这个结果（级联调用时空输入是正常输入），不据函数体没有判空推出“源端会崩、照搬”。

## 可选检查

- 对“等价”有疑问时，用边界输入与源端对照：emoji 与组合字符、全角空格、大小写变体、尾随分隔符、含空白或非法字符的 Base64、带 scheme 与百分号编码的路径、未知扩展名

来源支持：6 张卡 · 已知 3 次迁移（部分未记录） · 已知 3 个应用（部分未记录）

## 来源（按需复核）

- [case-33b0ca2c1f32983cc7e9](../../../store/cases/case-33b0ca2c1f32983cc7e9/75d8369b52bdc0927916f862189da687fef247ab49a3220964cb2428b3d48a17.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`75d8369b52bdc0927916f862189da687fef247ab49a3220964cb2428b3d48a17`
- [case-4b8ebe5007982e666e18](../../../store/cases/case-4b8ebe5007982e666e18/2cb1bed7f4d6ed8f0f417004bf8a147ffec21dda3626a1b721caa3bcad26bd1a.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`2cb1bed7f4d6ed8f0f417004bf8a147ffec21dda3626a1b721caa3bcad26bd1a`
- [case-63ee0b9d164865f45abd](../../../store/cases/case-63ee0b9d164865f45abd/fea515561c5e73f552b0a57ad87dc7136dfe0193ec00fd5dec3b1e6dbd5790d3.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`fea515561c5e73f552b0a57ad87dc7136dfe0193ec00fd5dec3b1e6dbd5790d3`
- [case-9ae29cfbdd66b52e86e7](../../../store/cases/case-9ae29cfbdd66b52e86e7/b9d08a507ed412ebff6faf86aa3c98c6728697e50fe92601023871bf041a80ab.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`b9d08a507ed412ebff6faf86aa3c98c6728697e50fe92601023871bf041a80ab`
- [case-bb79a6275f14f9eb5438](../../../store/cases/case-bb79a6275f14f9eb5438/fac0a5bd1bf04c695c5c0542b04618dbed1f31fab1ef443d03a0c438d514afb8.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`fac0a5bd1bf04c695c5c0542b04618dbed1f31fab1ef443d03a0c438d514afb8`
- [case-e9189514e875ef00f96f](../../../store/cases/case-e9189514e875ef00f96f/26b11c87f7f780eb38679d3d12a8d069f54ea9e47ce3f30fbc0a793832a4b9b3.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`26b11c87f7f780eb38679d3d12a8d069f54ea9e47ce3f30fbc0a793832a4b9b3`
