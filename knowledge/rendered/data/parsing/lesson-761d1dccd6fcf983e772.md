# 用手写或容错 XML 解析替代源端整体校验的解析库读取导入文件时，写库前补齐库的良构与结构校验，不过就整体失败、不写库

## 何时使用

数据层实现阶段，目标没有等价解析库、改用手写或容错 XML 解析实现文件导入（如 OPML 订阅导入），决定写库前如何判定文件有效时；规格指定平台严格解析器、实现者准备改用手写解析时

## 适用情境

源端用整体解析的库读取导入文件（如 OPML 解析库），标签未闭合、文件提前结束、根元素或必需属性与子元素不符时抛异常，解析返回后才逐组写库；目标改用按已读部分返回树的手写或容错 XML 读取器，或在任意层查找节点的宽松取法，再把解析出的分组和条目批量写入数据库。

## 例外与边界

- 源端所用解析库本身就按已读部分返回、不对残缺文件抛错时，照源库的接受范围实现，不额外收紧

## 原因

容错解析器对截断或残缺文件不报错，按已读部分返回结构；源库在解析阶段完成的良构与结构校验随替换一起消失，「解析异常上抛、不写库」的约定落空：坏文件里能读出的分组和条目被写进数据库，界面也不提示错误。

## 做法

1. 替换前列出源库在返回结果前做的校验：良构（标签闭合、文件没有提前结束）、根元素、必需属性与必需子元素（如 be.ceau opml-parser 1.0.0–3.1.0 要求根元素 opml 带 version 属性、head 与 body 元素各恰好一个，且文档结束时不能有未闭合的元素）；在解析结果交给写库之前逐项补齐，任一项不满足就抛错，不写入任何记录；节点按源库的定位方式取（如根元素下的 body），不改成任意层查找。
2. 良构校验可以用 @kit.ArkTS 的 xml.XmlPullParser 把全文遍历一遍：捕获解析异常，同时记录根元素是否收到结束标签（用 parseXml 配 tokenValueCallbackFunction，收到 EventType.END_TAG 且 ParseInfo.getDepth() 为 1 即根元素闭合；文档没有写输入不良构时 parseXml 会抛错，所以两样都要判），有异常或根元素未闭合都判失败；规格指定严格解析器而实现改用手写解析时，至少让手写解析器在未闭合标签和文件提前结束时抛错。

## 可选检查

- 用一份尾部缺根元素结束标签的截断文件和一份缺必需属性的文件各导入一次，确认报错且数据库没有新增

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1；be.ceau:opml-parser 0.1.1–3.1.0 全部 8 个版本（官方仓库的源码包，逐版比对）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1 步〕be.ceau:opml-parser 1.0.0–3.1.0 的 OpmlParser.parse(InputStream | Reader | String) 用 XmlPullParser 把整份文档读到 END_DOCUMENT 后才构造 Opml 返回；文档结束时还有未闭合的元素就抛 OpmlParseException("XML invalid, unclosed tags [由内到外的元素名]")；opml 元素没有 version 属性抛 OpmlParseException("opml element does not have required attribute version")；底层的 XmlPullParserException、IOException 也包成 OpmlParseException 抛出；parse(String) 传 null 或空白串抛 IllegalArgumentException
- 〔做法第 1 步〕同一范围（1.0.0–3.1.0）里，文档没有 opml、head 或 body 元素各抛 OpmlParseException（"XML invalid, no <head> element" 一类）；出现第二个 head 或 body 抛（3.1.0 起第二个 opml 也抛）；opml、body、outline 里直接出现非空白文本抛；同一个 outline 的同名属性出现两次抛；根元素不是 opml 的抛（1.0.0–3.0.0 要求根元素名为 opml，3.1.0 起只对不带命名空间的其他元素抛）
- 〔做法第 1 步〕body 里出现 outline 以外的元素：1.0.0–3.0.0 一律抛 OpmlParseException；3.1.0 起只对不带命名空间的抛，带命名空间的自定义元素放行。head 里：1.0.0–3.1.0 都对 expansionState 不是逗号分隔的整数、vertScrollState 与 window* 不是整数抛，也都对 head 子元素里再嵌套元素抛（3.1.0 起带命名空间的自定义元素里可以嵌套）；3.1.0 起另对标准子元素重复出现、不带命名空间的非标准子元素抛，1.0.0–3.0.0 不查这两项。body 结束时还有未闭合的 outline 各版都抛（严格模式的 XmlPullParser 会先以结束标签不配对报错，同样包成 OpmlParseException）；0.1.1 是另一套 API（be.ceau.opml.Parser），没有 OpmlParseException
- 〔适用情境 / 做法第 1 步〕安卓上 XmlPullParserFactory.newInstance().newPullParser() 得到的是 com.android.org.kxml2.io.KXmlParser，没有另设 relaxed 特性时按严格模式解析；输入在两个标签之间结束时，next() 返回 END_DOCUMENT、不抛错，不管还有没有未闭合的元素：末尾没有文本时直接返回 END_DOCUMENT；还有未闭合的元素、末尾有文本（含只有空白）时先返回这段 TEXT，下一次 next() 再返回 END_DOCUMENT；例外是根元素已闭合（深度为 0）之后的末尾文本——只含空白的被跳过、直接返回 END_DOCUMENT，含非空白字符的抛 XmlPullParserException（Unexpected token）；在标签、属性值、注释或 CDATA 中间结束（消息因位置而异，如 Unexpected EOF、Dangling <），或结束标签与开始标签不配对（expected: /x read: y）时抛 XmlPullParserException
- 〔原因 / 做法第 1 步〕安卓设备上，用 opml-parser 解析尾部缺 </body></opml> 的截断文件和缺 version 属性的文件都在解析阶段抛 OpmlParseException、不返回任何分组，截断文件的消息为「XML invalid, unclosed tags [body, opml]」
- 〔做法第 2 步〕xml 从 @kit.ArkTS 导入（import { xml } from '@kit.ArkTS'）；构造 new xml.XmlPullParser(buffer: ArrayBuffer | DataView, encoding?: string)（首段 @since 8，encoding 目前只支持 'utf-8'）；parseXml(option: ParseOptions): void 自 API 14 起，旧的 parse(option: ParseOptions) 自 API 14 起废弃；ParseOptions 有 supportDoctype?、ignoreNameSpace?（默认 false）、tagValueCallbackFunction?: (name: string, value: string) => boolean、attributeValueCallbackFunction?: (name: string, value: string) => boolean、tokenValueCallbackFunction?: (eventType: EventType, value: ParseInfo) => boolean、attributeWithTagCallbackFunction?（API 20 起）；ParseInfo 有 getDepth(): number、getName(): string、getLineNumber()、getColumnNumber() 等
- 〔做法第 2 步〕parseXml 和旧的 parse 在声明里只列了错误码 401（参数缺失或类型不对）；文档没有写输入 XML 不良构（标签未闭合、文件提前结束）时是抛错还是正常结束，开发指南的注意事项只要求「确保传入的XML数据符合标准格式」
- 〔做法第 2 步〕XmlPullParser 解析时事件按 START_DOCUMENT → START_TAG → TEXT/CDSECT → END_TAG → END_DOCUMENT 的顺序经 tokenValueCallbackFunction 送出；EventType 取值 START_DOCUMENT 0、END_DOCUMENT 1、START_TAG 2、END_TAG 3、TEXT 4、CDSECT 5、COMMENT 6、DOCDECL 7、INSTRUCTION 8、ENTITY_REFERENCE 9、WHITESPACE 10；开发指南的示例里根元素的 START_TAG 和 END_TAG 的 getDepth() 都是 1，START_DOCUMENT、END_DOCUMENT 为 0；tagValueCallbackFunction、attributeValueCallbackFunction 返回 true 继续、false 停止解析，指南示例里 tokenValueCallbackFunction 也按这个约定返回
