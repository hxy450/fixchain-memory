# 源端点依实际装配、MIME 或失败构造分流时，保留请求、响应字段和错误出口

ID：`lesson-d1f528fc3df04a6d756b` · 版本：7

[本主题](index.md)

## 何时使用

源按 MIME 和同一个 catch 选择解码与错误类型，或非 2xx 把响应原因与诊断描述分字段，而目标用类型枚举猜错误、放行空 Content-Type 或用自造消息时也命中。 源请求在 `catch`、`catchError` 或错误回调处理 HTTP、传输或解码失败，目标客户端却用已兑现的失败信封交付这些错误，调用方仍只在 `catch` 处理失败，或一收到结果就读 `data`、提交空页。 Android 的 Retrofit Service、网络装配或构建配置、清单和响应包装分开定义，规格只列网络封装或下游已填占位域名、猜路径、抄示例头、漏权限或把整个 JSON 当结果。调用公共 post(url, Map) 重载却按默认 JSON、@Body 被填空对象或 `Response<T>` 只回 body 时也适用。源某个无参重载只送请求头、调用方已按指定基址握手，而目标通道又通过可切换的默认基址握手时也适用。 源第三方 SDK 拥有版本路由、表单校验或响应分类，目标凭方法名猜路径、给全表统一版本下限、按端点表给共享头加门控，或只抄外层客户端超时时也适用。

## 适用情境

用于写接口契约、搬迁调用或接入 NetworkKit。把实际选中的服务方法、请求体构造、客户端拦截与响应消费者作为同一个端点契约。将前置握手归属和运行期基址一起写入契约。 第三方 SDK 适配器、客户端的重试与错误契约也属于实际发送链。 结果已由目标客户端归一为信封时，调用方负责按信封契约恢复这次操作的提示、返回值与状态。

## 例外与边界

- 源明确发送空报文、未注入该头或调用方只读响应体时按已核实的路径保留。多个登录或刷新端点共享封装时各自保留来源、格式与已证实的回退。
- 端点目录与调用端的实际编码、Content-Type 和报文语义一致时沿用这些设置。地址、权限或响应处理缺项时补对应项。
- 目标确实拒绝 Promise 或走错误回调的故障继续从该出口处理。调用方已按实际失败载体分流且提交条件相同，沿用现有分支。

## 原因

端点实际行为由所选实例和重载、报文转换、拦截器及响应消费者共同决定，连接成功与业务成功也有各自的判定。漏一段会请求错误的地址、发错报文、被权限拒绝或把失败壳当成可用数据。单槽会话缓存按基址失配重握时，通道额外调用一次握手会覆盖调用方准备的会话，响应可能无法解密。 忽略内层客户端和旧版本适配器会使支持的服务不可用、分页字段冲突，错误提示也可能因 message 被改写而匹配失败。 Promise 已兑现的失败信封会从 `await` 正常返回，跳过异常分支。若先读数据并提交，用户会看见空页、错误提示缺失或后续分页提前停止。

## 做法

1. 源接纳条件或错误类型依实际构造路径时，先对齐成功谓词、MIME、失败载体和 error 字段。第 5、6 步保留其各自生产点。 源错误交给 `catch`、`catchError` 或错误回调，而目标约定失败也返回信封时，先配对每种源失败和目标的实际载体。源 Retrofit 用内置 `suspend` 适配时，返回正文的分支从异常取 HTTP 失败，返回 `Response<T>` 的分支从 `isSuccessful` 与响应字段取 HTTP 失败。目标已兑现路径直接读数据时按第 6 步处理。 规格缺 API 清单或封装出现猜测值时，先沿现用网络装配或 BuildConfig、清单、调用点到实际 Retrofit 实例和重载，把变体的完整基址及目录、原路径、查询、体字段与编码、实发头、响应包装和消费者一起登记再实现。约定要生成清单而派发失败时，先纠正调用参数，有本地降级就按原要求串行提取。目标按已选实例解析 URL，API 9 起可用 @kit.ArkTS 的 `url.URL.parseURL(endpoint, base).toString()`，保留相对路径接基址目录、根路径回源站根、绝对 URL 自带地址的语义。找到无正文重载且调用方已负责握手时，先登记原请求头、空报文以及握手所用基址，再落发送入口。 SDK 有多版路由时，写脚本从实际路由及实现生成方法、路径和门控表，取每个端点首次支持范围。续写后用该表比对成稿。
2. @FormUrlEncoded 配 @FieldMap 或 @Field 时在端点与调用两处都选 URL 编码表单。如果项目已有 formPost 和 formBody 就同时使用。如果直接用 http.request，用 HttpRequestOptions.extraData 送 UTF-8 表单字符串并在 header 写 application/x-www-form-urlencoded，按源处理预编码标记、字段转换、空值和真实 Content-Type 覆盖。
3. 对 @Body，从调用方的 RequestBody 构造或已注册的转换器确定格式。确定为 JSON 的 POST、PUT 用 HttpRequestOptions.extraData 传完整 JSON 并显式设源端 Content-Type，已有字符串报文按原样传。保留字段名、值源、缺省和设备标识稳定期。已用每安装 UUID 的，首用持久化安装内复用并登记生命周期差异。
4. 实际注册的公共拦截头接入统一发送出口的 HttpRequestOptions.header，保留端点、构建条件、来源和覆盖顺序。Authorization 直接放凭证或加 Bearer 前缀按源分别处理，其他头及地区格式也按实际调用链填写。源无通道内握手时保留调用方前置，发送入口沿用源请求头及空报文语义，省略多加的默认握手。源确需通道内握手时显式传实际协议的握手基址，只有契约规定跟随请求地址时才按发送 URL 解析。按运行期切服与登录覆盖后的值判断。 源对同一客户端的每个请求统一注入 Authorization 时在该客户端的公共出口按源条件注入，也涵盖已由该客户端发出的未登记路径。旧版以表单字段认证时保留其适配策略。
5. 直接消费 `HttpResponse` 时，先处理传输异常及源区分的 HTTP 状态，再按源消费者解析 HttpResponse.result。回调读 Response.headers() 或 HTTP 状态时随解析结果透传 HttpResponse.header 和 HttpResponse.responseCode，头若是 JSON 文本先解析。OkHttp 单值头查询对名称忽略大小写并取最后同名值。 源仅接受 text/plain 或 text/html 时，按解析后的小写 type 与 subtype 判定，合法参数不参与比较，缺失、空、格式无效或其他类型直接进入源不支持类型分支。源非 2xx 使用 OkHttp 状态消息时，RCP API 12 起以实际 Response.reasonPhrase 提供 message。字段缺失按已确认兜底，例如接受仅有状态码的 RCP 响应时用 `HTTP <code>`，源另做“状态码: 原消息”时只放 description。
6. 目标把 HTTP 非 2xx、传输或解析失败兑现为信封时，紧接 `await` 按该信封的成功谓词分流，再解包数据。契约规定 `status === 200` 才成功时，`status !== 200` 分支取信封 `message`，为空时用原兜底文案，按源契约写入错误状态并提前返回。源分页失败约定返回 `false` 时就返回 `false`，列表、`hasMore`、游标和首拉完成标记只在源判定成功后提交，结束加载仍按原请求收尾处理。 源用统一响应壳时，按包装类和实际消费者的成功码、消息空值处理和数据字段解包，业务失败交原错误分支。登录或刷新分别从源分支指定的头或正文取访问和刷新凭证并提交原持久调用，源从正文取用户数据时保留原字段，正文回退按已证实的端点启用。 若 SDK 只在特定状态和成功解码的错误信封组合下换异常，保留其状态、媒体类型及解码失败分支。业务匹配用的 message 取原错误值，状态码与诊断放独立字段。 源同一个解析 catch 包住所有格式时，将各格式在该处的失败交给它，包括 JSON 解码错误。独立捕获类型只用于源实际产生它的路径。
7. 迁移的 Stage 请求用 Network Kit 时，在对应 module.json5 的 requestPermissions 数组声明 `{ name: 'ohos.permission.INTERNET' }`，按系统授权使用。每次创建的 HttpRequest 在请求终态释放，使用 Promise 封装时在 finally 调用 destroy()。表单被默认 JSON 覆盖时，同时修端点声明和发送适配器。
8. 独立移植 SDK 时按其已锁定的版本解析和适配树，保留支持整个 minor 或只覆盖若干 patch 的分支与不支持出口。追到实际客户端配置写入请求、连接、socket 超时及重试／失败验证条件。表单先走源版本适配，游标允许显式空值时按其是否被设置判互斥，旧版全程用其页码与字段白名单。

## 可选检查

- 本次改动的端点用非空字段及含空格、加号或非 ASCII 的表单值核实发 Content-Type、请求体与解码值。涉及凭证响应时用内容各不相同的响应头和正文核最终发送及保存值。
- 批量改动时自己写脚本对照本次端点清单的基址和路径、编码与权限及成功码，只审和调用点不匹配的项。
- 遇到可切服的基址，用初始态和持久化切服后再进入两种状态确认实际握手次数、基址及请求能解密。
- 对改动端点比对一个旧版和一个新版的实发方法、路径与认证，分别核同时提供游标和页码、没有提供游标与显式空游标，以及可解码错误和别的 4xx。
- 给改动的分页入口一个带消息及一个消息为空的失败信封，断言按源约定返回失败、取消息或兜底，列表、游标、有更多和首拉完成状态保持调用前的值。再用真正成功的空页核原结束分页规则。
- 用非法 JSON、缺 Content-Type、带合法参数的 text/html 和有或无 reasonPhrase 的非 2xx 样例核实际错误种类、message、description 与写入出口。

来源支持：10 张卡 · 7 次迁移 · 7 个应用

## 来源（按需复核）

- [case-2c1f292dab668274366a](../../../store/cases/case-2c1f292dab668274366a/8c984c0d9f97cf54d6be55cd26b3b6970d0ee3325f5cddd2d1156632f23e3689.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`8c984c0d9f97cf54d6be55cd26b3b6970d0ee3325f5cddd2d1156632f23e3689`
- [case-31852e28af4327a408a3](../../../store/cases/case-31852e28af4327a408a3/7901de8f36fd97f41e540052b94a4d9fdf875fa7e6f69b23452e8f15f8fc467b.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`7901de8f36fd97f41e540052b94a4d9fdf875fa7e6f69b23452e8f15f8fc467b`
- [case-5c348565d345d0c6b3bc](../../../store/cases/case-5c348565d345d0c6b3bc/f987b996a3cdc55b5cf4f8197fb8e77bd00d6c812d4f1a1df24a68fa7f451476.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`f987b996a3cdc55b5cf4f8197fb8e77bd00d6c812d4f1a1df24a68fa7f451476`
- [case-65e0c79d46f36cb5abe7](../../../store/cases/case-65e0c79d46f36cb5abe7/b288c7d6e0d6d2a9acb3570ec363e055d6680ae74ba6367e3a8986b2aecd8676.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`b288c7d6e0d6d2a9acb3570ec363e055d6680ae74ba6367e3a8986b2aecd8676`
- [case-69bfbfee5841bf8c60cf](../../../store/cases/case-69bfbfee5841bf8c60cf/2798032985b4b2364eb1764bb0a269cda08617887fbebf8f07e1a8d025e06f7f.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`2798032985b4b2364eb1764bb0a269cda08617887fbebf8f07e1a8d025e06f7f`
- [case-6be1461999c00a7fe781](../../../store/cases/case-6be1461999c00a7fe781/6d6fafe3319ae7f96ea8861f32e80ef334e2e1fb9a7eaa64e3951c3b097c33d7.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`6d6fafe3319ae7f96ea8861f32e80ef334e2e1fb9a7eaa64e3951c3b097c33d7`
- [case-7cb7554a3696dcbc7647](../../../store/cases/case-7cb7554a3696dcbc7647/d845c4c998696388b5fa4e1a08c0e411b71b4211e20396da3d5a142be7558e87.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`d845c4c998696388b5fa4e1a08c0e411b71b4211e20396da3d5a142be7558e87`
- [case-7d2130916d6ea67581fc](../../../store/cases/case-7d2130916d6ea67581fc/0f532d7fffe20c99090eab28fce10d634ad0892312803936996f2bb5ffe6aa57.json) · 结论：diagnosis, recommendation:1
  卡片版本：`0f532d7fffe20c99090eab28fce10d634ad0892312803936996f2bb5ffe6aa57`
- [case-9119556fa77cdad8ae20](../../../store/cases/case-9119556fa77cdad8ae20/ef607516081f5a90559a9e7cca371c94c154b88d29d6f8e7902cba497107b0b5.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`ef607516081f5a90559a9e7cca371c94c154b88d29d6f8e7902cba497107b0b5`
- [case-e01c853c86f585cde722](../../../store/cases/case-e01c853c86f585cde722/94ac29a5db15201bf68b20dd7683a3dadfc4004a3bf0166fce9f3e330a0d3868.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`94ac29a5db15201bf68b20dd7683a3dadfc4004a3bf0166fce9f3e330a0d3868`
