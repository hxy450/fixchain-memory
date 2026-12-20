# OkHttp 超时迁到 @ohos.net.http 时按源客户端 Builder 的显式值换算毫秒传给每次请求；源端没设的项写 OkHttp 缺省 10 秒

## 何时使用

网络基础层规格与实现阶段，确定共享 HTTP 封装的 connectTimeout、readTimeout 时

## 适用情境

源端在实际发请求的 OkHttpClient.Builder 上显式设 connectTimeout、readTimeout（如 60 秒、100 秒）；目标共享 HTTP 封装把超时常量传给 http.request 的选项，派工或规格可能只写“对齐超时”或转引专项规格。

## 原因

超时值写在源端客户端的构建处，规格摘要常只写“对齐超时”而不给数；实现者拿不到值时容易套 OkHttp 的缺省 10 秒，连接或读取超过 10 秒、本在源端时限内能完成的请求会提前失败。

## 做法

1. 从源端实际用于发请求的那个客户端读 connectTimeout、readTimeout（及 writeTimeout）与时间单位，换算成毫秒写进共享常量，并确认真实请求的选项引用了这些常量；源端没设的项按 OkHttp 缺省 10 秒显式写 10000，不留空交给目标缺省（@ohos.net.http 的 connectTimeout、readTimeout 缺省 60000 ms）。两端的 readTimeout 含义不同：OkHttp 的是每次读操作的最长等待，整次调用缺省不限时（callTimeout 为 0）；@ohos.net.http 的是从请求开始到结束的总时长（含 DNS 解析、建立连接和传输）。照抄过去的读超时会同时限住整次请求，总耗时超过它的大响应或慢传输会比源端先失败，这类请求的 readTimeout 按预期的最长总耗时另定（源端设了 callTimeout 的按它定，0 表示不超时）。源端的 writeTimeout 在 @ohos.net.http 里没有对应字段。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；卡里工程 targetSdk、compatibleSdk 为 26.0.0；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 不涉及安卓平台资源和框架源码；依赖库 com.squareup.okhttp3:okhttp 3.0.0、3.11.0、3.12.0、4.12.0 与 com.squareup.okhttp3:okhttp-jvm 5.5.1（Maven Central 源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 原因 / 做法第 1 步〕okhttp3 的 OkHttpClient.Builder 在应用没有调用 connectTimeout、readTimeout、writeTimeout 时，三者缺省都是 10_000 ms（10 秒），所核的 com.squareup.okhttp3:okhttp 3.0.0、3.11.0、3.12.0、4.12.0 和 okhttp-jvm 5.5.1 都一样；new OkHttpClient() 用的是同一组缺省，client.newBuilder() 拷贝原客户端当前的值。
- 〔做法第 1 步〕OkHttp 的 callTimeout 是整次调用的总时限（DNS 解析、建连、写请求体、服务端处理和读响应体，重定向和重试也算在内），从 okhttp 3.12.0 起才有（3.11.0 没有），缺省 0，即不限整次调用的时长。
- 〔做法第 1 步〕OkHttp 各超时的作用范围：connectTimeout 用于和目标主机建立 TCP 连接；readTimeout 作用于 TCP socket 和每一次读操作（包括读 Response 的 body），限的是单次读最多等多久，不是整次请求的总时长；writeTimeout 作用于每一次写操作。
- 〔做法第 1 步〕OkHttp 的超时设置方法都有 (timeout: Long, unit: TimeUnit) 重载，按单位换算成毫秒后存为 int：0 表示不超时；负数、换算后超过 Integer.MAX_VALUE 毫秒、或给了正数却不足 1 毫秒时抛异常，3.0.0 与 5.5.1 是同一规则。java.time.Duration 重载从 3.12.0 起才有（3.11.0 没有），它先用 Duration.toMillis() 截成整毫秒再走上面的规则，所以不足 1 毫秒的正时长按 0 即不超时处理、不抛异常（3.12.0、4.12.0、5.5.1 相同）；kotlin.time.Duration 重载 4.12.0 没有、okhttp-jvm 5.5.1 有（5.x 里更早的版本未核），不足 1 毫秒的正时长抛异常。
- 〔适用情境 / 做法第 1 步〕@ohos.net.http（import { http } from '@kit.NetworkKit'）没有客户端级的超时设置：http.createHttp(): HttpRequest 返回的对象上没有超时属性，超时写在每次 request(url: string, options?: HttpRequestOptions): Promise<HttpResponse>（另有 callback 重载，API 6 起）或 requestInStream(url: string, options?: HttpRequestOptions): Promise<number>（API 10 起）传入的 options 里；某次请求不传 options、或 options 里不写这两项时，取各自的缺省值。
- 〔做法第 1 步〕HttpRequestOptions.connectTimeout?: number 与 readTimeout?: number（声明首段 @since 6）单位都是毫秒，不写时都是 60000 ms，传入值须为 uint32 范围内的整数；readTimeout 设为 0 表示不会超时，文档没有写 connectTimeout 设 0 的含义。
- 〔做法第 1 步〕@ohos.net.http 的 readTimeout 按开发指南是从请求开始到请求结束的总时间，包括 DNS 解析、连接建立和传输，指南在流式传输示例里注明传输的数据较大、耗时较长时要增大它（API 参考只写「读取超时时间」）；connectTimeout 只管连接超时。
- 〔原因 / 做法第 1 步〕@ohos.net.http 的连接超时和读取超时都以 BusinessError 2300028（Operation timeout）报出：错误码文档把 TCP 连接超时（connectTimeout）和数据读写超时（readTimeout）同列为它的可能原因，错误码本身不区分是哪一项超时。
- 〔做法第 1 步〕本机 SDK（API 23）的 HttpRequestOptions 只有 connectTimeout、readTimeout 两个超时字段，没有和 OkHttp writeTimeout 对应的写超时；文档 master 另有 lowSpeedLimit（字节/秒）和 lowSpeedTime（毫秒，按秒向上取整），起始版本 26.1.0，超出本机 SDK 的 API 23：两者都设为正整数时，整段传输（上传和下载合并计算）的平均速率持续低于 lowSpeedLimit 超过 lowSpeedTime 就中断请求并报 2300028，与 readTimeout 相互独立，任一条件满足即超时。
