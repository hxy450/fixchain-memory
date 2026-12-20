# Coil 全局 ImageLoader 的占位、错误图、解码器与网络拦截写进图片契约：没装 GIF 解码器时只显示动图首帧

## 何时使用

规格提取阶段整理图片加载管线与设置位归属时；界面实现阶段把经应用自定义全局 ImageLoader 加载的 Coil AsyncImage 映射为 ArkUI Image 时

## 适用情境

Android 图片组件经应用的 ImageLoaderFactory 或 Coil.setImageLoader 加载，默认 loader 设 placeholder、error、crossfade 并只装部分解码器，autoPlayGifs 一类设置位切换到带 GIF 解码器的 loader；默认 loader 还可能装网络拦截器，按偏好与网络状态改写请求（如「仅 WiFi 加载图片」开启且当前网络计费时只读缓存）。目标用 ArkUI Image（默认播放动图）与 alt 实现。

## 例外与边界

- 只对动图源取首帧，静态图照常用 Image；设置位打开、或界面本来就用带 GIF 解码器的 loader 时，直接用 Image 播放，Image 会在节点不可见时自行停止动画，不需要另写暂停逻辑
- 用 ImageSource 取首帧时 DecodingOptions.index 不写就是第 0 帧，不需要另设

## 原因

Coil 默认 loader 没装 GIF 解码器时动图只出首帧；ArkUI Image 默认播放动图，按“与 Android 一样播放”写进规格或直接用 Image，设置位就失效。占位与错误图来自全局 loader 而不在组件调用处，只看调用点会漏掉；设置位行为在两个 feature 规格之间互相推给对方时，没有人实现。

## 做法

1. 规格先读 ImageLoaderFactory 与 setImageLoader 调用点，把默认 loader 的 placeholder、error、crossfade、已装解码器、网络拦截器的请求改写及切换 loader 的设置位写进图片管线验收；只有用带 GIF 解码器的 loader 的界面才写“动图播放”。
2. 设置位关闭时（如 autoPlayGifs=false），目标对动图源解码首帧显示（如取首帧 PixelMap），不让 Image 直接播放。
3. 规格把设置位行为推给另一 feature 时，先在对方规格核到对应的行为验收（不只是持久化），没有就由本 feature 认领。
4. 默认 loader 的网络拦截器限制下载时（如「仅 WiFi 加载图片」开启且当前网络计费即改为 onlyIfCached），ArkUI Image 没有对应的拦截层：在把远程 URL 交给 Image 之前按同一偏好与网络判定决定是否下载，受限时不交远程 URL（目标能读到自管的图片缓存时，按源端只读缓存的语义显示已缓存的图）；显示开关与下载许可分开判定，计费判定照源端 isActiveNetworkMetered 的语义，按承载映射时 Wi-Fi 仍看网络自身的计费标记。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1（android.net.ConnectivityManager、android.net.NetworkCapabilities、android.net.wifi.WifiConfiguration）；AOSP ConnectivityService（android-10.0.0_r47、main）与 Wi-Fi 模块 ClientModeImpl（main）；依赖库 io.coil-kt:coil-base、coil-compose-base 2.0.0、2.7.0，com.squareup.okhttp3:okhttp 3.0.0、4.12.0 与 okhttp-jvm 5.5.1（Maven Central 源码包）；复核另读 AOSP ConnectivityService 的 android-8.1.0_r81、android-9.0.0_r61 标签。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕Coil 2.x（io.coil-kt:coil-base 2.0.0 与 2.7.0 相同）的 ImageLoader.Builder 设的是这个 loader 全部请求的默认值和组件：placeholder()、error()、crossfade() 给默认占位图、错误图和淡入（ImageRequest 自己设了的、或 AsyncImage 调用处传了 placeholder、error 参数的，以调用处的为准）；components { add(Decoder.Factory) } 装解码器，add(Interceptor) 装 Coil 拦截器，拦截器可以换掉 ImageRequest 再往下传（例如改 networkCachePolicy）；okHttpClient(…) 或 callFactory(…) 换成应用自己的 OkHttpClient 时，这个 loader 发出的网络请求都经过该客户端上的 OkHttp 拦截器；都没另设时用一个新建的 OkHttpClient()。
- 〔原因 / 做法第 2 步〕Image 显示动图时，播放跟随节点可见性：节点可见（onVisibleAreaChange 判定的可见比例大于 0）时启动动画，不可见时停止；GIF 各帧时长取文件里的 delay time，小于等于 0 的按 100ms
- 〔做法第 2 步〕ImageSource 解码的 DecodingOptions.index 在应用没有另设时为 0，即第一帧；多帧动图取值范围为 [0, 帧数-1]
- 〔做法第 4 步〕Coil 2.x（2.0.0 与 2.7.0 相同）加载 http/https 图片时先查内存缓存，再查 Coil 自己的磁盘缓存（ImageLoader 没另设 diskCache 时在 cacheDir 下的 image_cache 目录；ImageRequest 的 diskCachePolicy 不可读时不查）：磁盘上有这张图、且按缓存的响应头仍新鲜时不发网络请求（ImageLoader 设了 respectCacheHeaders(false) 时、或这一条没存响应头时，只要有就用），过期时按缓存的 ETag、Last-Modified 或 Date 发带 If-None-Match 或 If-Modified-Since 的条件请求（三者都没有时发普通请求）。ImageRequest 的 networkCachePolicy 不可读、diskCachePolicy 可读时，发出的请求带 CacheControl.FORCE_CACHE，磁盘缓存里的图过期也照用；缓存的响应带 no-cache 时不论新旧、带 must-revalidate 且已过期时，都不直接用，Coil 照样发带 FORCE_CACHE 的条件请求，OkHttp 因请求带条件头返回 504。networkCachePolicy 可读、diskCachePolicy 不可读时请求带 FORCE_NETWORK（diskCachePolicy 也不可写时带 no-cache、no-store）；两者都不可读时请求带 no-cache 与 only-if-cached，OkHttp 返回 504。
- 〔做法第 4 步〕Coil 2.x（2.0.0 与 2.7.0 相同）的网络请求得到 2xx、304 以外的响应（如 OkHttp 因 only-if-cached 返回的 504）时抛 HttpException，这次加载失败，显示错误图：AsyncImage 调用处传了 error 用它，否则用 ImageRequest 自己设的 error，再否则用 ImageLoader.Builder.error() 设的，都没有时不画图（数据为 null 时先取 fallback）。
- 〔做法第 4 步〕OkHttp（3.0.0、4.12.0 与 5.5.1 相同）收到 Cache-Control 带 only-if-cached 的请求时不联网（CacheControl.FORCE_CACHE 就是 only-if-cached 加 max-stale=Integer.MAX_VALUE 秒）：客户端的 Cache 里有这个 URL 可用的响应时直接返回它，FORCE_CACHE 下过期的也用（缓存响应带 no-cache、或带 must-revalidate 且已过期的除外）；客户端没配 Cache、没有这一条、条目不可用，或请求自己带了 If-None-Match / If-Modified-Since 条件头时，返回一个状态码 504、message 为 Unsatisfiable Request (only-if-cached)、响应体为空的合成响应。这个请求头要在 CacheInterceptor 之前就带上才起作用：请求本身和应用拦截器（addInterceptor）排在它之前；网络拦截器（addNetworkInterceptor）排在它和建连之后，只在真要走网络时执行，在那里改 Cache-Control 不会让 OkHttp 转去读缓存（4.12.0 与 5.5.1 的拦截器顺序相同；3.0.0 没有 CacheInterceptor，应用拦截器由 RealCall 的 ApplicationInterceptorChain 在 HttpEngine 读缓存之前执行，网络拦截器由 HttpEngine 的 NetworkInterceptorChain 在读缓存、建连之后执行，先后关系相同）。
- 〔做法第 4 步〕安卓 ConnectivityManager.isActiveNetworkMetered()（要 ACCESS_NETWORK_STATE 权限）判的是当前活动网络：活动网络的 NetworkCapabilities 不含 NET_CAPABILITY_NOT_METERED 时返回 true，含时返回 false，不按承载类型判；没有活动网络时返回 true（源码注释：总是返回最保守的值）（android-8.1.0_r81、android-9.0.0_r61、android-10.0.0_r47 与 AOSP main 的 ConnectivityService 相同，更早版本未核）。
- 〔做法第 4 步〕安卓的 Wi-Fi 网络也可以是计费网络：WifiConfiguration.isMetered（系统接口）把 WifiInfo、WifiConfiguration 上的 meteredHint 与用户在设置里对这个网络选的计费覆盖合起来判定，用户选了计费或不计费时以用户的为准，没选时有 meteredHint 即为计费；AOSP main 的 Wi-Fi 模块按它的结果给该网络加上或去掉 NET_CAPABILITY_NOT_METERED（更早版本未逐版核）。
- 〔做法第 4 步〕鸿蒙查默认网络是否计费（从 '@kit.NetworkKit' 导入 connection；下面几个接口都要 ohos.permission.GET_NETWORK_INFO，该权限 normal 级、system_grant，在 module.json5 声明即可，缺权限抛 201，另可抛 2100002、2100003）：connection.isDefaultNetMeteredSync(): boolean（API 10 起）、isDefaultNetMetered(): Promise<boolean>（API 9 起，另有 callback 重载）返回当前网络的数据流量是否计费，文档举的例子是 WiFi 不计费、蜂窝计费，没写没有默认网络时返回什么。按网络能力看时，connection.getDefaultNetSync(): NetHandle（API 9 起）取默认网络，没有默认网络时 netId 为 0（有效值不小于 100）；getNetCapabilitiesSync(netHandle: NetHandle): NetCapabilities（API 10 起）取能力：bearerTypes 里只有一种 NetBearType（API 8 起；BEARER_CELLULAR 0、BEARER_WIFI 1、BEARER_BLUETOOTH 2（API 12 起）、BEARER_ETHERNET 3、BEARER_VPN 4（API 12 起）），networkCap 含 NetCap.NET_CAPABILITY_NOT_METERED（11；NetCap 为 API 8 起）表示流量不计费。
- 〔做法第 4 步〕ArkUI Image(src) 的 src 为网络图片 URL 时（要声明 ohos.permission.INTERNET；ArkTS 卡片上不支持 http:// 等网络路径前缀）：首次加载请求网络，之后默认从缓存直接读；这份网络缓存在机制上依赖 @ohos.request.cacheDownload，位于应用根目录下的 cache 目录。Image 的构造参数和属性里没有按单次加载指定只读缓存、不联网的选项；缓存上限可用 @system.app 的 setImageCacheCount（内存中解码后图片的数量，默认 0 即不缓存）、setImageRawDataCacheSize（内存中解码前数据的字节数，默认 0）、setImageFileCacheSize（图片文件缓存的字节数，默认 100MB）设（都是 API 7 起；前两个要在 @Entry 页面的 onPageShow 或 aboutToAppear 里调才生效），指南写明这三个接口不再演进，缓存策略不可定制，也查不到磁盘缓存的实时状态；26.0.0 起（超出本机 SDK 的 API 23）的 reloadKey 变化时是绕过缓存重新加载，不是只读缓存。cacheDownload（从 '@kit.BasicServicesKit' 导入）的 download(url, options) 预下载、cancel、setMemoryCacheSize、setFileCacheSize 是 API 18 起；API 23 起 CacheDownloadOptions.cacheStrategy 可选 FORCE（默认，已有缓存也覆盖）或 LAZY（只在没有缓存时写入），并有 clearMemoryCache、clearFileCache；没有按 URL 查询是否已缓存、或只从缓存取图的接口（getDownloadInfo 为 API 20 起，只返回本进程内存列表里记下的下载信息，列表默认大小为 0、不记录，要先用 setDownloadInfoListSize（API 20 起）设成大于 0）。
- 〔做法第 4 步〕ArkUI Image 加载失败或图片尺寸为 0 时组件大小为 0，不跟随父组件的布局约束；src 由能加载的值换成无法解析或加载的值时，组件继续显示此前成功加载的图，不清空。alt(value: string | Resource | PixelMap)（API 7 起，PixelMap 参数 API 12 起）只设加载过程中的占位图（不支持网络图片）；alt(src: ResourceStr | PixelMap | ImageAlt)（API 22 起）可以用 ImageAlt 的 placeholder、error 分别设加载中和加载失败时的占位图，没配的那一种不显示；Image 的参数是 AnimatedDrawableDescriptor 时两个 alt 都不生效。
- 〔做法第 4 步〕ArkUI Image 的 string 形式 src 可以是应用沙箱 URI file://<bundleName>/<sandboxPath>：沙箱路径先用 fileUri.getUriFromPath(path: string): string（从 '@kit.CoreFileKit' 导入 fileUri，首段 @since 9）转成 URI 再传入，文件要有读权限；ArkTS 卡片上不支持 file:// 前缀的字符串。
