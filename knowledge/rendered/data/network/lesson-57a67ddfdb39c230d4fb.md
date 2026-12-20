# 自建 HTTP 缓存承接源端请求级 maxAge（如强制刷新）时，新鲜期取条目自身新鲜期与请求 max-age 的较小值

## 何时使用

网络层实现阶段，编写自建 HTTP 缓存的命中判定，把源端请求级缓存指令（OkHttp CacheControl.Builder().maxAge）接入新鲜度计算时

## 适用情境

源端在强制刷新等入口给请求设 maxAge 来触发条件 GET、限制请求频率，其余请求走 OkHttp 磁盘缓存的默认判定；目标自建缓存层按条目寿命（响应 max-age、Expires 或 Last-Modified 启发式）决定是否直接交回缓存体，请求上的 max-age 只在条目寿命缺省时才用。

## 原因

OkHttp 判定新鲜度时，请求带 max-age 就把新鲜期取为它与响应自身新鲜期中的较小值，请求 max-age 是上限；只把它当缺省值时，已存超过上限、仍在自身寿命内的条目被直接复用、不联网，强制刷新拿不到源站的新内容。

## 做法

1. 新鲜期按 OkHttp（3.0.0 与 okhttp-jvm 5.5.1 相同）计算：先取响应 max-age，没有取 Expires − Date，再没有、带 Last-Modified 且 URL 不带查询串时取 (Date − Last-Modified) 的十分之一，都没有为 0；请求带 max-age 时取两者较小。缓存年龄按 OkHttp 的 RFC 7234 算法取：响应 Age 头与「收到响应时刻 − Date」（不取负，没有 Date 头时为 0）中的较大值，加上从发出请求到现在的时长（没有 Age 头，Date 又不早于收到时刻或没有 Date 头时，就是从发出请求时起算）。响应的 Cache-Control 与 Pragma 头都不带 no-cache 时，缓存年龄 + 请求 min-fresh 小于 新鲜期 + 请求 max-stale（请求没写这两项时按 0，响应带 must-revalidate 时不计 max-stale）才直接交回缓存体；响应带 no-cache 时不论年龄都按第 2 步校验。
2. 超出新鲜期时按条目校验器发条件请求：有 ETag 带 If-None-Match，没有 ETag 而有 Last-Modified（或 Date）带 If-Modified-Since，服务器回 304 时沿用缓存体；都没有就发普通请求。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 依赖库 okhttp 3.0.0 与 okhttp-jvm 5.5.1（Maven Central 源码包）；安卓平台源码与资源未用。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕OkHttp 的 CacheStrategy 判定缓存条目能否直接交回时，请求的 Cache-Control 带 max-age 就把新鲜期取为「条目自身新鲜期」与「请求 max-age」中的较小值：请求 max-age 只会缩短、不会延长条目的新鲜期。条目自身新鲜期为 0（没有 max-age、Expires，也用不上 Last-Modified 启发式）时，请求没带 max-stale（或响应带 must-revalidate）就不论请求 max-age 是多少都不直接交回缓存体；请求带 max-stale、响应又没有 must-revalidate 时，缓存年龄 + min-fresh 小于 max-stale 仍会直接交回（加 Warning: 110）；3.0.0 与 okhttp-jvm 5.5.1 相同
- 〔做法第 1 步〕OkHttp 算条目自身新鲜期（computeFreshnessLifetime）依次取：响应 Cache-Control 的 max-age；没有时取 Expires − Date（没有 Date 头用收到响应的时刻，差值不为正时为 0）；再没有、带 Last-Modified 且缓存时原请求的 URL 没有查询串时取 (Date − Last-Modified) ÷ 10（没有 Date 头用发出请求的时刻，差值不为正时为 0）；都没有为 0（3.0.0 与 5.5.1 相同）
- 〔做法第 1 步〕OkHttp 的缓存年龄（cacheResponseAge）= max(收到响应时刻 − Date（没有 Date 时为 0，不取负）, Age 头的秒数（有 Age 头时）) + (收到响应时刻 − 发出请求时刻) + (现在 − 收到响应时刻)；5.5.1 把后两项各自限制为不小于 0，3.0.0 不限制。没有 Age 头且 Date 不早于收到时刻时，年龄等于现在 − 发出请求时刻
- 〔做法第 1 步〕OkHttp 直接交回缓存体的条件是：响应不带 no-cache（OkHttp 把 Pragma 头里的指令和 Cache-Control 一样解析，Pragma: no-cache 也算），且 缓存年龄 + 请求 min-fresh < 新鲜期 + 请求 max-stale（请求没写这两项时按 0，max-stale 不带值时按 Int 上限的秒数；响应带 must-revalidate 时 max-stale 不计）。比较是严格小于：min-fresh、max-stale 都为 0、新鲜期 60 秒时，年龄 59 秒直接交回，60 秒不交回。交回的缓存体在 年龄 + min-fresh ≥ 新鲜期 时加 Warning: 110；年龄超过一天且响应既没有 max-age 也没有 Expires（新鲜期来自启发式）时加 Warning: 113（3.0.0 与 5.5.1 相同）
- 〔做法第 1 步 / 做法第 2 步〕OkHttp 在算新鲜度之前，下列情形不用缓存、直接发原请求：没有缓存条目；HTTPS 请求而条目没有握手信息；条目不可缓存（状态码不在 200、203、204、300、301、308、404、405、410、414、501 之列，302、307 又没有 Expires、max-age、public、private；或响应、请求带 no-store）；请求带 no-cache（Cache-Control 或 Pragma 里），或请求本身已带 If-None-Match 或 If-Modified-Since。要联网而请求带 only-if-cached 时，OkHttp 返回 504（Unsatisfiable Request (only-if-cached)）
- 〔做法第 2 步〕OkHttp 在条目超出新鲜期（或响应的 Cache-Control、Pragma 带 no-cache）时按条目里的校验器加条件头：有 ETag 加 If-None-Match: <ETag 原值>；没有 ETag 而有 Last-Modified 加 If-Modified-Since: <Last-Modified 原值>；两者都没有而有 Date 加 If-Modified-Since: <Date 原值>；三者都没有时发不带条件头的普通请求，不保留缓存候选（3.0.0 与 5.5.1 相同）
- 〔做法第 2 步〕OkHttp 发出条件请求后，网络响应为 304 时交回缓存体，响应头取缓存头与 304 响应头合并后的结果，并用它更新缓存条目；网络响应不是 304 时用网络响应。3.0.0 另有一支：网络响应的 Last-Modified 早于缓存条目的 Last-Modified 时也交回缓存体；5.5.1 只认 304
- 〔适用情境〕OkHttp 的 CacheControl.Builder().maxAge(n, unit) 把时长换成整秒（TimeUnit.toSeconds 截断，超过 Int 上限按 Int 上限），n 为负时抛 IllegalArgumentException；5.5.1 另有 maxAge(Duration)。Request.Builder.cacheControl(cc) 把它写成请求头 Cache-Control（如 maxAge(1, TimeUnit.MINUTES) 得 max-age=60），这个头随请求发到网络；cc 一条指令都没有（toString() 为空串）时去掉请求头 Cache-Control
- 〔做法第 2 步〕@ohos.net.http 发条件请求时，请求头写在 HttpRequestOptions.header?: Object（API 6 起）；304 响应的 HttpResponse.responseCode 为 http.ResponseCode.NOT_MODIFIED（值 304）。HttpRequestOptions.usingCache?: boolean（API 9 起）默认 true，表示请求时优先读取缓存，缓存跟随当前进程生效、新缓存替换旧缓存；设为 false 表示不使用缓存
- 〔做法第 1 步 / 做法第 2 步〕@ohos.net.http 的 HttpResponse.header 声明为 Object，文档说当前返回的是 JSON 格式字符串、具体字段要自行解析，示例按小写键读取（header['content-type']、header['date']）
