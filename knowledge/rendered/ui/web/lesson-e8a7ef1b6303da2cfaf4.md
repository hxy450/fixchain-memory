# 源端 WebView 内容由 WebViewClient 拦截供给时按来源映射：私有目录文件经 onInterceptRequest 返回，拿不到的网页改原生实现

## 何时使用

规格提取与 Web 页面实现阶段，决定 ArkWeb 卡面或页面里的 HTML、图片、音频从哪里加载时

## 适用情境

源端以 loadDataWithBaseURL 或本地服务地址加载 HTML，WebViewClient.shouldInterceptRequest 按请求路径从应用私有目录读文件，或把页面请求转到依赖包内的网页资源（如后端包 assets 下的页面，不在源码树里）；目标用 ArkWeb Web 的 loadData 或 src 渲染，文件在沙箱 filesDir 下。

## 原因

只映射加载入口、不映射拦截供给时，相对路径的媒体与页面请求没有读取机制：file:// 沙箱目录作 baseUrl、Web 又没开 fileAccess（API 12 起不显式设置时默认不开）时读不到媒体（文档示例里加载沙箱图片要另设 fileAccess(true)），指向 rawfile 的本地页面文件从未产出，主内容加载失败，却能编译、能加载 URL。

## 做法

1. 规格提取时打开 WebViewClient 与本地服务代码，逐类写出请求来源（私有目录文件、包内 assets、依赖包、网络）和读取方式，确认文件在源码树或可取的依赖里。
2. 私有目录文件：用 https 虚拟源作 loadData 的 baseUrl，在每个渲染该内容的 Web 上挂 onInterceptRequest，按路径从沙箱目录读文件，返回带 MIME 与数据的 WebResourceResponse（文件名防越界），其他源返回 null 放行；不用 file:// 沙箱目录作 baseUrl。
3. 页面来自依赖包或已放弃的后端、目标拿不到网页或给网页供数据的后端时，用已迁的数据层原生实现页面主操作（导入、统计显示），或作为阻断缺口交回；写 resource://rawfile 地址前确认文件已在 rawfile 或计划有产出步骤，不登记指向自己的待补资源去接一个必然加载失败的页面。

## 可选检查

- 卡面破图或只显示替代文字、而沙箱里能找到该文件时，按读取机制未接通处理；主页面加载报 ERR_FILE_NOT_FOUND 按功能缺失处理，不归为平台降级

来源支持：2 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1（android.webkit）；API 级别取自平台 android-36 的 api-versions.xml。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕安卓 WebView.loadDataWithBaseURL(baseUrl, data, mimeType, encoding, historyUrl)：baseUrl 既用来解析内容里的相对 URL，也作同源策略的源，传 null 时取 about:blank；mimeType 传 null 时按 text/html；只有 baseUrl 的协议不是 http、https、ftp、ftps、about、javascript 时，内容才能经 file 协议访问设备文件，此外 file 协议读设备文件还受 WebSettings.setAllowFileAccess 管：应用没有另设 setAllowFileAccess 时，targetSdk 29 及以下默认允许、30 起默认不允许，file:///android_asset/、file:///android_res/ 下的资源不受它限制；请求图片等子资源时 baseUrl 作为 Referer 头发出；baseUrl 不是有效的 http、https 地址时 window.origin 为 "null"；baseUrl 是 data 协议时等同 loadData，historyUrl 被忽略
- 〔适用情境 / 做法第 1 步〕安卓 WebViewClient.shouldInterceptRequest(WebView, WebResourceRequest)（API 21 起；String 参数的重载 API 11 起、API 21 废弃）对页面发起的资源请求逐个回调，不只网络协议，http(s)、data、file 都会进；javascript:、blob: 地址和经 file:///android_asset/、file:///android_res/ 访问的资源不进；重定向只对最初的 URL 回调；返回 null 时 WebView 照常自己加载，返回 WebResourceResponse 时用它的响应和数据；回调在非 UI 线程执行
- 〔适用情境 / 做法第 2 步〕Stage 模型里 filesDir 随 Context 级别不同：ApplicationContext 取 <路径前缀>/<加密等级>/base/files，AbilityStageContext、UIAbilityContext、ExtensionContext 取 <路径前缀>/<加密等级>/base/haps/<module-name>/files，两者是不同目录
- 〔原因〕工程 targetSdk 为 API 23、渲染内容的 Web 既没设 fileAccess 也没挂 onInterceptRequest 时，loadData 以 file:// 加应用 files 目录下的媒体目录作 baseUrl，内容里相对路径的图片在设备上不显示，布局里只剩 img 的替代文字（破图标），而图片文件就在该媒体目录里
- 〔原因 / 做法第 3 步〕Web 的 src 或 loadUrl 指向 HAP 里不存在的 resource://rawfile/… 页面时，工程照常编译，设备上 Web 日志报 ERR_FILE_NOT_FOUND（取 rawfile 条目时报 GetEntry err），Web 区域空白，切后台返回和冷启都一样
- 〔原因 / 做法第 2 步〕WebviewController.loadData(data: string, mimeType: string, encoding: string, baseUrl?: string, historyUrl?: string): void（import { webview } from '@kit.ArkWeb'，首段 @since 9）：声明和文档参数表都写 baseUrl 是「http」「https」「data」协议的 URL 路径，由 Web 组件赋给 window.origin，加载大量 html 文件时设为 "data"；baseUrl、historyUrl 传 undefined 或 null 抛 401，WebviewController 没关联 Web 组件时抛 17100001；内容里的相对路径按 baseUrl 拼出完整地址去请求（文档示例：baseUrl 为某个 https 根地址时，<img src=aa/bb.jpg> 从该地址下的 aa/bb.jpg 加载）
- 〔原因 / 做法第 2 步〕loadData 文档的说明与示例：加载本地图片时 baseUrl 和 historyUrl 不能同时为空，否则图片加载不成功，可给其中一个赋空格；加载 rawfile 图片的示例在内容里写 resource://rawfile/ 地址，baseUrl 与 historyUrl 都传空格；加载应用沙箱图片的示例以 file:// 沙箱目录作 baseUrl，并在 Web 上设 fileAccess(true)（注释写为了加载沙箱内的图片要启用文件访问），这个示例和参数表只列 http、https、data 协议的说法不一致
- 〔原因 / 做法第 2 步〕Web 组件属性 fileAccess(fileAccess: boolean)（首段 @since 8）开关应用文件系统访问：文档写 API version 11 及以前不显式调用时默认开启、API version 12 及以后默认不开启，传 undefined 或 null 也按这两个版本段分别取 true、false；不论 fileAccess 取什么，$rawfile(...) 引用的文件都不受它限制；fileAccess 为 false 时，只读资源目录 /data/storage/el1/bundle/entry/resources/resfile 里的文件仍可经 file 协议访问
- 〔做法第 2 步〕Web 组件事件 onInterceptRequest(callback: Callback<OnInterceptRequestEvent, WebResourceResponse>)（首段 @since 9；事件对象带 request: WebResourceRequest，可取 getRequestUrl()）：Web 组件加载 URL 之前回调，回调返回 WebResourceResponse 时按它加载，返回 null 时按原来的方式加载；声明注释写它在资源加载时触发，指南示例里页面中 script 引用的子资源请求也进这个回调；它拿不到 POST 请求体，也不支持分片缓冲（buffer）数据
- 〔做法第 2 步〕onInterceptRequest 返回自定义响应时必须用 WebResourceResponse.setResponseMimeType(mimeType: string) 设 MIME 类型（不想设 MIME 时文档指向 WebSchemeHandler）；文档示例里另设 setResponseEncoding('utf-8')、setResponseCode(200)、setReasonMessage('OK')，这几项文档没写成必填；setResponseCode 的说明要求请求失败或错误状态时按 @ohos.web.netErrorList 设对应错误码，并避免设 ERR_IO_PENDING（可能让 XMLHttpRequest 同步请求阻塞）
- 〔做法第 2 步〕WebResourceResponse.setResponseData(data: string | number | Resource | ArrayBuffer): void（首段 @since 9，ArrayBuffer 自 API 11 起）：string 表示 HTML 格式字符串；number 表示文件句柄，句柄由 Web 组件负责关闭；Resource 表示应用 rawfile 目录下的文件（不支持按 Resource 取 HSP 资源）；ArrayBuffer 表示原始二进制数据。同族的 setResponseBody 接受同样四种类型、支持取 HSP 资源，起始版本 26.0.1，超出本机 SDK 的 API 23
- 〔做法第 2 步〕WebResourceResponse.setResponseIsReady(IsReady: boolean)（首段 @since 9）：拦截场景里先设数据、编码、MIME、响应头、状态码、状态描述，最后调 setResponseIsReady(true) 触发返回；数据要异步准备时，先 setResponseIsReady(false) 并返回响应对象，数据就绪时设好数据等属性并调 setResponseIsReady(true)；调用顺序不对可能让 XMLHttpRequest 同步请求阻塞；文档里同步构造响应的示例没有调用 setResponseIsReady
- 〔做法第 2 步〕同族接口 WebviewController.setWebSchemeHandler(scheme: string, handler: webview.WebSchemeHandler): void（首段 @since 12）为指定协议设拦截器，能拦截 Web 组件或 ServiceWorker 发出的 http(s) 及自定义协议请求，能拿到 POST 数据；请求开始的回调里告诉内核是否拦截，请求结束的回调里清理资源；WebviewController 没关联 Web 组件时抛 17100001
- 〔做法第 2 步〕loadData 以 https 虚拟源（主机为不可解析的 .invalid 域名）作 baseUrl、渲染内容的 Web 挂了 onInterceptRequest 时，内容里相对路径的图片请求以该源拼出的完整地址进入回调；回调返回设了图片数据和 MIME 的 WebResourceResponse 时，设备上图片正常显示
- 〔做法第 3 步〕Web 组件 WebOptions.src: string | Resource（首段 @since 8）：访问本地资源文件用 resource 协议或 $rawfile 引用；加载应用包外沙箱路径的本地文件用 file:// 沙箱路径，只支持 html 和 txt 文件；src 不能靠状态变量改，换地址要调 loadUrl()
