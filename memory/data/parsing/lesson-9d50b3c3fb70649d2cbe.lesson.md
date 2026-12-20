# 用原生解析器替代 ROME 等订阅解析库时，按库转换器复现派生字段与缺失回退：RSS 单集 uri 取 guid，缺失时取 link

ID：`lesson-9d50b3c3fb70649d2cbe` · 版本：3

[本主题](index.md)

## 何时使用

数据层实现阶段，用 XmlPullParser 自写 RSS/Atom 映射替代源端订阅解析库，确定单集标识等派生字段的取值与缺失处理时

## 适用情境

源端经 ROME 的 SyndFeedInput 得到 SyndEntry，直接用 uri 等派生属性填模型（如 Episode.uri = entry.uri）；目标没有该库；规格只写到库属性名并要求输出同一语义域；任一单集转换失败会让整份订阅返回错误。

## 原因

库属性是转换器派生的结果，不是同名 XML 元素：ROME 对 RSS item 在 guid 缺失时用 link 作 uri。按“协议标识字段”只取 guid，缺 guid 的单集让必填校验抛错，整份订阅映射失败，有 guid 的单集也写不进库；把“缺 guid 必须抛错”写进自测断言会把这一假设固化。

## 做法

1. 逐项列出源码读取的库派生属性，查该库转换器源码或反编译结果，写明取值来源、优先级与缺失回退后再实现；ROME 2.1.0 的 RSS 0.94/2.0 item uri：有 guid 元素就取它的文本（文本为空也不回退），没有 guid 元素才取 item 的 link（与 item 同在 RSS 命名空间的 link 元素，通常无命名空间；不取 atom:link）；RSS 0.90–0.93 item 只取 link；RSS 1.0（RDF）item 取 rdf:about，没有时取 link；Atom 1.0 entry 取 id，没有 id 时取第一个 rel 缺省、为空或为 alternate 的 link 的 href；取的都是元素文本或属性值原样，不去首尾空白。
2. 测试夹具覆盖“有 guid”“无 guid 有 link”“两者混合”的单集，预期取源库对同一字节的实际输出。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-64c867630f8b28634910](../../../store/cases/case-64c867630f8b28634910/0c510c4d67d1aefab493a05be9b36f156a9fc546f102d25e7cb573c340c7725f.json) · 结论：diagnosis, recommendation:1
  卡片版本：`0c510c4d67d1aefab493a05be9b36f156a9fc546f102d25e7cb573c340c7725f`
- [case-91c2be7c60d169196ce9](../../../store/cases/case-91c2be7c60d169196ce9/0c424248d2195da87975fdfa45921cb218294a0d0f7796814f2c2c67cf5a768a.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`0c424248d2195da87975fdfa45921cb218294a0d0f7796814f2c2c67cf5a768a`
