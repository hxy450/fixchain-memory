# 源 URL 用异常分流或保留 authority 时，按源解析入口保留接受域及端口

ID：`lesson-0f238acf9a9260f0f73e` · 版本：2

[本主题](index.md)

## 何时使用

源 java.net.URL(String) 用 MalformedURLException 分流补协议、相对引用和非法项，或源用 URL(base, 根路径) 并保留显式端口，目标靠 new url.URL 是否抛异常或拼 protocol + host 时也命中。 目标用一个 WHATWG URL、authority 正则或前缀匹配，来替换源 Ktor 链接分类、java.net.URL.host、大小写无关 HTTP 前缀替换或 Patterns.WEB_URL.matcher(...).matches()。

## 适用情境

用于规格或共享工具中会改变 URL、链接分类、输入校验或入站路由分流的函数。

## 例外与边界

- 源契约本身是新 URL 标准、只需绝对地址，且语义样例一致时，可继续复用已有解析器。

## 原因

解析、完整匹配和固定前缀替换对合法输入集合和输出字段的约定不同。替代错了会把句子当链接、把相对媒体分错类或显示用户信息和端口。

## 做法

1. 当目标以 new url.URL 是否抛出判绝对性，或通过 host 重组要求保留显式端口的地址时，先按第 6、7 步分开处理接受域与原 authority。 在规格写出调用的确切构造器、读字段和失败结果，把相对路径、userinfo 加端口、普通句子和坏百分号纳入样例。目标若合用了任意协议正则、WHATWG URL 或前缀匹配，按实际源入口拆回契约。
2. 源以大小写无关的 startsWith('http://') 和 replaceFirst 改 scheme 时，只重写开头四字符为 https，其他输入及余串按源原样保留。源以 Kotlin 字面 replace 清理主机文字时替换全部命中，按源的大小写参数执行。
3. 源 java.net.URL(String).getHost() 给出 host 字段时，按源协议处理器分别解析 host、userinfo 和端口，未知协议或格式失败走源 null 分支。源 WEB_URL.matcher(text).matches() 时迁移源系统版本的 WEB_URL 模式并做整串匹配，保留源去空格或其他预处理。
4. 源 Ktor Url 先区分绝对、相对路径、端口与查询，再取该版本的 encodedPath、segments 或 parameters。源按扩展名分流时，用解析所得路径判断，相对媒体文件名也走同一分支。保留编码态和解码态的区别，被实际解码的坏百分号按源解析失败分支处理。ArkTS URL 相对地址需要 base，只有它给出的路径和查询符合上述样例时才可复用。
5. 复用目标已有工具前跑这些正反例，修正公共实现或登记未覆盖的分支。链接校验与平台拉起能力各沿自身入口。
6. 源单参 URL 的异常参与分流时，按原预处理判断 scheme，并按该调用点支持的协议及输入格式校验。源处理标准 URI scheme 时可用 `^[A-Za-z][A-Za-z0-9+.-]*:` 辨认前缀。标准 URL 可在 API 9 起用 url.URL.parseURL，失败交给相应源分支。无 scheme 的补协议入口才加源规定的协议。有 base 的相对入口按该 base 解析。源空引用回 base、无效候选过滤或抛错时，分别保留那些出口。
7. 源 HTTP(S) 基址用根路径替换且结果需保留显式端口时，先按 ASCII 不区分大小写判定 http:// 或 https://，并校验主机非空且有效，再从原串保留到首个 /、? 或 # 为止的 authority，按源规则接根路径。无有效基址或协议不支持时用源指定的默认地址。只读 getHost 的分支继续只取主机。

## 可选检查

- 用 HTTP 大小写、端口带用户信息、普通句子中含地址、无 scheme 的媒体扩展名和坏转义核输出及分类。
- 用裸域名、根相对和目录相对引用、空引用、协议不支持、非法地址及显式默认端口核补协议、过滤、回退和完整地址。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-4b8ebe5007982e666e18](../../../store/cases/case-4b8ebe5007982e666e18/9ca849e7c68b415daca25b92377056b59b5595d109d328fcac0fac38ad921b92.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4, recommendation:5
  卡片版本：`9ca849e7c68b415daca25b92377056b59b5595d109d328fcac0fac38ad921b92`
- [case-bb79a6275f14f9eb5438](../../../store/cases/case-bb79a6275f14f9eb5438/16b05d8a55cffb810e426356a8d50a1242191d4d0126d74d9ecdc44e6a66eded.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`16b05d8a55cffb810e426356a8d50a1242191d4d0126d74d9ecdc44e6a66eded`
