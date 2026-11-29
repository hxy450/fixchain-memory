# 用原生解析器替代 ROME 等订阅解析库时，按库转换器复现派生字段与缺失回退：RSS 单集 uri 取 guid，缺失时取 link

## 何时使用

数据层实现阶段，用 XmlPullParser 自写 RSS/Atom 映射替代源端订阅解析库，确定单集标识等派生字段的取值与缺失处理时

## 适用情境

源端经 ROME 的 SyndFeedInput 得到 SyndEntry，直接用 uri 等派生属性填模型（如 Episode.uri = entry.uri）；目标没有该库；规格只写到库属性名并要求输出同一语义域；任一单集转换失败会让整份订阅返回错误。

## 原因

库属性是转换器派生的结果，不是同名 XML 元素：ROME 对 RSS item 在 guid 缺失时用 link 作 uri。按“协议标识字段”只取 guid，缺 guid 的单集让必填校验抛错，整份订阅映射失败，有 guid 的单集也写不进库；把“缺 guid 必须抛错”写进自测断言会把这一假设固化。

## 做法

1. 逐项列出源码读取的库派生属性，查该库转换器源码或反编译结果，写明取值来源、优先级与缺失回退后再实现；ROME 2.1.0 的 RSS 0.94/2.0 item uri：有 guid 元素就取它的文本（文本为空也不回退），没有 guid 元素才取 item 的 link（与 item 同在 RSS 命名空间的 link 元素，通常无命名空间；不取 atom:link）；RSS 0.90–0.93 item 只取 link；RSS 1.0（RDF）item 取 rdf:about，没有时取 link；Atom 1.0 entry 取 id，没有 id 时取第一个 rel 缺省、为空或为 alternate 的 link 的 href；取的都是元素文本或属性值原样，不去首尾空白。
2. 测试夹具覆盖“有 guid”“无 guid 有 link”“两者混合”的单集，预期取源库对同一字节的实际输出。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 不涉及安卓平台；依赖库 com.rometools:rome 2.1.0（另比对 1.5.0）、org.jdom:jdom2 2.0.6.1（Maven Central 源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕ROME 的 SyndEntry.uri 没有同名 XML 元素，是各 feed 类型的转换器在 createSyndEntry 里派生的（SyndEntryImpl.setUri 的注释写明 entry URI 怎样对应到具体 feed 类型由该类型决定）
- 〔原因 / 做法第 1 步〕ROME 把 RSS 0.94 和 RSS 2.0 的 item 转成 SyndEntry 时（ConverterForRSS20 继承 ConverterForRSS094）：item 有 guid 元素就把 guid 的文本设为 uri，文本为空串也照设、不回退到 link；没有 guid 元素才把 item 的 link 文本设为 uri，两者都没有时 uri 为 null（com.rometools:rome 1.5.0 与 2.1.0 相同）
- 〔做法第 1 步〕同一转换里，item 有 guid、没有 link，且 guid 的 isPermaLink 为 true 时，ROME 还把 guid 文本设为 SyndEntry 的 link；isPermaLink 属性没写时：rome 1.7.4 起按 true（Guid.permaLink 初值为 true），1.7.3 及更早按 false（1.5.0 即如此）；写了属性时按不分大小写的 true 判断
- 〔做法第 1 步〕ROME 的 RSS 0.91–2.0 解析器在空命名空间里找 item 的 link 和 guid（RSS091UserlandParser 的 getRSSNamespace 返回空命名空间），带前缀的 atom:link 不算 item 的 link；根元素默认命名空间为 backend.userland.com/rss2（以 http:// 开头）的 RSS 2.0 由 RSS20wNSParser 在该命名空间里找
- 〔做法第 1 步〕RSS 0.90–0.93 的 item：解析器把 link 文本同时设为 item 的 link 和 uri，这几版没有 guid 处理，SyndEntry.uri 就是 link 文本
- 〔做法第 1 步〕RSS 1.0（RDF）的 item：RSS10Parser 先照 RSS 0.90 把 link 文本设为 uri，item 元素带 rdf:about 属性（命名空间 URI 为 http:// 开头的 www.w3.org/1999/02/22-rdf-syntax-ns#）时再以它为准；结果是有 rdf:about 取 rdf:about，没有取 link 文本
- 〔做法第 1 步〕Atom 1.0 的 entry（ConverterForAtom10）有 atom:id 元素就取它的文本作 uri；没有 id 时取 SyndEntry 的 link，即第一个 rel 缺省、为空或为 alternate 的 atom:link 的 href（调过 Atom10Parser.setResolveURIs(true) 才按 xml:base 解析相对地址，没调时原样）；Atom 0.3 的 entry 没有 id 时，只在恰好有一个 alternate link 时取它，否则 uri 为 null
- 〔做法第 1 步〕ROME 取这些标识用的是元素文本或属性值原样：JDOM Element.getText 返回元素直接包含的全部文本（含首尾空白和 CDATA，不进子元素，没有文本时为空串），URINormalizer.normalize 在 rome 2.1.0 里原样返回，ROME 不去首尾空白
